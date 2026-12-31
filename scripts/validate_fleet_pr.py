#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fleet PR validator — 夜間・朝のルーティンが出す PR を、正典の厳守条項に照らして機械検証する。
使い方: python3 scripts/validate_fleet_pr.py --base <sha> --head <sha> --title "<PR title>" [--branch <head ref>] [--author <login>]
終了コード 0 = 合格（自動マージしてよい）、1 = 不合格（理由を stdout に出す。人の判断に回す）、2 = 対象外（手動運用の PR）。
依存: 標準ライブラリのみ。git は subprocess で呼ぶ（fetch-depth 0 で checkout されていること）。
"""
import argparse, json, re, subprocess, sys, fnmatch

# 2026-11-05: python の json.dumps は NaN／Infinity を書けてしまうが、ブラウザの JSON.parse は受け付けない（①-8 の adx14=NaN で候補ボードが master.json 取得失敗になった）。全 JSON を strict に読む。
def _reject_const(c):
    raise ValueError(f"非標準の定数 {c} が含まれている（NaN／Infinity は null にして書く）")

OWNER = "kohshi529-glitch"

# 接頭辞ごとの許可表。正典の厳守条項（変更してよいキー・ファイル）と 2026-10 までの実績から転記。
# files: 触ってよいファイル（glob）。keys: master.json のトップレベルで変えてよいキー。
# cand: candidates.* で変えてよい子キー。runs: pipeline.runs.* で変えてよい子キー。
# max_lines: master.json の変更行数（追加＋削除）の上限（実績最大の約1.5倍。異常なふくらみの検知用。書式破壊は別途「往復一致」で見る）。
POLICY = {
  "night-gate":   dict(files=["master.json","grades.json","pool_bars.json","night_gate_today.json","night_gate_board.md","gate_history/*.json","earnings_calendar.json"],
                       keys={"night_gate","gyoseki_cache","valuation_cache","profile_cache","earnings_log","rights_cache","pipeline"},
                       cand=set(), runs={"night_gate"}, max_lines=70000),
  "nightly ①-S1": dict(files=["master.json"], keys={"candidates","pipeline"}, cand={"kenmo_momentum","kenmo_newhigh"}, runs={"kenmo_momentum","kenmo_newhigh"}, max_lines=1000),
  "nightly ①-S2": dict(files=["master.json"], keys={"candidates","pipeline","theme_watch"},
                       cand={"choruko_reversal","granville_tenkan","granville_oshime","granville_rebound"}, runs={"choruko_reversal","granville_night"}, max_lines=7000),
  "cpwatch":      dict(files=["master.json","changepoint_today.json"], keys={"changepoint_watch","pipeline"}, cand=set(), runs={"changepoint_watch"}, max_lines=12000),
  "watch ①-12":   dict(files=["master.json"], keys={"watchlist","pipeline"}, cand=set(), runs={"watch_tracker"}, max_lines=12000),
  "ai-scan":      dict(files=["master.json","ai_scan_today.json"], keys={"candidates","ai_scan","pipeline"}, cand={"ai_momentum","ai_reversal"}, runs={"ai_scan"}, max_lines=1000),
  "dm-scan":      dict(files=["master.json","dm_scan_today.json"], keys={"candidates","dm_scan","pipeline"}, cand={"dm_momentum","dm_reversal"}, runs={"dm_scan"}, max_lines=2000),
  "an-scan":      dict(files=["master.json","an_scan_today.json"], keys={"candidates","an_scan","pipeline"}, cand={"an_momentum","an_reversal"}, runs={"an_scan"}, max_lines=800),
  "sr-scan":      dict(files=["master.json","sr_scan_today.json"], keys={"candidates","sr_scan","pipeline"}, cand={"sr_momentum","sr_reversal"}, runs={"sr_scan"}, max_lines=2000),
  "flow-scan":    dict(files=["flow_scan_today.json","flow_theme_study.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "signal-log":   dict(files=["master.json","signal_stats.json","signal_log/*.json"], keys={"pipeline"}, cand=set(), runs={"signal_log"}, max_lines=50),
  "morning ⑤":    dict(files=["master.json","market_today.json","sr_log.json"], keys={"market","pipeline"}, cand=set(), runs={"morning_compass"}, max_lines=700),
  "eval":         dict(files=["master.json"], keys={"gyoseki_cache","valuation_cache","night_gate","pipeline"}, cand=set(), runs={"gyoseki_update"}, max_lines=40000),
  "ipo":          dict(files=["master.json","ipo_path.json","ipo_scores.json","ipo_docs.json"], keys={"ipo","catalyst_schedule","pipeline"}, cand=set(), runs={"ipo"}, max_lines=2000),
  "surge-log":    dict(files=["surge_log.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "earn-stats":   dict(files=["earnings_stats.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "lag-study":    dict(files=["entry_lag_study.json","exit_study.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "karte":        dict(files=["karte_weekly.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "alpha-scan":   dict(files=["group_alpha_today.json","group_alpha_study.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "range-ledger": dict(files=["range_ledger.json","range_study.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  # 2026-12-28: ①-4 IPO チェックの master.json の上限を 1000 → 2000 行に（v4.4 で観察を上場 1 年まで延ばし、各行にふるいの段が付いたため。12/27 の初回は 1,112 行で止まった）
  # 2026-12-28: ①-S11 大量保有の日次チェック（平日 17:40 と 6:40）。activist_log.json に足し、activist_today.json を全置換する
  "activist":     dict(files=["activist_log.json","activist_today.json","activist_detail.json","issuer_watch_today.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  # 2026-12-29: R-F 一次指標の取込（毎日 21:50）。kpi_primary.json だけを全置換する
  "kpi-primary":  dict(files=["kpi_primary.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "value-screen": dict(files=["value_universe.json","value_screen.json","activist_log.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "kpi-company":  dict(files=["kpi_series.json","own_kpi_today.json","kpi_monthly.json","kpi_qhist.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "kpi-ingest":   dict(files=["kpi_series.json","kpi_events.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "gate-track":   dict(files=["gate_track.json"], keys=set(), cand=set(), runs=set(), max_lines=0),
  "stf":          dict(files=["master.json"], keys={"candidates","stf_log","pipeline"}, cand={"stf_kakuhen"}, runs={"stf_weekly"}, max_lines=10000),
}
# 派生ファイルのサイズ上限（暴走検知用。2026-10-11 実測: grades 385KB・pool_bars 352KB・night_gate_today 74KB・gate_history 516KB／日・gate_track 1.9MB・surge_log 80KB の約 1.5〜2 倍）。
# 2026-10-19: earnings_calendar.json（①-8 v1.43 の派生ファイル・次回決算日と過去の発表日。初回実測 86KB・889 銘柄）を night-gate の許可ファイルに追加。上限 300KB。
# 2026-10-20: R-C 決算反応統計（接頭辞 earn-stats・週次）が書く earnings_stats.json を追加。master.json は書かない（max_lines=0）。上限 300KB。
# 2026-10-21: R-B 決算 KPI 取込（接頭辞 kpi-company・火〜土 06:00）が書く kpi_series.json を追加。master.json は書かない。上限 1MB。
# 2026-12-06: ①-S9 上昇レンジ台帳 v1.0（メンター仕様 v0.2.1）: range_ledger.json（台帳＋帯入り・≤2MB）・range_study.json（週次検証・≤4MB）。master.json に書かない観測専用。
# 2026-12-05: ①-11 v3.7（崩れ出口の並記 kz・kz5 を closed/open の各玉に追加・実測 3.7MB → 約 4.1MB）に合わせ gate_track.json の上限 4MB → 6MB。
# 2026-12-05: ①-S7 v1.2.1: watch_paste.json はメンターの監視銘柄の受け箱（Kohshi がメンテナンス PR で書く・ルーティンは読むだけ・保有数量や損益は書かない）。
# 2026-12-05: ①-S7 v1.2 テーマ系ユニバース（th:）: theme_universe_paste.json は Kohshi の受け箱（読むだけ）。flow_theme_study.json（兆候 T1〜T4・S1〜S3 の過去 1 年再現・≤2MB）を flow-scan の許可ファイルに追加。flow_scan_today.json の上限 400KB → 600KB（+52 銘柄・th: 集計・flow_log の広がり）。
# 2026-12-10: morning ⑤ の master.json 変更行数の上限 500 → 700（sr 付きの履歴行で 1 朝 470〜520 行に伸び、12/10 に 519 行で停止。全体再整形の検出（約 10 万行）は維持）。
# 2026-11-24: ①-S7 フロースキャン（需給の痕跡）: flow_scan_today.json のみを書く（master.json は触らない）。flow_weekly_paste.json は Kohshi の受け箱（メンテナンス PR で全置換・ルーティンは読むだけ）
# 2026-11-19: night_gate_today.json 300KB→400KB（実測 227KB・v1.48 の recent_pass 543 行に v1.49 の常駐観測 82 行が加わる）
# 2026-11-19: grades.json 上限 700KB→850KB（実測 663KB・1,125 銘柄。①-9 v5.6.2 で SR 群ユニバース 41 銘柄が母集団に加わる＋①-8 の gyf/trp 列。①-8 側の V13(d) 650KB は次版で 800KB に）
# 2026-11-18: ①-S6 SR スキャン（sr_universe.json 固定リスト → sr_scan_today.json。①-S3/S4 と同じ器。候補ブランチ sr_momentum/sr_reversal）
# 2026-12-22: ①-4 IPO チェック v4.4 が届出書の材料を ipo_docs.json に書く（上限 1,200KB）。ipo_scores.json はふるい・18 点・定点観測が加わるので 600KB に
# 2026-12-21: ①-4 IPO チェック v4.3 が採点の内訳（軸ごとの点・入手先・後付けの印）を ipo_scores.json に書く（上限 400KB）
# 2026-11-17: ①-4 IPO チェック v4.2 が初値後の経路（T+5/20/40/60・初値後高値・公募到達）を ipo_path.json に書く（上限 200KB・master.json は太らせない）
# 2026-12-17: ①-S10 バリュー予備軍スクリーン（value-screen）。書くのは value_universe.json（上場銘柄一覧・月次）・value_screen.json（週次）・activist_log.json（名簿の提出者の大量保有の記録）。受け箱 activist_names_paste.json・activist_paste.json・parent_paste.json は読むだけ（メンテナンス PR）。master.json は書かない。
# 2026-12-13: 四半期の積み増し台帳 kpi_qhist.json（R-E の業績側・R-B が毎朝 qtab を足す。上限 900KB）。
# 2026-12-12: 月次売上（R 系 次の一手 v0.2 第 2 部）: R-B が kpi_monthly.json（派生値・発表日・反応。上限 300KB）も書く。monthly_sales_paste.json は受け箱（メンテナンス PR・ルーティンは読むだけ）。
# 2026-11-13: 自前指標（own-KPI・メンター正典 第12章）: R-B が own_kpi_today.json も書く（上限 200KB）。own_kpi_universe.json は固定リスト（メンテナンス PR で全置換）。
# 2026-10-24: R-D 先行データ取込（接頭辞 kpi-ingest・月木 07:30）を追加。同じ kpi_series.json（external セクション）と次版以降の kpi_events.json（上限 300KB）を許可。master.json は書かない。
# 2026-10-28: ①-S4 内需スキャン（接頭辞 dm-scan・平日 18:55）を追加。①-S3 と同じ器で固定ユニバース domestic_universe.json（109 銘柄）を見る。master.json は candidates.dm_momentum／dm_reversal・dm_scan・pipeline.runs.dm_scan のみ。dm_scan_today.json（全銘柄のステータス・上限 300KB）。
# 2026-11-07: ⑤ v11 SR 観測モジュール（8 群の相対・レジーム暫定・イベント・専門家）。market_today.json に sr セクション（上限 120KB に引き上げ）・sr_log.json（毎朝 1 要素追記・≤300KB）を morning ⑤ の許可ファイルに追加。sr_calendar.json は読み取り専用（更新はメンテナンス PR）。
# 2026-12-01: ①-S8 群内アルファ（接頭辞 alpha-scan・平日 19:50／土曜 17:00）。group_alpha_today.json（≤2MB）・group_alpha_study.json（≤4MB・検証）。master.json には触れない。
# 2026-11-29: ①-15 個別カルテ 週次（接頭辞 karte・土曜 16:30）を追加。karte_weekly.json（≤4MB・全置換）。changepoint_watch.spec を v2.0 に（改定 6 点はメンテナンス PR で記載・適用は ①-7 v4.9）。
# 2026-11-28: ①-14 v1.2 出口研究を相乗り。exit_study.json（≤4MB・全置換）を lag-study の許可ファイルに追加。sector_group_map.json（33 業種→8 群の固定表）はメンテナンス PR で管理。
# 2026-11-27: ①-14 エントリーラグ研究（接頭辞 lag-study・土曜 15:30）を追加。gate_history の提案を抽出イベントとし、入り方（L0〜L5・P押・P指・P抜）× 評価期間の成績を entry_lag_study.json（≤4MB・全置換）に持つ。master.json には触れない。
# 2026-11-06: ①-13 打率台帳（接頭辞 signal-log・平日 21:40）を追加。判定（ゲート・手法・業績・値頃・文脈・熟成）と T+1/5/15 の値動きを結ぶ台帳 signal_log/YYYY-MM.json（≤6MB・追記と埋め戻しのみ）と集計 signal_stats.json（≤400KB・全置換）。master.json は pipeline.runs.signal_log のみ。
# 2026-10-31: ①-S5 アンソロスキャン（接頭辞 an-scan・平日 19:20・期間限定 11/02〜12/18）を追加。①-S4 と同じ器で固定ユニバース anthropic_universe.json（15 銘柄・3 層）を見る。master.json は candidates.an_momentum／an_reversal・an_scan・pipeline.runs.an_scan のみ。an_scan_today.json（上限 100KB）。終了日後は PR を出さない。
# 正典側の上限（①-8 V13(d) の grades 350KB 等）は正典の自己検証に委ね、ここでは「桁違い」だけを止める。無いものは上限なし（JSON として読めればよい）。
# 2026-12-23: ①-7 変化点ウォッチ v5.0（センサー化）が、プール全銘柄の状態を changepoint_today.json に書く（毎回全置換・上限 200KB）
SIZE_CAPS = {"issuer_watch_today.json": 300_000, "kpi_primary.json": 300_000, "activist_detail.json": 1_200_000, "activist_today.json": 200_000, "changepoint_today.json": 200_000, "value_universe.json": 900_000, "value_screen.json": 1_500_000, "activist_log.json": 600_000, "grades.json": 850_000, "pool_bars.json": 700_000, "earnings_calendar.json": 300_000, "earnings_stats.json": 300_000, "kpi_series.json": 1_000_000, "kpi_monthly.json": 300_000, "kpi_qhist.json": 900_000, "kpi_events.json": 300_000, "market_today.json": 120_000, "sr_log.json": 300_000, "ai_scan_today.json": 200_000, "dm_scan_today.json": 300_000, "an_scan_today.json": 100_000, "signal_stats.json": 400_000, "night_gate_today.json": 400_000, "gate_track.json": 6_000_000, "surge_log.json": 500_000, "own_kpi_today.json": 200_000, "ipo_path.json": 200_000, "ipo_scores.json": 600_000, "ipo_docs.json": 1_200_000, "sr_scan_today.json": 300_000, "flow_scan_today.json": 600_000, "range_ledger.json": 2_000_000, "range_study.json": 4_000_000, "flow_theme_study.json": 2_000_000, "entry_lag_study.json": 4_000_000, "exit_study.json": 4_000_000, "karte_weekly.json": 4_000_000, "group_alpha_today.json": 2_000_000, "group_alpha_study.json": 4_000_000}
GATE_HISTORY_CAP = 1_200_000
SIGNAL_LOG_CAP = 6_000_000

def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout

def show(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None

def detect_indent(raw):
    try: obj = json.loads(raw, parse_constant=_reject_const)
    except Exception: return None, None
    body = raw.rstrip("\n")  # 末尾改行の有無は書式破壊とみなさない（ルーティンにより付く／付かないが混在。差分は 1 行）
    for w in (1, 2, 4):
        if json.dumps(obj, ensure_ascii=False, indent=w) == body: return w, obj
    return None, obj

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True); ap.add_argument("--head", required=True); ap.add_argument("--title", required=True)
    ap.add_argument("--branch", default=""); ap.add_argument("--author", default="")
    a = ap.parse_args()
    fails = []; notes = []

    # 0) 対象判定（手動運用のものは 2 で抜ける）
    pre = None
    for p in POLICY:
        if a.title.startswith(p + ":") or a.title.startswith(p + "："):
            pre = p; break
    if pre is None:
        print(f"SKIP: 接頭辞が許可表に無い（手動運用）: {a.title[:60]}"); return 2
    if a.branch and not a.branch.startswith("claude/"):
        print(f"SKIP: head ブランチが claude/ で始まらない（手動運用）: {a.branch}"); return 2
    if a.author and a.author != OWNER:
        fails.append(f"PR 作者が {OWNER} ではない: {a.author}")
    pol = POLICY[pre]

    # 1) 変更ファイルの許可
    numstat = git("diff", "--numstat", a.base, a.head)
    changed = {}
    for line in numstat.splitlines():
        p = line.split("\t")
        if len(p) == 3: changed[p[2]] = (p[0], p[1])
    # 2026-12-22: git の既定の差分は、長い配列の途中が消えると行の対応づけを誤り、実際の数倍の行数を出すことがある
    # （①-7 変化点ウォッチ PR #1151: 既定 13,935 行・patience 2,057 行。中身の変更は約 2,000 行）。
    # master.json の行数は、既定と patience の小さい方で数える（全体の再整形はどちらでも大きく出る。書式は「往復一致」で別に見る）。
    if "master.json" in changed:
        for line in git("diff", "--numstat", "--patience", a.base, a.head, "--", "master.json").splitlines():
            p = line.split("\t")
            if len(p) == 3 and p[0].isdigit() and changed["master.json"][0].isdigit():
                if int(p[0]) + int(p[1]) < int(changed["master.json"][0]) + int(changed["master.json"][1]):
                    changed["master.json"] = (p[0], p[1])
    if not changed: fails.append("変更ファイルがない")
    for f in changed:
        if not any(fnmatch.fnmatch(f, g) for g in pol["files"]):
            fails.append(f"許可外のファイルを変更: {f}（{pre} が触ってよいのは {pol['files']}）")
    for f in changed:
        if f.startswith(".github/") or f in ("board.html","index.html","system.html","gate_history.html"):
            fails.append(f"ワークフロー／ボードの変更は自動マージ対象外: {f}")

    # 2) gate_history は新規作成のみ・ファイル名は日付
    for f in changed:
        if f.startswith("gate_history/"):
            if show(a.base, f) is not None: fails.append(f"既存の gate_history を書き換えている: {f}（作成後不変）")
            if not re.fullmatch(r"gate_history/\d{4}-\d{2}-\d{2}\.json", f): fails.append(f"gate_history のファイル名が日付でない: {f}")

    # 3) master.json: 行数・往復一致・キー
    if "master.json" in changed:
        add, dele = changed["master.json"]
        lines = (int(add) if add.isdigit() else 0) + (int(dele) if dele.isdigit() else 0)
        if pol["max_lines"] == 0: fails.append(f"{pre} は master.json を変更しない規則だが変更している（{lines} 行）")
        elif lines > pol["max_lines"]: fails.append(f"master.json の変更行数 {lines} が上限 {pol['max_lines']} を超えている（全体再フォーマットの疑い）")
        raw_b = show(a.base, "master.json"); raw_h = show(a.head, "master.json")
        wb, ob = detect_indent(raw_b or ""); wh, oh = detect_indent(raw_h or "")
        if oh is None: fails.append("head の master.json が JSON として読めない")
        if wh is None and oh is not None: fails.append("head の master.json が json.dumps(indent=1/2/4) のどれとも往復一致しない（書式破壊）")
        if wb is not None and wh is not None and wb != wh: fails.append(f"master.json のインデント幅が変わっている（base {wb} → head {wh}）")
        if ob is not None and oh is not None:
            for k in set(ob) | set(oh):
                if ob.get(k) != oh.get(k) and k not in pol["keys"]:
                    fails.append(f"許可外のトップレベルキーを変更: {k}（{pre} が変えてよいのは {sorted(pol['keys'])}）")
            if "candidates" in pol["keys"]:
                cb = ob.get("candidates") or {}; ch = oh.get("candidates") or {}
                for ck in set(cb) | set(ch):
                    if cb.get(ck) != ch.get(ck) and ck not in pol["cand"]:
                        fails.append(f"許可外の candidates.{ck} を変更（{pre} は {sorted(pol['cand'])} のみ）")
            if "pipeline" in pol["keys"]:
                pb = (ob.get("pipeline") or {}); ph = (oh.get("pipeline") or {})
                for pk in set(pb) | set(ph):
                    if pk != "runs" and pb.get(pk) != ph.get(pk): fails.append(f"pipeline.{pk} を変更している（runs 以外は不可）")
                rb = pb.get("runs") or {}; rh = ph.get("runs") or {}
                for rk in set(rb) | set(rh):
                    if rb.get(rk) != rh.get(rk) and rk not in pol["runs"]:
                        fails.append(f"許可外の pipeline.runs.{rk} を変更（{pre} は {sorted(pol['runs'])} のみ）")
            notes.append(f"master.json: {lines} 行変更・indent={wh}・変更キー {sorted(k for k in set(ob)|set(oh) if ob.get(k)!=oh.get(k))}")

    # 4) 他の JSON: パースとサイズ上限
    for f in changed:
        if f.endswith(".json") and f != "master.json":
            raw = show(a.head, f)
            if raw is None: notes.append(f"{f}: 削除"); continue
            try: json.loads(raw, parse_constant=_reject_const)
            except Exception as e: fails.append(f"{f} が JSON として読めない（NaN／Infinity はブラウザの JSON.parse で落ちるため不可）: {e}")
            cap = SIZE_CAPS.get(f) or (GATE_HISTORY_CAP if f.startswith("gate_history/") else (SIGNAL_LOG_CAP if f.startswith("signal_log/") else None))
            if cap and len(raw.encode("utf-8")) > cap: fails.append(f"{f} が上限 {cap} バイトを超えている（{len(raw.encode('utf-8'))}）")

    print(f"PREFIX: {pre}")
    for n in notes: print("NOTE:", n)
    if fails:
        print("FAIL:"); [print(" -", x) for x in fails]; return 1
    print("PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
