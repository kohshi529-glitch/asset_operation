# 夜間ゲート 2026-12-04

## サマリー
- 評価数: 492（プール491＋前夜提案のプール外1） / PASS: 104（PASS_DOJI 1件を含む）
- 発注可能提案数: 67件（✅50／⏳3／⏸位置不適13／⏸トラップ疑い1）
- 市場一言: 市場モード「堅調」（market.latest 2026-12-04）。PASS 比率 21.1%（陰線FAIL 309件・上髭FAIL 79件）＝プールの大半が陰線の日
- 実行モード: 通常（12/04(金)=営業日・翌 12/05(土)=休場／翌営業日 12/07(月)）
- base_day: 2026-12-04（run_at 2026-12-04T20:44:18+09:00）
- week_open: true（翌営業日が月曜）→ STEP 4.8 週末ブリーフ実行
- 📆 翌営業日 12/07: 米雇用統計明け（T+2 12/08: なし）
- 📑指数: 低減対象 提案7件／PASS12件／プール70件・新規採用 8件（index_flags 2026-10-07 公表分）・次の TOPIX 低減日 01/29 第2回/8（あと37営業日・10営業日超のため予告なし）

## 検証結果
- V1 → はい（proposals 67 = results 67 = 模擬行 67 = 通知母数 67）
- V2 → はい（PASS104=提案67+除外33+常駐観測4・status null 0）
- V3 → はい（重複0・492件）
- V4 → はい（valuation_cache 既存 static 変更 0件）
- V5 → はい（変更キー ['earnings_log', 'gyoseki_cache', 'night_gate', 'pipeline', 'profile_cache']・pipeline.runs ['night_gate']・night_gate ['pool', 'results', 'log', 'recalc_queue']）
- V6 → はい（不整合0件）
- V9 → はい（gate_history/2026-12-04.json 新規作成・verdicts/nominations 除き night_gate_today.json と完全一致）
- V10 → はい（base_day 一致（results／today／gate_history／模擬1行目））
- V11 → いいえ（+12800/-12229 W=2・往復一致で検出・仮ファイル経由で差し替え）
- V12 → はい（proposals順=results順=模擬行順）
- V13 → はい（grades 1244銘柄/698KB（gy∪va∪profile 1244）・20キー完備・nx不一致0・業種PER中央値 28業種）
- V14 → はい（method_score 保持80/null412・不一致0（{'kenmo_momentum': 16, 'stf_kakuhen': 15, 'choruko_reversal': 27, 'sr_momentum': 3, 'sr_reversal': 1, 'granville_rebound': 2, 'dm_momentum': 4, 'dm_reversal': 3, 'granville_oshime': 5, 'granville_tenkan': 4}））
- V15 → はい（PASS104件中104件付与・欠落0・不正0（業績キャッシュ値そのものが「取得不可」の7件は【調子】にその値を表示・組み立て不具合ではない））
- V16 → はい（earnings_log 511件・本夜追記3（📊3件・再計算は未実施のため grade_before は決算前のキャッシュ値）・リターン補完23・未補完279・history最大3）
- V17 → はい（pool_bars 493銘柄/414KB・先読み0・保有2銘柄すべて収録・3日ルール判定2件）
- V18 → はい（鮮度切れ21件 全件 nom_age>10・誤除外0・欠損0）
- V19 → はい（verdicts 492件（＝評価492件）・nominations 95件（新規23/再指名72）・ctx {'レンジ': 200, '不一致': 187, '合致': 67, '判定不能': 38}）
- V20 → はい（earnings_calendar 1257銘柄/191KB・nx非null 282・hist有 1176・pxd 744）
- V21 → はい（recent_pass 573銘柄・当夜提案すべて収録・保有キー0件・保有のみ銘柄0件）
- V22 → はい（十字線・位置・RS 不整合0・rs20付与 492/492）
- V8 → はい（模擬行 書式不正 0件）
- V7 → はい（必須セクション 生成済み・📅今週のカタリストを含む）
  - V11 注記: 変更は night_gate.results（492件・毎夜全置換）と pool が大半。W は往復一致で検出しており全体再フォーマットではない（他キーは V5 で不変を確認）

## 保有アラート
- 保有2銘柄・アラート6件（詳細は通知）

## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 573・日程不明 505（保有情報は使っていない）
- 📉決算反応日 12/07｜436A サイバーソリューションズ（サイバＳＯＬ）｜最後の提案 12/02（momentum 1618・⏳確認足待ち）｜当夜 FAIL_INSEN
- ⏰決算 12/10(残4営業日)｜1928 積水ハウス｜最後の提案 12/04（momentum 3389・⏸位置不適(25MA下 -3.52%／52週 30.0%)）｜当夜 PASS
- ⏰決算 12/10(残4営業日)｜2695 くら寿司｜最後の提案 12/04（reversal 1697・✅即時可）｜当夜 PASS
- ⏰決算 12/10(残4営業日)｜9627 Ain Holdings Inc.｜最後の提案 12/04（reversal 5190・✅即時可）｜当夜 PASS
- ⏰決算 12/11(残5営業日)｜446A ノースサンド｜最後の提案 12/03（oshime 2550.5・⏳待機: 到達まで乖離-9.9%）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/08(残2営業日)｜6387 SAMCO, Inc.｜最後の提案 12/03（momentum 6730・⏸位置不適(52週 22.1%)）｜当夜 FAIL_INSEN
- ⏰決算 12/11(残5営業日)｜9556 INTLOOP, Inc.｜最後の提案 12/03（momentum 1852・⏸位置不適(52週 14.7%)）｜当夜 FAIL_INSEN
- ⏰決算 12/11(残5営業日)｜456A Human Made Inc.｜最後の提案 12/02（oshime 1969・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/09(残3営業日)｜7678 ASAKUMA CO.,LTD.｜最後の提案 12/01（momentum 4360・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/10(残4営業日)｜3491 ＧＡ　ｔｅｃｈｎｏｌｏｇｉｅｓ（ＧＡテクノ）｜最後の提案 11/27（momentum 1471・⏸位置不適(52週 27.4%)）｜当夜 FAIL_INSEN
- ⏰決算 12/11(残5営業日)｜6336 石井表記｜最後の提案 11/17（reversal 1164・✅即時可）｜当夜 評価外
- ⏰決算 12/11(残5営業日)｜218A Liberaware｜最後の提案 11/11（changepoint 830・✅即時可）｜当夜 評価外
- ⏰決算 12/08(残2営業日)｜9824 泉州電業｜最後の提案 11/11（momentum 7880・⏸位置不適(25MA下 -2.36%)）｜当夜 FAIL_INSEN
- ⏰決算 12/08(残2営業日)｜1436 GreenEnergy & Company｜最後の提案 11/10（reversal 1368・✅即時可）｜当夜 評価外
- ⏰決算 12/11(残5営業日)｜4075 ブレインズテクノロジー｜最後の提案 11/09（reversal 1037・✅即時可）｜当夜 評価外
- 📋カルテ窓 12/28(残16営業日)｜2685 AND ST HD Co.Ltd.｜最後の提案 12/04（momentum 2924・⏳確認足待ち）｜当夜 PASS_DOJI
- 📋カルテ窓 12/25(残15営業日)｜7630 壱番屋｜最後の提案 12/03（momentum 1242・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/24(残14営業日)｜8276 平和堂｜最後の提案 12/02（momentum 2670・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 12/28(残16営業日)｜3549 クスリのアオキホールディングス｜最後の提案 11/09（momentum 5128・✅即時可）｜当夜 評価外

## 📅今週のカタリスト
- (a) 今週のカタリスト（PASS/PASS_DOJI 銘柄の決算・catalyst_schedule）:
  - 12/08(火) FOLIO HD(677A)・パイフォトニクス(680A)・Berry(681A) BB申込期限 12/08
  - 12/09(水) IGホールディングス(686A)・コネクティ(688A)・GROWTH VERSE(710A) BB申込期限 12/09(BB12/03-09)
  - 12/09(水) NOTA(673A) 東証グロース上場予定
  - 12/10(木) 1928 積水ハウス — 決算（第3四半期）
  - 12/10(木) 2695 くら寿司 — 決算（本決算）
  - 12/10(木) 9627 Ain Holdings Inc. — 決算（第2四半期）
  - 12/10(木) IGホールディングス(686A)・コネクティ(688A)・GROWTH VERSE(710A) 公開価格決定予定
  - 12/10(木) ユニテックフーズ(711A) BB申込期限 12/10(BB12/07-10)
  - 12/11(金) 3399 Maruchiyo Yamaokaya Corporation — 決算（第3四半期）
  - 12/11(金) Beyont(674A) 東証グロース上場予定
  - 12/11(金) ユニテックフーズ(711A) 公開価格決定予定
- (b) 今週の市場イベント（日付計算）:
  - 12/07(月) 米雇用統計明け
  - 12/10(木) FOMC明け（結果は日本時間早朝）
  - 12/11(金) メジャーSQ
  - 補足（検索スニペット）: FOMC 12/08〜09（結果は 12/10 早朝）・米11月CPI 12/10
- (c) 週末材料: 該当なし（金曜夜の実行。base_day 大引け以降の開示は📢開示と⚡材料後出しで扱った）
- (d) theme_watch 点灯: なし／changepoint_watch 点灯: 4743 ITFOR Inc.（🔔）
- カタリストは日程であって売買理由ではない。跨ぐか手仕舞うかは事前に決める（教訓⑲）

## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜2026-12-03の提案133件 → 約定101・不約定32・判定不能0（2026-12-04 の足で判定）
  - 6998 momentum 不約定（注文 2926・始値 2969・高値 2971・安値 2800）
  - 7480 momentum 約定 3745 → 終値 3645（-2.67%）
  - 6862 momentum 約定 3140 → 終値 2896（-7.77%）
  - 421A momentum 不約定（注文 3285・始値 3410・高値 3410・安値 3235）
  - 4434 momentum 約定 3070 → 終値 3090（+0.65%）
  - 135A momentum 約定 3480 → 終値 3280（-5.75%）
  - 212A momentum 約定 2800 → 終値 2766（-1.21%）
  - 4286 momentum 約定 1751 → 終値 1698（-3.03%）
  - 6071 momentum 約定 841 → 終値 837（-0.48%）
  - 4377 momentum 約定 2584 → 終値 2580（-0.15%）
  - 9556 momentum 約定 1852 → 終値 1805（-2.54%）
  - 4053 momentum 約定 578 → 終値 600（+3.81%）
  - 4258 momentum 不約定（注文 6750・始値 7460・高値 7700・安値 7000）
  - 1435 momentum 約定 164 → 終値 163（-0.61%）
  - 5821 momentum 約定 3630 → 終値 3500（-3.58%）
  - 7409 momentum 約定 1180 → 終値 1131（-4.15%）
  - 8151 momentum 不約定（注文 1865・始値 1888・高値 1925・安値 1863）
  - 6167 momentum 約定 1153 → 終値 1131（-1.91%）
  - 6387 momentum 不約定（注文 6730・始値 6860・高値 7530・安値 6310）
  - 8336 reversal 約定 2369 → 終値 2319（-2.11%）
  - 3498 reversal 約定 6120 → 終値 6020（-1.63%）
  - 5703 reversal 約定 2525 → 終値 2450（-2.97%）
  - 6914 reversal 約定 3055 → 終値 2971（-2.75%）
  - 6474 reversal 約定 1029 → 終値 977（-5.05%）
  - 4188 reversal 約定 1148.5 → 終値 1102.5（-4.01%）
  - 8154 reversal 約定 5230 → 終値 5100（-2.49%）
  - 5186 reversal 約定 6650 → 終値 6500（-2.26%）
  - 7004 reversal 約定 1004 → 終値 974（-2.99%）
  - 8919 reversal 約定 2827 → 終値 2840（+0.46%）
  - 9037 reversal 約定 1626 → 終値 1634（+0.49%）
  - 1968 reversal 約定 2365 → 終値 2315（-2.11%）
  - 1926 reversal 約定 1053 → 終値 1042（-1.04%）
  - 4272 reversal 約定 1913 → 終値 1862.5（-2.64%）
  - 4975 reversal 約定 5530 → 終値 5330（-3.62%）
  - 5602 reversal 約定 1446 → 終値 1438（-0.55%）
  - 4095 reversal 約定 1713 → 終値 1711（-0.12%）
  - 4043 reversal 約定 3766 → 終値 3615（-4.01%）
  - 4061 reversal 約定 2903 → 終値 2819.5（-2.88%）
  - 8966 momentum 不約定（注文 114800・始値 114500・高値 114700・安値 113600）
  - 8508 reversal 約定 644 → 終値 634（-1.55%）
  - 7821 reversal 約定 1870 → 終値 1888（+0.96%）
  - 8343 reversal 約定 1290 → 終値 1259（-2.40%）
  - 7389 reversal 約定 1490 → 終値 1483（-0.47%）
  - 3205 momentum 約定 738 → 終値 735（-0.41%）
  - 5246 momentum 不約定（注文 894・始値 937・高値 949・安値 880）
  - 9962 momentum 約定 3945 → 終値 3746（-5.04%）
  - 2331 momentum 約定 1471.5 → 終値 1471.5（+0.00%）
  - 6850 momentum 不約定（注文 2055・始値 2052・高値 2054・安値 1996）
  - 1980 momentum 約定 3705 → 終値 3600（-2.83%）
  - 7747 momentum 不約定（注文 4365・始値 4300・高値 4348・安値 4202）
  - 4063 momentum 約定 6234 → 終値 5979（-4.09%）
  - 6988 momentum 約定 3860 → 終値 3718（-3.68%）
  - 6834 reversal 約定 4660 → 終値 4255（-8.69%）
  - 4062 reversal 約定 6537 → 終値 6052（-7.42%）
  - 6857 reversal 約定 29680 → 終値 27950（-5.83%）
  - 7433 reversal 約定 1580 → 終値 1569（-0.70%）
  - 6613 reversal 約定 1728 → 終値 1655（-4.22%）
  - 4182 reversal 約定 3356 → 終値 3181（-5.21%）
  - 6779 reversal 約定 1996 → 終値 1855（-7.06%）
  - 2760 reversal 約定 4320 → 終値 4170（-3.47%）
  - 6762 reversal 約定 2631 → 終値 2468.5（-6.18%）
  - 7735 reversal 約定 8399 → 終値 7718（-8.11%）
  - 6227 reversal 約定 4340 → 終値 4020（-7.37%）
  - 5384 reversal 約定 3080 → 終値 2945（-4.38%）
  - 6752 reversal 約定 3335 → 終値 3169（-4.98%）
  - 8159 reversal 約定 4630 → 終値 4540（-1.94%）
  - 255A reversal 約定 3925 → 終値 3755（-4.33%）
  - 5208 reversal 約定 2286 → 終値 2199（-3.81%）
  - 6643 reversal 約定 4890 → 終値 4855（-0.72%）
  - 6501 reversal 約定 5739 → 終値 5682（-0.99%）
  - 2802 reversal 約定 4470 → 終値 4344（-2.82%）
  - 6146 reversal 約定 48900 → 終値 45760（-6.42%）
  - 6723 reversal 約定 2958.5 → 終値 2809.5（-5.04%）
  - 9984 reversal 約定 3409 → 終値 3169（-7.04%）
  - 3407 momentum 約定 1734 → 終値 1664.5（-4.01%）
  - 4307 momentum 不約定（注文 6960・始値 7200・高値 7359・安値 6980）
  - 4684 momentum 約定 6600 → 終値 6648（+0.73%）
  - 8766 momentum 約定 605.9 → 終値 605.1（-0.13%）
  - 8309 momentum 不約定（注文 1746.5・始値 1725・高値 1734.5・安値 1685.5）
  - 4716 momentum 不約定（注文 10470・始値 10595・高値 10680・安値 10355）
  - 6963 reversal 約定 3188 → 終値 3010（-5.58%）
  - 7267 oshime 約定 1809.5 → 終値 1834（+1.35%）
  - 5367 reversal 約定 1047 → 終値 992（-5.25%）
  - 4478 reversal 約定 2872 → 終値 2835（-1.29%）
  - 2914 reversal 約定 6104 → 終値 6088（-0.26%）
  - 2875 momentum 約定 11595 → 終値 11705（+0.95%）
  - 7630 momentum 不約定（注文 1242・始値 1240・高値 1241・安値 1239）
  - 9064 reversal 約定 2302 → 終値 2360（+2.52%）
  - 408A reversal 約定 245.2 → 終値 238.3（-2.81%）
  - 3252 momentum 約定 2883 → 終値 2851（-1.11%）
  - 3002 momentum 不約定（注文 4405・始値 4390・高値 4400・安値 4320）
  - 141A momentum 約定 4205 → 終値 4210（+0.12%）
  - 1938 momentum 約定 2909 → 終値 2829（-2.75%）
  - 2429 momentum 約定 3050 → 終値 3020（-0.98%）
  - 3231 momentum 不約定（注文 893.8・始値 887・高値 887・安値 873.8）
  - 5461 momentum 約定 2125 → 終値 2122（-0.14%）
  - 8801 momentum 約定 1523.5 → 終値 1503.5（-1.31%）
  - 8803 momentum 約定 2316 → 終値 2319（+0.13%）
  - 446A oshime 不約定（注文 2550.5・始値 2981・高値 3065・安値 2906）
  - 9551 oshime 不約定（注文 3587.2・始値 3765・高値 3770・安値 3705）
  - 7537 oshime 不約定（注文 2028.5・始値 2180・高値 2196・安値 2078）
  - 153A oshime 不約定（注文 2251.2・始値 2472・高値 2547・安値 2315）
  - 3968 oshime 不約定（注文 810.8・始値 867・高値 927・安値 862）
  - 8410 oshime 約定 347.2 → 終値 344.2（-0.86%）
  - 2326 oshime 不約定（注文 5613.9・始値 6280・高値 6650・安値 6260）
  - 6947 oshime 不約定（注文 5279.1・始値 5740・高値 5950・安値 5600）
  - 4475 oshime 不約定（注文 2418.2・始値 3240・高値 3290・安値 2941）
  - 4398 oshime 不約定（注文 2257.8・始値 2420・高値 2597・安値 2325）
  - 9889 oshime 不約定（注文 2083.2・始値 2165・高値 2260・安値 2150）
  - 4228 oshime 不約定（注文 702.1・始値 748・高値 748・安値 723）
  - 3697 oshime 不約定（注文 1113.1・始値 1212・高値 1324.5・安値 1210.5）
  - 6570 reversal 約定 3020 → 終値 2942（-2.58%）
  - 3753 reversal 約定 240 → 終値 235（-2.08%）
  - 7713 reversal 約定 2768 → 終値 2625（-5.17%）
  - 8050 reversal 約定 9448 → 終値 8578（-9.21%）
  - 4431 reversal 約定 3100 → 終値 3025（-2.42%）
  - 7083 reversal 約定 1050 → 終値 1059（+0.86%）
  - 6638 reversal 約定 2032 → 終値 1992（-1.97%）
  - 5599 reversal 不約定（注文 1458・始値 1750・高値 1750・安値 1521）
  - 8070 reversal 約定 1056 → 終値 1042（-1.33%）
  - 3858 reversal 不約定（注文 439・始値 519・高値 519・安値 519）
  - 3077 reversal 約定 1009 → 終値 1012（+0.30%）
  - 4192 reversal 約定 309 → 終値 294（-4.85%）
  - 5803 changepoint 約定 2597.5 → 終値 2468（-4.99%）
  - 6866 changepoint 約定 9020 → 終値 8710（-3.44%）
  - 7318 changepoint 不約定（注文 869・始値 872・高値 934・安値 871）
  - 8697 changepoint 約定 2275 → 終値 2256.5（-0.81%）
  - 9218 changepoint 約定 748 → 終値 750（+0.27%）
  - 5590 changepoint 約定 643 → 終値 640（-0.47%）
  - 593A changepoint 約定 1841 → 終値 1791（-2.72%）
  - 6597 changepoint 不約定（注文 2398・始値 2748・高値 2765・安値 2542）
  - 4071 changepoint 約定 1918 → 終値 1865（-2.76%）
  - 4493 changepoint 不約定（注文 1951・始値 2211・高値 2300・安値 2018）

## 模擬テンプレ
```
# base_day 2026-12-04 ／ 提案67件
# 使い方: 参戦する0〜3銘柄の行だけをコピーし、｜の後ろに参戦理由を書いてポジション株PJへ送る。
# 選ばなかった行は送らなくてよい（全行に理由を書く必要はない）。見送りは末尾の1行で足りる。
# 特定銘柄を理由つきで見送る場合のみ『模擬 見送り {code} ｜{理由}』を送る。
模擬 4743 kenmo_momentum 逆指値1580 SL1484.3 単元100 ｜
模擬 6238 kenmo_newhigh 逆指値1753 SL1646.9 単元100 ｜
模擬 9037 choruko_reversal 指値1634 SL1562 単元100 ｜
模擬 9627 choruko_reversal 指値5190 SL4915 単元100 ｜
模擬 3097 choruko_reversal 指値5730 SL5580 単元100 ｜
模擬 9065 choruko_reversal 指値1574.5 SL1530.5 単元100 ｜
模擬 6412 choruko_reversal 指値1973 SL1943 単元100 ｜
模擬 9303 choruko_reversal 指値3805 SL3730 単元100 ｜
模擬 2685 choruko_reversal 逆指値2924 SL2840 単元100 ｜
模擬 3038 choruko_reversal 指値2769.5 SL2644 単元100 ｜
模擬 4967 choruko_reversal 指値6234 SL6027 単元100 ｜
模擬 7157 choruko_reversal 指値1179 SL1126 単元100 ｜
模擬 3091 stf_kakuhen 逆指値3001 SL2820 単元100 ｜
模擬 9434 stf_kakuhen 逆指値241.4 SL226.8 単元100 ｜
模擬 9432 ai_reversal 指値173.5 SL165 単元100 ｜
模擬 7832 sr_momentum 逆指値7196 SL6763.3 単元100 ｜
模擬 4568 sr_momentum 逆指値2949.5 SL2772.1 単元100 ｜
模擬 7267 sr_reversal 指値1834 SL1774 単元100 ｜
模擬 7550 dm_momentum 逆指値13340 SL12534.9 単元100 ｜
模擬 3197 dm_momentum 逆指値3666 SL3445.1 単元100 ｜
模擬 9861 dm_momentum 逆指値5142 SL4832.5 単元100 ｜
模擬 8282 dm_momentum 逆指値1833.5 SL1723 単元100 ｜
模擬 3028 dm_momentum 逆指値2671 SL2509.8 単元100 ｜
模擬 9143 dm_momentum 逆指値1668 SL1567.4 単元100 ｜
模擬 2809 dm_momentum 逆指値4948 SL4650.2 単元100 ｜
模擬 2801 dm_momentum 逆指値1791.5 SL1683.5 単元100 ｜
模擬 2229 dm_momentum 逆指値3450 SL3242.1 単元100 ｜
模擬 2587 dm_momentum 逆指値5385 SL5061 単元100 ｜
模擬 2670 dm_momentum 逆指値3256 SL3059.7 単元100 ｜
模擬 2810 dm_momentum 逆指値5013 SL4711.3 単元100 ｜
模擬 2875 dm_momentum 逆指値11740 SL11030.9 単元100 ｜
模擬 9948 dm_momentum 逆指値3705 SL3478 単元100 ｜
模擬 9042 dm_momentum 逆指値4977 SL4677.4 単元100 ｜
模擬 9531 dm_momentum 逆指値7257 SL6820.6 単元100 ｜
模擬 9602 dm_momentum 逆指値1930.5 SL1814.2 単元100 ｜
模擬 9064 dm_reversal 指値2360 SL2202 単元100 ｜
模擬 7581 dm_reversal 指値8680 SL8633.2 単元100 ｜
模擬 9021 dm_reversal 指値3192 SL3115 単元100 ｜
模擬 7516 dm_reversal 指値4900 SL4660 単元100 ｜
模擬 3048 dm_reversal 指値1818 SL1739 単元100 ｜
模擬 2267 dm_reversal 指値2827.5 SL2613.5 単元100 ｜
模擬 2695 dm_reversal 指値1697 SL1643 単元100 ｜
模擬 3391 granville_tenkan 逆指値2515 SL2363.6 単元100 ｜
模擬 2730 granville_tenkan 逆指値2621 SL2462.8 単元100 ｜
模擬 6099 granville_tenkan 逆指値801 SL752 単元100 ｜
模擬 5461 granville_tenkan 逆指値2129 SL2000.3 単元100 ｜
模擬 9003 granville_tenkan 逆指値2548.5 SL2395.1 単元100 ｜
模擬 4540 granville_tenkan 逆指値3945 SL3707.4 単元100 ｜
模擬 2264 granville_tenkan 逆指値1244 SL1168.9 単元100 ｜
模擬 8803 granville_tenkan 逆指値2322 SL2181.7 単元100 ｜
模擬 9007 granville_tenkan 逆指値1774.5 SL1667.6 単元100 ｜
模擬 1928 granville_tenkan 逆指値3389 SL3184.7 単元100 ｜
模擬 7649 granville_tenkan 逆指値1364 SL1281.7 単元100 ｜
模擬 9869 granville_tenkan 逆指値6820 SL6401.4 単元100 ｜
模擬 9936 granville_tenkan 逆指値2972 SL2792.7 単元100 ｜
模擬 2001 granville_tenkan 逆指値3060 SL2871.7 単元100 ｜
模擬 2432 granville_tenkan 逆指値2642 SL2483 単元100 ｜
模擬 9823 granville_tenkan 逆指値1023 SL960.7 単元100 ｜
模擬 8173 granville_oshime 指値4405 SL4381.4 単元100 ｜
模擬 3547 granville_oshime 指値1931 SL1921.3 単元100 ｜
模擬 2384 granville_oshime 指値5680 SL5656 単元100 ｜
模擬 6947 granville_oshime 指値5290 SL5261.2 単元100 ｜
模擬 4373 granville_oshime 指値1177 SL1171.2 単元100 ｜
模擬 7504 granville_oshime 指値5450 SL5425 単元100 ｜
模擬 2664 granville_oshime 指値4120 SL4101 単元100 ｜
模擬 3377 granville_rebound 指値427 SL418 単元100 ｜
模擬 3858 granville_rebound 指値519 SL323 単元100 ｜
模擬 見送り ｜
```

## PASS内訳
- PASS 104件 = 提案 67件（✅即時可50／⏳待機・確認足待ち3／⏸位置不適13／⏸トラップ疑い1） + 常駐観測（提案なし）4件 + 除外 33件（型不一致6（うち十字線0）/材料後出し6/鮮度切れ21/その他0）
  - 3556 RenetJapanGroup, Inc.｜⛔提案なし(材料後出し)
  - 4768 OTSUKA CORPORATION｜⛔提案なし(指名鮮度切れ 14営業日)（nom_age 14）
  - 9008 Keio Corporation｜⛔提案なし(材料後出し)
  - 9468 カドカワ｜⛔提案なし(指名鮮度切れ 14営業日)（nom_age 14）
  - 9048 名古屋鉄道｜⛔提案なし(指名鮮度切れ 14営業日)（nom_age 14）
  - 9202 ANAホールディングス｜⛔型不一致(既に支持帯以下)
  - 2702 日本マクドナルドホールディングス｜⛔提案なし(材料後出し)
  - 8113 ユニ・チャーム｜⛔型不一致(既に支持帯以下)
  - 9006 Keikyu Corporation｜⛔提案なし(材料後出し)
  - 9075 福山通運｜⛔提案なし(指名鮮度切れ 15営業日)（nom_age 15）
  - 4507 塩野義製薬｜⛔提案なし(指名鮮度切れ 17営業日)（nom_age 17）
  - 2502 Asahi Group Holdings, Ltd.｜⛔提案なし(指名鮮度切れ 16営業日)（nom_age 16）
  - 2206 江崎グリコ｜⛔提案なし(指名鮮度切れ 18営業日)（nom_age 18）
  - 417A ブルーゾーンホールディングス｜⛔提案なし(指名鮮度切れ 18営業日)（nom_age 18）
  - 9956 Valor Holdings Co., Ltd.｜⛔提案なし(指名鮮度切れ 17営業日)（nom_age 17）
  - 8056 ＢＩＰＲＯＧＹ｜⛔提案なし(指名鮮度切れ 20営業日)（nom_age 20）
  - 9045 Keihan Holdings Co., Ltd.｜⛔提案なし(材料後出し)
  - 9735 セコム｜⛔提案なし(指名鮮度切れ 16営業日)（nom_age 16）
  - 9025 Konoike Transport Co., Ltd.｜⛔提案なし(指名鮮度切れ 14営業日)（nom_age 14）
  - 9404 Nippon Television Holdings, Inc.｜⛔提案なし(指名鮮度切れ 14営業日)（nom_age 14）
  - 9605 Toei Company, Ltd.｜⛔提案なし(指名鮮度切れ 11営業日)（nom_age 11）
  - 3182 オイシックス｜⛔提案なし(指名鮮度切れ 19営業日)（nom_age 19）
  - 4543 Terumo Corporation｜⛔提案なし(指名鮮度切れ 13営業日)（nom_age 13）
  - 3673 ブロードリーフ｜⛔提案なし(指名鮮度切れ 20営業日)（nom_age 20）
  - 9621 CTI Engineering Co., Ltd.｜⛔型不一致(既に支持帯以下)
  - 4674 クレスコ｜⛔提案なし(指名鮮度切れ 15営業日)（nom_age 15）
  - 3661 m-up holdings, Inc.｜⛔型不一致(既に支持帯以下)
  - 3399 Maruchiyo Yamaokaya Corporation｜⛔型不一致(既に支持帯以下)
  - 5036 日本ビジネスシステムズ｜⛔提案なし(指名鮮度切れ 20営業日)（nom_age 20）
  - 4432 ウイングアーク１ｓｔ｜⛔型不一致(既に支持帯以下)
  - 4686 JUSTSYSTEMS CORPORATION｜⛔提案なし(指名鮮度切れ 13営業日)（nom_age 13）
  - 5033 Nulab Inc.｜⛔提案なし(材料後出し)
  - 3371 ソフトクリエイトホールディングス｜⛔提案なし(指名鮮度切れ 18営業日)（nom_age 18）

## 5手法銘柄
- 4249 MORIROKU COMPANY LTD.｜kenmo_momentum｜🚀確変 💎割安｜FAIL_INSEN｜終値2740.0｜💰27.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変 🟢値頃｜FAIL_INSEN｜終値2823.0｜💰28.1万円｜—｜⚠日程不明 📐進捗 上振れ 67.5%
- 7480 スズデン｜granville_rebound/granville_oshime/kenmo_momentum｜🚀確変 ⚪妥当｜FAIL_INSEN｜終値3645.0｜💰35.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6862 ミナト HD｜granville_rebound/kenmo_momentum｜🚀確変 💎割安｜FAIL_INSEN｜終値2896.0｜💰29.9万円｜—｜⚠日程不明 📐進捗 上振れ 33.9%
- 7637 Hakudo Co., Ltd.｜kenmo_momentum｜🚀確変 🟢値頃｜FAIL_INSEN｜終値3295.0｜💰33.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 23.6%
- 4434 Serverworks Co., Ltd.｜kenmo_momentum｜🚀確変 🟢値頃｜FAIL_UWAHIGE｜終値3090.0｜💰28.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🚀確変 ⚪妥当｜FAIL_INSEN｜終値3265.0｜💰34.8万円｜—｜⚠日程不明
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調 💎割安｜FAIL_INSEN｜終値1198.0｜💰12.3万円｜—｜⚠日程不明 📐進捗 上振れ 44.7%
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値2078.0｜💰19.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📐進捗 上振れ 34.3%
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値1456.0｜💰21.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 12/25(残15営業日)
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値3280.0｜💰41.0万円｜—｜
- 212A FIT EASY Inc.｜kenmo_momentum｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値2766.0｜💰27.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 4286 CL Holdings Inc.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値1698.0｜💰16.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 🎯2手法一致 🎯
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値3195.0｜💰31.8万円｜—｜⚠日程不明 📐進捗 上振れ 85.9%
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値1558.0｜💰15.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 37.3%
- 147A SORACOM,INC.｜kenmo_momentum｜🔥絶好調 🟡やや割高｜FAIL_INSEN｜終値1051.0｜💰10.9万円｜—｜⚠日程不明 📐進捗 上振れ 17.7%
- 2975 Star Mica Holdings Co., Ltd.｜kenmo_momentum｜🔥絶好調 💎割安｜FAIL_INSEN｜終値1039.0｜💰10.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📐進捗 上振れ 23.9%
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調 💎割安｜FAIL_INSEN｜終値536.0｜💰5.4万円｜—｜⚠日程不明 📐進捗 遅れ -80.0%
- 6071 IBJ, Inc.｜kenmo_momentum/kenmo_newhigh/stf_kakuhen/granville_rebound｜🔥絶好調 🟢値頃｜FAIL_UWAHIGE｜終値837.0｜💰8.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4377 Ｇ－ワンキャリア｜stf_kakuhen/granville_oshime/kenmo_momentum｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値2580.0｜💰24.2万円｜—｜⚠日程不明 📐進捗 上振れ 15.9%
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調 💎割安｜FAIL_INSEN｜終値1805.0｜💰22.6万円｜—｜⏰決算 12/11(残5営業日)
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値600.0｜💰5.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4771 F&M Co., Ltd.｜kenmo_momentum｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値2968.0｜💰28.8万円｜—｜⚠日程不明 📐進捗 上振れ 68.0%
- 4258 AMIYA Corporation｜granville_oshime/granville_rebound/kenmo_momentum｜🔥絶好調 🟡やや割高｜FAIL_INSEN｜終値7180.0｜💰65.2万円｜—｜⚠日程不明 ⚡材料後出し
- 1435 robot home Inc.｜kenmo_momentum｜⚡好調 💎割安｜FAIL_INSEN｜終値163.0｜💰1.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 24.8%
- 146A Columbia Works Inc.｜kenmo_momentum｜⚡好調 💎割安｜FAIL_INSEN｜終値3065.0｜💰34.1万円｜—｜⚠日程不明
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調 💎割安｜PASS｜終値900.0｜💰9.0万円｜⛔提案なし(材料後出し)｜⚠日程不明 ⚡材料後出し
  > 【業態】ネットリユース「NET OFF」・ネットリサイクル「ReNet」運営。自治体連携。海外から人材紹介。
  > 【いま】終値900円・直近5日+5.14%・👥主要株主・大量保有第三者割当による新株式、第26回新株予約権および第27回新株予約権の発行に係る払込の完了ならびに主要株主の異動に関するお知らせ
  > 【調子】⚡好調（7/13）
  > 【水準】💎割安（6.0/7）— PER12.77倍・PEG0.490・52週31.4% ／ 💰単元9.0万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 5821 Hirakawa Hewtech Corp.｜kenmo_momentum｜⚡好調 🟢値頃｜FAIL_INSEN｜終値3500.0｜💰35.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 11.8%
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値1131.0｜💰14.8万円｜—｜⚠日程不明
- 558A SQUEEZE Inc.｜kenmo_momentum/kenmo_newhigh｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値6080.0｜💰64.0万円｜—｜⚠日程不明
- 7678 ASAKUMA CO.,LTD.｜granville_oshime/kenmo_momentum/kenmo_newhigh｜⚡好調 🔴過熱｜FAIL_UWAHIGE｜終値4490.0｜💰43.3万円｜—｜⏰決算 12/09(残3営業日)
- 8151 東陽テクニカ｜changepoint🔔/changepoint🔔🔔/kenmo_momentum｜⚡好調 💎割安｜FAIL_INSEN｜終値1863.0｜💰18.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9554 AViC Co. Ltd.｜kenmo_momentum｜⚡好調 💎割安｜FAIL_INSEN｜終値1551.0｜💰15.9万円｜—｜⚠日程不明
- 262A INTERMESTIC INC.｜kenmo_momentum｜⚡好調 💎割安｜FAIL_INSEN｜終値1423.0｜💰14.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -10.9% ⚡材料後出し
- 3798 ULS Group Incorporated｜kenmo_momentum/granville_tenkan｜✅順調 💎割安｜FAIL_UWAHIGE｜終値501.0｜💰4.7万円｜—｜⚠日程不明 📐進捗 遅れ -12.6%
- 4743 ITFOR Inc.｜kenmo_momentum/changepoint🔔｜✅順調 💎割安｜PASS｜終値1578.0｜💰15.8万円｜momentum 逆指値1580 SL1484.3 上限1595.8 乖離0.1%（⏸位置不適(52週 22.2%)）｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.4% 📆雇用統計明け
  > 【業態】未取得（次回以降に取得）
  > 【いま】終値1,578円・直近5日+1.94%・📌その他重要開示SESSAパートナーズによるアナリストレポート発行のお知らせ（2027年3月期第2四半期）
  > 【調子】✅順調（4/13）
  > 【水準】💎割安（6.0/7）— PER12.31倍・PEG0.590・52週22.2% ／ 💰単元15.8万円
  > 【戦略】当日高値超えの逆指値1580円で順張り参戦を検討。上限1595.8円・SL1484.3円目安
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜✅順調 🟡やや割高｜FAIL_INSEN｜終値1131.0｜💰11.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6387 SAMCO, Inc.｜kenmo_momentum｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値6390.0｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⏰決算 12/08(残2営業日)
- 6943 ＮＫＫスイッチズ｜kenmo_newhigh｜🚀確変 🟢値頃｜FAIL_INSEN｜終値6790.0｜💰71.5万円｜—｜⚠日程不明
- 1960 サンテック｜kenmo_newhigh｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値1849.0｜💰17.9万円｜—｜⚠日程不明 📐進捗 上振れ 62.5%
- 6238 フリュー｜kenmo_newhigh｜⚡好調 🟡やや割高｜PASS｜終値1740.0｜💰17.4万円｜momentum 逆指値1753 SL1646.9 上限1770.5 乖離0.7%｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -10.1% 📆雇用統計明け
  > 【業態】プリントシール機、開発・販売で圧倒的。関連の消耗品や有料アプリ会員が拡大。
  > 【いま】終値1,740円・直近5日-6.40%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟡やや割高（2.0/7）— PER18.43倍・PEG0.872・52週80.9% ／ 💰単元17.4万円
  > 【戦略】当日高値超えの逆指値1753円で順張り参戦を検討。上限1770.5円・SL1646.9円目安
- 9204 Skymark Airlines Inc.｜kenmo_newhigh｜🔻悪化 🔴過熱｜FAIL_INSEN｜終値563.0｜💰5.8万円｜—｜⚠日程不明
- 8336 Musashino Bank, Ltd.｜choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2319.0｜💰23.8万円｜—｜⚠日程不明
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値801.0｜💰8.3万円｜—｜⚠日程不明
- 9107 Kawasaki Kisen Kaisha, Ltd.｜choruko_reversal｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値3261.0｜💰32.4万円｜—｜⚠日程不明
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値6020.0｜💰61.0万円｜—｜
- 5444 大和工業｜choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値10890.0｜💰111.2万円｜—｜⚠日程不明 📐進捗 遅れ -11.8%
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値1614.0｜💰16.5万円｜—｜⚠日程不明 📐進捗 上振れ 12.4%
- 6474 Nachi-Fujikoshi Corp.｜choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値977.0｜💰9.8万円｜—｜📐進捗 上振れ 57.3%
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2295.0｜💰25.4万円｜—｜📋カルテ窓 01/05(残20営業日)
- 5703 日本軽金属ホールディングス（日軽金ＨＤ）｜choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2450.0｜💰25.1万円｜—｜⚠日程不明
- 6914 OPTEX GROUP Company Limited｜choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2971.0｜💰28.9万円｜—｜⚠日程不明 ⚡材料後出し
- 167A リョーサン菱洋ホールディングス（リョー菱ＨＤ）｜choruko_reversal｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値3100.0｜💰30.4万円｜—｜⚠日程不明 📐進捗 上振れ 53.4%
- 4188 三菱ケミカルグループ｜sr_universe/choruko_reversal｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値1102.5｜💰11.0万円｜—｜⚠日程不明 📐進捗 遅れ -55.9%
- 6588 東芝テック｜choruko_reversal｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値2584.0｜💰25.4万円｜—｜⚠日程不明
- 6724 セイコーエプソン｜choruko_reversal｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値2872.0｜💰28.4万円｜—｜⚠日程不明 📐進捗 上振れ 24.7%
- 6952 カシオ｜choruko_reversal｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値2255.0｜💰21.0万円｜—｜⚠日程不明 📐進捗 上振れ 18.1%
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2453.0｜💰26.5万円｜—｜⚠日程不明
- 8388 阿波銀行｜granville_rebound/granville_oshime/choruko_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値1667.0｜💰16.6万円｜—｜⚠日程不明
- 8133 伊藤忠エネクス｜choruko_reversal｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値1991.0｜💰20.1万円｜—｜⚠日程不明 📐進捗 上振れ 83.7%
- 3964 オークネット｜granville_tenkan/choruko_reversal｜⚡好調 💎割安｜FAIL_INSEN｜終値1199.0｜💰12.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8154 加賀電子｜choruko_reversal/granville_rebound/granville_oshime/stf_kakuhen｜⚡好調 💎割安｜FAIL_INSEN｜終値5100.0｜💰48.8万円｜—｜⚠日程不明 📐進捗 上振れ 11.4%
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調 💎割安｜FAIL_INSEN｜終値2117.0｜💰22.9万円｜—｜⚠日程不明
- 6448 ブラザー工業（ブラザー）｜choruko_reversal｜⚡好調 🟢値頃｜FAIL_INSEN｜終値4470.0｜💰44.0万円｜—｜⚠日程不明 📐進捗 上振れ 47.8% ⚡材料後出し
- 4634 ａｒｔｉｅｎｃｅ（ａｒｔｉｅｎ）｜choruko_reversal｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値5020.0｜💰51.0万円｜—｜⚠日程不明 📐進捗 上振れ 13.7%
- 5186 ニッタ｜choruko_reversal/granville_rebound｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値6500.0｜💰65.4万円｜—｜⚠日程不明 📐進捗 上振れ 21.2%
- 3116 Toyota Boshoku Corp.｜choruko_reversal/sr_universe｜⚡好調 💎割安｜FAIL_INSEN｜終値2052.5｜💰20.8万円｜—｜⚠日程不明
- 7004 Kanadevia Corporation｜choruko_reversal｜⚠減速 💎割安｜FAIL_INSEN｜終値974.0｜💰9.8万円｜—｜⚠日程不明 ⚠バリュートラップ疑い
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調 🟢値頃｜FAIL_UWAHIGE｜終値2840.0｜💰28.4万円｜—｜⚠日程不明 📐進捗 上振れ 14.5% ⚡材料後出し
- 4206 アイカ工業｜granville_oshime/choruko_reversal｜⚡好調 🟢値頃｜FAIL_INSEN｜終値4079.0｜💰41.5万円｜—｜⚠日程不明
- 4633 Sakata Inx Corp.｜choruko_reversal｜⚡好調 🟢値頃｜FAIL_INSEN｜終値2469.0｜💰24.9万円｜—｜⚠日程不明
- 5463 丸一鋼管（丸一管）｜choruko_reversal｜⚡好調 🟢値頃｜FAIL_INSEN｜終値1632.0｜💰16.3万円｜—｜⚠日程不明
- 6473 ジェイテクト｜choruko_reversal｜⚠減速 🟢値頃｜FAIL_INSEN｜終値2003.0｜💰20.3万円｜—｜⚠日程不明 ⚠バリュートラップ疑い
- 9037 Hamakyorex Co., Ltd.｜choruko_reversal｜⚡好調 ⚪妥当｜PASS｜終値1634.0｜💰16.3万円｜reversal 指値1634 SL1562｜⚠日程不明 📆雇用統計明け
  > 【業態】3PL事業大手。物流業務の一括受託で急成長。通販拡大で個人向けも。
  > 【いま】終値1,634円・直近5日+3.09%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（4.0/7）— PER11.20倍・PEG1.608・52週17.9% ／ 💰単元16.3万円
  > 【戦略】当日終値1634円の指値で反転を取りにいく。SL1562円（直近5日安値）
- 1968 Taihei Dengyo Kaisha, Ltd.｜choruko_reversal｜⚡好調 🟢値頃｜FAIL_INSEN｜終値2315.0｜💰23.3万円｜—｜⚠日程不明
- 6432 Takeuchi Mfg.Co., Ltd.｜choruko_reversal｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値7090.0｜💰73.4万円｜—｜
- 1721 コムシスホールディングス｜choruko_reversal｜⚡好調 ⚪妥当｜FAIL_UWAHIGE｜終値5749.0｜💰55.5万円｜—｜⚠日程不明 📐進捗 上振れ 14.9%
- 1926 ライト工業（ライト）｜choruko_reversal/granville_tenkan｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値1042.0｜💰10.3万円｜—｜⚠日程不明 📐進捗 上振れ 26.9%
- 6454 マックス｜choruko_reversal｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値1860.0｜💰18.3万円｜—｜⚠日程不明
- 9302 三井倉庫ホールディングス｜choruko_reversal｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値3327.0｜💰33.0万円｜—｜⚠日程不明 ⚡材料後出し
- 9960 トーテック｜choruko_reversal/ai_momentum/ai_reversal/granville_oshime｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値4755.0｜💰46.5万円｜—｜⚠日程不明 📐進捗 上振れ 11.8%
- 6845 アズビル｜choruko_reversal｜⚡好調 🔴過熱｜FAIL_INSEN｜終値1596.5｜💰16.1万円｜—｜⚠日程不明
- 8923 Tosei Corporation｜granville_oshime/choruko_reversal｜✅順調 🟢値頃｜FAIL_UWAHIGE｜終値1791.0｜💰18.4万円｜—｜
- 9627 Ain Holdings Inc.｜choruko_reversal｜✅順調 ⚪妥当｜PASS｜終値5190.0｜💰51.9万円｜reversal 指値5190 SL4915｜⏰決算 12/10(残4営業日) 📐進捗 遅れ -16.6% 📆雇用統計明け
  > 【業態】調剤薬局首位。大型店を全国展開。女性向けドラッグストアも。雑貨フランフラン買収。
  > 【いま】終値5,190円・直近5日+1.57%・📌その他重要開示アイングループ省エネ・節電の取り組みについて
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】⚪妥当（4.2/7）— PER12.17倍・PEG2.181・52週11.6% ／ 💰単元51.9万円
  > 【戦略】当日終値5190円の指値で反転を取りにいく。SL4915円（直近5日安値）
- 1663 K&O Energy Group, Inc.｜choruko_reversal｜✅順調 ⚪妥当｜FAIL_INSEN｜終値1903.0｜💰19.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 11.0%
- 4272 Nippon Kayaku Co., Ltd.｜choruko_reversal｜✅順調 ⚪妥当｜FAIL_INSEN｜終値1862.5｜💰18.6万円｜—｜⚠日程不明 📐進捗 上振れ 13.1%
- 6080 M&A Capital Partners Co. Ltd.｜granville_oshime/choruko_reversal｜✅順調 ⚪妥当｜FAIL_INSEN｜終値4060.0｜💰40.6万円｜—｜⚠日程不明
- 1911 Sumitomo Forestry Co., Ltd.｜granville_tenkan/choruko_reversal｜🔻悪化 ⚪妥当｜FAIL_INSEN｜終値1095.5｜💰11.4万円｜—｜⚠日程不明
- 4042 東ソー｜choruko_reversal｜✅順調 ⚪妥当｜FAIL_INSEN｜終値2483.0｜💰25.2万円｜—｜⚠日程不明
- 4975 JCU Corporation｜choruko_reversal｜✅順調 ⚪妥当｜FAIL_INSEN｜終値5330.0｜💰52.7万円｜—｜⚠日程不明
- 5021 コスモＨＤ｜choruko_reversal｜🔻悪化 ⚪妥当｜FAIL_INSEN｜終値3400.0｜💰34.4万円｜—｜⚠日程不明 📐進捗 上振れ 12.4%
- 9301 三菱倉｜choruko_reversal｜✅順調 🟡やや割高｜FAIL_INSEN｜終値1312.0｜💰13.2万円｜—｜⚠日程不明
- 3097 The Monogatari Corporation｜granville_oshime/choruko_reversal｜✅順調 🟡やや割高｜PASS｜終値5730.0｜💰57.3万円｜reversal 指値5730 SL5580｜⚠日程不明 📆雇用統計明け
  > 【業態】中部地盤の外食中堅。食べ放題「焼肉きんぐ」が主力。ラーメンやお好み焼きも。
  > 【いま】終値5,730円・直近5日-1.21%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🟡やや割高（2.0/7）— PER25.13倍・PEG2.035・52週70.0% ／ 💰単元57.3万円
  > 【戦略】当日終値5730円の指値で反転を取りにいく。SL5580円（直近5日安値）
- 6750 エレコム｜choruko_reversal｜✅順調 🟡やや割高｜FAIL_UWAHIGE｜終値1920.0｜💰18.6万円｜—｜⚠日程不明 📐進捗 上振れ 25.2%
- 4768 OTSUKA CORPORATION｜granville_rebound/choruko_reversal｜✅順調 🔴過熱｜PASS｜終値4258.0｜💰42.6万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 【業態】独立系SI大手。開発から保守まで一貫。中小に強み。事務用品の販売も。
  > 【いま】終値4,258円・直近5日+5.63%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（0.0/7）— PER24.87倍・PEG4.976・52週85.7% ／ 💰単元42.6万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 6277 Hosokawa Micron Corporation｜choruko_reversal｜✅順調 🔴過熱｜FAIL_INSEN｜終値6130.0｜💰65.0万円｜—｜⚠日程不明
- 9065 Sankyu Inc.｜granville_tenkan/choruko_reversal｜✅順調 ⚪妥当｜PASS｜終値1574.5｜💰15.7万円｜reversal 指値1574.5 SL1530.5｜⚠日程不明 📆雇用統計明け
  > 【業態】日本製鉄系。物流とプラント事業が柱。高炉改修に強み。中東、アジアで物流。
  > 【いま】終値1,574.5円・直近5日-1.38%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（4.2/7）— PER11.96倍・PEG2.454・52週9.1% ／ 💰単元15.7万円
  > 【戦略】当日終値1574.5円の指値で反転を取りにいく。SL1530.5円（直近5日安値）
- 1662 Japan Petroleum Exploration Co., Ltd.｜choruko_reversal｜⚠減速 ⚪妥当｜FAIL_INSEN｜終値1541.0｜💰15.7万円｜—｜⚠日程不明 📐進捗 上振れ 38.3%
- 6412 Heiwa Holdings Inc.｜granville_tenkan/choruko_reversal｜✅順調 ⚪妥当｜PASS｜終値1973.0｜💰19.7万円｜reversal 指値1973 SL1943｜⚠日程不明 📐進捗 遅れ -30.0% 📆雇用統計明け
  > 【業態】パチンコ、パチスロ機大手。開発力に定評。傘下にゴルフ場運営のアコーディア、PGM。
  > 【いま】終値1,973円・直近5日-3.47%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（4.0/7）— PER9.59倍・PEG0.778・52週44.0% ／ 💰単元19.7万円
  > 【戦略】当日終値1973円の指値で反転を取りにいく。SL1943円（直近5日安値）
- 1951 エクシオグループ（エクシオＧ）｜choruko_reversal｜⚠減速 ⚪妥当｜FAIL_UWAHIGE｜終値2609.0｜💰25.3万円｜—｜⚠日程不明 📐進捗 上振れ 57.9%
- 4028 石原産業｜choruko_reversal｜🔻悪化 ⚪妥当｜FAIL_INSEN｜終値2714.0｜💰27.0万円｜—｜⚠日程不明 📐進捗 遅れ -11.2%
- 5602 栗本鐵工所（栗本鉄）｜choruko_reversal｜✅順調 ⚪妥当｜FAIL_INSEN｜終値1438.0｜💰14.6万円｜—｜⚠日程不明
- 6804 ホシデン｜choruko_reversal｜🔻悪化 ⚪妥当｜FAIL_INSEN｜終値2169.0｜💰21.8万円｜—｜⚠日程不明 📐進捗 上振れ 31.8%
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調 🟡やや割高｜FAIL_UWAHIGE｜終値5915.0｜💰57.4万円｜—｜
- 9008 Keio Corporation｜choruko_reversal｜✅順調 🟡やや割高｜PASS｜終値729.2｜💰7.3万円｜⛔提案なし(材料後出し)｜📉決算反応日 12/07 ⚡材料後出し
  > 【業態】新宿以西が地盤。不動産、ホテルや百貨店など展開。沿線生活サービスを主眼に。
  > 【いま】終値729.2円・直近5日-0.65%・📊決算発表2027年３月期第２四半期（中間期）決算短信〔日本基準〕(連結)
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🟡やや割高（2.8/7）— PER9.81倍・PEG—・52週17.9% ／ 💰単元7.3万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 4095 Nihon Parkerizing Co., Ltd.｜choruko_reversal｜⚠減速 🟡やや割高｜FAIL_INSEN｜終値1711.0｜💰17.0万円｜—｜⚠日程不明 📐進捗 上振れ 18.1%
- 5201 AGC Inc.｜choruko_reversal｜🔻悪化 🟡やや割高｜FAIL_INSEN｜終値4862.0｜💰49.1万円｜—｜⚠日程不明 📐進捗 上振れ 46.2%
- 6741 日本信号｜choruko_reversal｜✅順調 🟡やや割高｜FAIL_INSEN｜終値1686.0｜💰16.1万円｜—｜⚠日程不明 📐進捗 上振れ 48.3%
- 9303 Sumitomo Warehouse Co., Ltd.｜choruko_reversal｜✅順調 🔴過熱｜PASS｜終値3805.0｜💰38.0万円｜reversal 指値3805 SL3730｜⚠日程不明 📐進捗 上振れ 17.0% 📆雇用統計明け
  > 【業態】倉庫大手で総合物流を志向。海運子会社売却で物流、不動産賃貸に集中。
  > 【いま】終値3,805円・直近5日+0.93%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🔴過熱（1.0/7）— PER16.64倍・PEG9.007・52週47.0% ／ 💰単元38.0万円
  > 【戦略】当日終値3805円の指値で反転を取りにいく。SL3730円（直近5日安値）
- 4043 Tokuyama Corporation｜choruko_reversal｜➖横ばい ⚪妥当｜FAIL_INSEN｜終値3615.0｜💰36.9万円｜—｜⚠日程不明 📐進捗 遅れ -16.5%
- 1979 大気社｜choruko_reversal｜➖横ばい ⚪妥当｜FAIL_INSEN｜終値3535.0｜💰35.1万円｜—｜⚠日程不明
- 4008 住友精化｜choruko_reversal｜🔻悪化 ⚪妥当｜FAIL_INSEN｜終値1361.0｜💰13.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4061 Denka Co., Ltd.｜choruko_reversal｜➖横ばい ⚪妥当｜FAIL_INSEN｜終値2819.5｜💰28.3万円｜—｜⚠日程不明
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい 🟡やや割高｜FAIL_INSEN｜終値114500.0｜💰11.5万円｜—｜
- 9468 カドカワ｜choruko_reversal｜➖横ばい 🔴過熱｜PASS｜終値3507.0｜💰35.1万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明 📐進捗 遅れ -27.0%
  > 【業態】出版・動画配信大手。カドカワとドワンゴが経営統合。アニメ・電子書籍に強み。
  > 【いま】終値3,507円・直近5日+1.68%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER515.74倍・PEG201.827・52週63.7% ／ 💰単元35.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜⚠減速 ⚪妥当｜PASS_DOJI｜終値2902.0｜💰29.0万円｜momentum 逆指値2924 SL2840 上限2953.2 乖離0.8%（⏳確認足待ち）｜📋カルテ窓 12/28(残16営業日) ⚠業績基調が下向き（⚠減速） ⚠市場に劣後 RS20 -8.8pt 📆雇用統計明け
  > 【業態】アパレル小売大手。coenやGLOBAL WORK等の衣料品ブランドを展開する持株会社。
  > 【いま】終値2,902円・直近5日-7.73%（材料未確認）
  > 【調子】⚠減速（1/13）
  > 【水準】⚪妥当（3.0/7）— PER12.80倍・PEG5.775・52週21.4% ／ 💰単元29.0万円
  > 【戦略】当日高値超えの逆指値2924円で順張り参戦を検討。上限2953.2円・SL2840円目安
- 4746 東計電算｜choruko_reversal｜⚠減速 ⚪妥当｜FAIL_UWAHIGE｜終値1941.0｜💰17.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8508 J Trust Co., Ltd.｜choruko_reversal｜⚠減速 ⚪妥当｜FAIL_INSEN｜終値634.0｜💰6.3万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 40.4%
- 9722 藤田観光｜choruko_reversal｜⚠減速 ⚪妥当｜FAIL_INSEN｜終値2752.0｜💰27.5万円｜—｜⚠日程不明
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜⚠減速 🟡やや割高｜PASS｜終値2769.5｜💰27.7万円｜reversal 指値2769.5 SL2644｜⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】業務用食品スーパーFC展開。個人客も多数。レストラン、総菜店運営も。輸入品多。
  > 【いま】終値2,769.5円・直近5日+0.13%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🟡やや割高（2.0/7）— PER20.19倍・PEG—・52週17.2% ／ 💰単元27.7万円
  > 【戦略】当日終値2769.5円の指値で反転を取りにいく。SL2644円（直近5日安値）
- 6436 アマノ｜choruko_reversal｜⚠減速 🟡やや割高｜FAIL_INSEN｜終値3579.0｜💰34.9万円｜—｜⚠日程不明
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal/granville_rebound｜🔻悪化 🔴過熱｜PASS｜終値6234.0｜💰62.3万円｜reversal 指値6234 SL6027｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📆雇用統計明け
  > 【業態】芳香剤最大手。家庭用品を製造販売。医薬品・医療機器や健康食品も展開。
  > 【いま】終値6,234円・直近5日-8.94%（材料未確認）
  > 【調子】🔻悪化（1/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER46.35倍・PEG—・52週47.2% ／ 💰単元62.3万円
  > 【戦略】当日終値6234円の指値で反転を取りにいく。SL6027円（直近5日安値）
- 6379 レイズネク｜choruko_reversal｜⚠減速 ⚪妥当｜FAIL_INSEN｜終値984.0｜💰9.8万円｜—｜⚠日程不明 📐進捗 上振れ 21.9%
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速 🟡やや割高｜FAIL_UWAHIGE｜終値1888.0｜💰18.4万円｜—｜⚠日程不明 📐進捗 遅れ -18.2%
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示) 💎割安｜FAIL_INSEN｜終値1259.0｜💰12.7万円｜—｜⚠日程不明 📐進捗 上振れ 25.2%
- 9166 GENDA Inc.｜choruko_reversal｜業績データ取得不可 🟢値頃｜FAIL_INSEN｜終値595.0｜💰6.8万円｜—｜
- 6141 DMG MORI CO., LTD.｜choruko_reversal｜取得不可 🟢値頃｜FAIL_INSEN｜終値2561.0｜💰26.1万円｜—｜⚠日程不明
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損) 🟢値頃｜FAIL_INSEN｜終値2173.5｜💰21.6万円｜—｜⚠日程不明 📐進捗 上振れ 10.1%
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可 🟢値頃｜FAIL_INSEN｜終値883.0｜💰8.8万円｜—｜⚠日程不明
- 4293 セプテーニ・ホールディングス（セプテニＨＤ）｜choruko_reversal｜取得不可 ⚪妥当｜FAIL_INSEN｜終値474.0｜💰4.7万円｜—｜⚠日程不明 ⚡材料後出し
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可 ⚪妥当｜FAIL_INSEN｜終値2355.0｜💰27.0万円｜—｜⚠日程不明
- 7157 Lifenet Insurance Company｜choruko_reversal｜取得不可 🟡やや割高｜PASS｜終値1179.0｜💰11.8万円｜reversal 指値1179 SL1126（⏸トラップ疑い・確認足待ち）｜⚠日程不明 📆雇用統計明け
  > 【業態】インターネット専業生保の草分け。簡素化、割安な保険料に特色。KDDIと提携。
  > 【いま】終値1,179円・直近5日-3.99%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】🟡やや割高（2.8/7）— PER11.56倍・PEG—・52週4.3% ／ 💰単元11.8万円
  > 【戦略】当日終値1179円の指値で反転を取りにいく。SL1126円（直近5日安値）
- 7184 富山第一銀行｜granville_rebound/choruko_reversal｜取得不可 🟡やや割高｜FAIL_UWAHIGE｜終値2693.0｜💰27.1万円｜—｜⚠日程不明
- 8032 紙パル商｜choruko_reversal｜取得不可 🟡やや割高｜FAIL_UWAHIGE｜終値1137.0｜💰11.4万円｜—｜⚠日程不明
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜－未評価 －未評価（次回①-9で算定）｜FAIL_UWAHIGE｜終値1401.0｜💰—｜—｜
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値7828.0｜💰—｜—｜⚠日程不明 ⚡材料後出し
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示) ⏸判定不能｜FAIL_INSEN｜終値520.0｜💰5.5万円｜—｜⚠日程不明
- 4776 Cybozu, Inc.｜choruko_reversal｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値2595.0｜💰—｜—｜⚠日程不明
- 5019 出光興産｜choruko_reversal｜取得不可 ⏸判定不能｜FAIL_INSEN｜終値1220.0｜💰12.5万円｜—｜⚠日程不明
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値1254.0｜💰—｜—｜⚠日程不明
- 7261 Mazda Motor Corporation｜choruko_reversal｜－未評価 －未評価（次回①-9で算定）｜FAIL_UWAHIGE｜終値1034.5｜💰—｜—｜⚠日程不明
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値1483.0｜💰—｜—｜⚠日程不明
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可 ⏸判定不能｜FAIL_INSEN｜終値702.0｜💰7.1万円｜—｜⚠日程不明
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値3635.0｜💰—｜—｜⚠日程不明
- 3131 Shinden Hightex Corp.｜granville_rebound/ai_reversal/stf_kakuhen/granville_oshime｜🚀確変 💎割安｜FAIL_INSEN｜終値6990.0｜💰70.1万円｜—｜⚠日程不明 📐進捗 上振れ 32.9%
- 9308 乾汽船｜stf_kakuhen/granville_oshime/changepoint🔔｜🚀確変 🟢値頃｜FAIL_INSEN｜終値2150.0｜💰21.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6969 松尾電機｜stf_kakuhen｜🔥絶好調 💎割安｜FAIL_INSEN｜終値1041.0｜💰10.4万円｜—｜⚠日程不明 📐進捗 上振れ 21.9%
- 3205 ダイドー｜stf_kakuhen｜🔥絶好調 🟢値頃｜FAIL_UWAHIGE｜終値735.0｜💰7.3万円｜—｜⚠日程不明
- 5246 ＥＬＥＭＥＮＴＳ｜stf_kakuhen/granville_oshime/granville_rebound｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値895.0｜💰8.2万円｜—｜
- 4180 Appier Group, Inc.｜granville_oshime/stf_kakuhen｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値1314.0｜💰13.5万円｜—｜⚠日程不明
- 9962 ミスミグループ本社（ミスミＧ）｜stf_kakuhen/changepoint🔔🔔｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値3746.0｜💰37.4万円｜—｜⚠日程不明
- 3994 マネーフォワード｜stf_kakuhen/changepoint🔔🔔/changepoint🔔/changepoint/sr_reversal/sr_universe/granville_rebound｜🔥絶好調 🟡やや割高｜FAIL_INSEN｜終値6367.0｜💰63.9万円｜—｜⚡材料後出し
- 2331 ＡＬＳＯＫ｜stf_kakuhen｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値1471.5｜💰14.3万円｜—｜⚠日程不明 📐進捗 上振れ 15.6%
- 4503 アステラス製薬（アステラス）｜stf_kakuhen｜⚡好調 ⚪妥当｜FAIL_UWAHIGE｜終値2977.0｜💰29.1万円｜—｜⚠日程不明 📐進捗 遅れ -19.4%
- 6758 ソニーグループ｜ai_momentum/stf_kakuhen｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値4247.0｜💰43.3万円｜—｜⚠日程不明
- 6850 チノー｜stf_kakuhen｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値2003.0｜💰19.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 30.4%
- 3091 ブロンコビリー｜stf_kakuhen/dm_reversal/changepoint🔔｜⚡好調 🟡やや割高｜PASS｜終値2987.0｜💰29.9万円｜momentum 逆指値3001 SL2820 上限3031 乖離0.5%（⏸位置不適(25MA下 -0.87%)）｜⚠日程不明 📆雇用統計明け
  > 【業態】名古屋地盤に高級ステーキ店チェーン展開。炭焼き等、高付加価値提供。関東進出。
  > 【いま】終値2,987円・直近5日+1.77%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟡やや割高（2.0/7）— PER34.22倍・PEG1.040・52週75.6% ／ 💰単元29.9万円
  > 【戦略】当日高値超えの逆指値3001円で順張り参戦を検討。上限3031円・SL2820円目安
- 1980 ダイダン｜stf_kakuhen/ai_momentum｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値3600.0｜💰35.0万円｜—｜⚠日程不明 📐進捗 上振れ 52.8%
- 6016 ジャパンエンジン｜stf_kakuhen｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値10040.0｜💰100.3万円｜—｜⚠日程不明
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調 🔴過熱｜FAIL_UWAHIGE｜終値4302.0｜💰41.7万円｜—｜⚠日程不明 📐進捗 遅れ -35.4%
- 3932 アカツキ｜stf_kakuhen｜業績データ取得不可(経常益予想非開示) ⚪妥当｜FAIL_INSEN｜終値1457.0｜💰15.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7366 ＬＩＴＡＬＩＣＯ（りたりこ）｜stf_kakuhen｜業績データ取得不可(経常益予想非開示) ⚪妥当｜FAIL_INSEN｜終値1970.0｜💰19.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9434 ソフトバンク｜ai_reversal/stf_kakuhen/sr_universe｜取得不可 🔴過熱｜PASS｜終値240.8｜💰2.4万円｜momentum 逆指値241.4 SL226.8 上限243.8 乖離0.2%｜⚠日程不明 📆雇用統計明け
  > 【業態】ソフトバンクグループの中核。携帯・固定通信ネットワーク基盤にICTソリューションを提供。
  > 【いま】終値240.8円・直近5日+2.77%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】🔴過熱（0.0/7）— PER19.26倍・PEG—・52週75.9% ／ 💰単元2.4万円
  > 【戦略】当日高値超えの逆指値241.4円で順張り参戦を検討。上限243.8円・SL226.8円目安
- 9048 名古屋鉄道｜value_gap｜⚡好調 ⚪妥当｜PASS｜終値1997.5｜💰20.0万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 【業態】中部最大の私鉄でグループの中核。不動産やホテル、レジャー施設など多角展開。
  > 【いま】終値1,997.5円・直近5日+3.39%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（4.0/7）— PER10.05倍・PEG0.446・52週88.8% ／ 💰単元20.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）

## グランビル銘柄
- 3391 Tsuruha Holdings Inc.｜granville_tenkan｜🔥絶好調 ⚪妥当｜PASS｜終値2496.0｜💰25.0万円｜momentum 逆指値2515 SL2363.6 上限2540.2 乖離0.8%｜📆雇用統計明け
  > 【業態】ドラッグストア大手。25年12月ウエルシアHDと経営統合。イオンが子会社化へ。
  > 【いま】終値2,496円・直近5日+2.51%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】⚪妥当（4.0/7）— PER27.28倍・PEG0.491・52週55.0% ／ 💰単元25.0万円
  > 【戦略】当日高値超えの逆指値2515円で順張り参戦を検討。上限2540.2円・SL2363.6円目安
- 5411 JFEホールディングス｜sr_universe/granville_tenkan｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値1843.0｜💰18.7万円｜—｜⚠日程不明
- 9279 GIFT HOLDINGS INC.｜granville_tenkan/granville_oshime｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値2381.0｜💰24.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 3252 JINUSHI Co.,Ltd.｜granville_tenkan｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2851.0｜💰28.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7419 Nojima Co.,Ltd.｜granville_tenkan｜🔥絶好調 💎割安｜FAIL_UWAHIGE｜終値1364.0｜💰13.0万円｜—｜⚠日程不明 📐進捗 上振れ 31.8%
- 3002 None｜granville_tenkan｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値4375.0｜💰43.5万円｜—｜⚠日程不明 📐進捗 上振れ 31.1%
- 141A TRIAL Holdings.Inc.｜granville_tenkan｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値4210.0｜💰36.3万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 3402 Toray Industries, Inc.｜granville_tenkan｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値1477.0｜💰14.8万円｜—｜⚠日程不明
- 4523 エーザイ｜granville_tenkan｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値5599.0｜💰55.0万円｜—｜⚠日程不明
- 6744 能美防災｜granville_tenkan｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値4890.0｜💰47.6万円｜—｜⚠日程不明 📐進捗 上振れ 62.2%
- 9006 Keikyu Corporation｜granville_tenkan｜⚡好調 🟢値頃｜PASS｜終値1556.5｜💰15.6万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 遅れ -20.6% ⚡材料後出し
  > 【業態】京浜・三浦半島が地盤。品川・羽田・横浜を核に沿線再開発を推進。
  > 【いま】終値1,556.5円・直近5日+0.81%・🔁自己株式取得自己株式の取得状況に関するお知らせ
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.0/7）— PER13.42倍・PEG0.256・52週54.7% ／ 💰単元15.6万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 2730 Edion Corporation｜granville_tenkan/granville_oshime｜⚡好調 ⚪妥当｜PASS｜終値2612.0｜💰26.1万円｜momentum 逆指値2621 SL2462.8 上限2647.2 乖離0.3%｜⚠日程不明 📐進捗 上振れ 15.4% 📆雇用統計明け
  > 【業態】西日本地盤の家電量販大手。リフォーム事業にも注力。ニトリHDと資本業務提携。
  > 【いま】終値2,612円・直近5日+1.32%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（4.0/7）— PER12.05倍・PEG0.321・52週87.6% ／ 💰単元26.1万円
  > 【戦略】当日高値超えの逆指値2621円で順張り参戦を検討。上限2647.2円・SL2462.8円目安
- 9075 福山通運｜granville_oshime/granville_tenkan｜⚡好調 ⚪妥当｜PASS｜終値6480.0｜💰64.8万円｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明 📐進捗 上振れ 10.4%
  > 【業態】西日本地盤の路線トラック大手。小口雑貨に強み。セイノーHDと共同運送を推進。
  > 【いま】終値6,480円・直近5日+4.01%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（4.0/7）— PER12.90倍・PEG0.397・52週79.9% ／ 💰単元64.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 4507 塩野義製薬｜granville_tenkan｜⚡好調 🟡やや割高｜PASS｜終値3441.0｜💰34.4万円｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 📐進捗 上振れ 12.5%
  > 【業態】抗HIV薬が大型化。高脂血症薬、鎮痛、感染分野に強み。海外進出本格化。
  > 【いま】終値3,441円・直近5日+4.43%（材料未確認）
  > 【調子】⚡好調（7/13） — 税引前代替
  > 【水準】🟡やや割高（2.0/7）— PER13.78倍・PEG—・52週72.7% ／ 💰単元34.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 3491 ＧＡ　ｔｅｃｈｎｏｌｏｇｉｅｓ（ＧＡテクノ）｜granville_tenkan｜⚡好調 💎割安｜FAIL_INSEN｜終値1313.0｜💰13.5万円｜—｜⏰決算 12/10(残4営業日) 📐進捗 遅れ -31.4%
- 3496 アズーム｜granville_tenkan｜⚡好調 💎割安｜FAIL_INSEN｜終値3440.0｜💰36.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 1938 NIPPON RIETEC CO., LTD.｜granville_tenkan｜⚡好調 🟢値頃｜FAIL_INSEN｜終値2829.0｜💰28.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 70.9%
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値3020.0｜💰30.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 2502 Asahi Group Holdings, Ltd.｜granville_tenkan｜⚡好調 ⚪妥当｜PASS｜終値1827.5｜💰18.3万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明
  > 【業態】ビール事業大手。傘下にアサヒ飲料、カルピス、ニッカなど。欧州ビール事業は再編。
  > 【いま】終値1,827.5円・直近5日+3.04%（材料未確認）
  > 【調子】⚡好調（6/13） — 税引前代替
  > 【水準】⚪妥当（4.0/7）— PER13.78倍・PEG0.261・52週92.8% ／ 💰単元18.3万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 3569 Seiren Co.,Ltd.｜granville_tenkan/granville_oshime｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値3490.0｜💰35.1万円｜—｜⚠日程不明
- 6099 エラン｜granville_tenkan｜⚡好調 🟡やや割高｜PASS｜終値800.0｜💰8.0万円｜momentum 逆指値801 SL752 上限809 乖離0.1%｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 13.5% 📆雇用統計明け
  > 【業態】病院の入所者に衣料等のレンタル。日用品・入院セットを提供。エムスリー子会社。
  > 【いま】終値800円・直近5日+1.78%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟡やや割高（2.0/7）— PER15.12倍・PEG0.775・52週95.4% ／ 💰単元8.0万円
  > 【戦略】当日高値超えの逆指値801円で順張り参戦を検討。上限809円・SL752円目安
- 8934 Sun Frontier Fudousan Co., Ltd.｜granville_tenkan｜⚡好調 💎割安｜FAIL_UWAHIGE｜終値2302.0｜💰23.1万円｜—｜⚠日程不明 📐進捗 上振れ 46.5%
- 4554 Fuji Pharma Co., Ltd.｜granville_tenkan｜⚡好調 🟢値頃｜FAIL_INSEN｜終値1740.0｜💰17.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5930 Bunka Shutter Co., Ltd.｜granville_tenkan｜⚡好調 🟢値頃｜FAIL_UWAHIGE｜終値1895.0｜💰19.0万円｜—｜⚠日程不明 📐進捗 遅れ -19.0%
- 6013 Takuma Co., Ltd.｜granville_tenkan｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値3100.0｜💰30.3万円｜—｜⚠日程不明
- 8016 オンワード HD｜granville_tenkan｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値760.0｜💰7.8万円｜—｜
- 8804 東京建物｜granville_tenkan｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値3292.0｜💰33.4万円｜—｜⚠日程不明
- 2206 江崎グリコ｜granville_tenkan｜⚡好調 ⚪妥当｜PASS｜終値5202.0｜💰52.0万円｜⛔提案なし(指名鮮度切れ 18営業日)｜⚠日程不明 📐進捗 遅れ -23.3%
  > 【業態】菓子大手。冷菓やチョコレート、スナックが主体。乳製品、カレーなども。栄養食品が拡大。
  > 【いま】終値5,202円・直近5日+3.01%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（3.0/7）— PER34.13倍・PEG1.688・52週32.2% ／ 💰単元52.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 18営業日)）
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調 ⚪妥当｜FAIL_UWAHIGE｜終値1744.0｜💰17.0万円｜—｜⚠日程不明 📐進捗 上振れ 14.7%
- 9513 Electric Power Development Co., Ltd.｜granville_tenkan｜🔻悪化 🟡やや割高｜FAIL_UWAHIGE｜終値4150.0｜💰41.0万円｜—｜⚠日程不明 📐進捗 上振れ 18.7%
- 4091 Nippon Sanso Holdings Corporation｜granville_tenkan｜⚡好調 🔴過熱｜FAIL_INSEN｜終値6441.0｜💰63.6万円｜—｜⚠日程不明
- 2488 ＪＴＰ｜granville_tenkan｜✅順調 🟡やや割高｜FAIL_UWAHIGE｜終値1408.0｜💰13.7万円｜—｜⚠日程不明 📐進捗 上振れ 19.5%
- 417A ブルーゾーンホールディングス｜granville_tenkan｜✅順調 🟡やや割高｜PASS｜終値1993.0｜💰19.9万円｜⛔提案なし(指名鮮度切れ 18営業日)｜⚠日程不明
  > 【業態】埼玉地盤の食品スーパー中堅。提案型売り場作りに定評。持株会社に移行。
  > 【いま】終値1,993円・直近5日+0.66%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】🟡やや割高（2.0/7）— PER16.85倍・PEG9.661・52週85.9% ／ 💰単元19.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 18営業日)）
- 9418 Ｕ－ＮＥＸＴ　ＨＯＬＤＩＮＧＳ｜granville_tenkan｜✅順調 🟡やや割高｜FAIL_UWAHIGE｜終値1881.0｜💰18.4万円｜—｜⚠日程不明
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan/sr_universe｜🔻悪化 ⚪妥当｜FAIL_UWAHIGE｜終値2304.5｜💰23.4万円｜—｜⚠日程不明 📐進捗 上振れ 33.0%
- 9956 Valor Holdings Co., Ltd.｜granville_tenkan｜✅順調 ⚪妥当｜PASS｜終値1527.0｜💰15.3万円｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 【業態】中部地盤の食品スーパー中堅。ドラッグストアやホームセンター、スポーツクラブも展開。
  > 【いま】終値1,527円・直近5日-0.65%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】⚪妥当（4.0/7）— PER10.75倍・PEG6.707・52週9.4% ／ 💰単元15.3万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 8056 ＢＩＰＲＯＧＹ｜granville_tenkan｜✅順調 ⚪妥当｜PASS｜終値5154.0｜💰51.5万円｜⛔提案なし(指名鮮度切れ 20営業日)｜⚠日程不明 📐進捗 遅れ -25.7%
  > 【業態】大日本印刷系の情報システム大手。クラウド事業に注力。金融、流通、空運に強み。
  > 【いま】終値5,154円・直近5日+4.25%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（3.0/7）— PER15.47倍・PEG1.632・52週67.7% ／ 💰単元51.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 9045 Keihan Holdings Co., Ltd.｜granville_tenkan｜⚠減速 ⚪妥当｜PASS｜終値3214.0｜💰32.1万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 上振れ 18.8% ⚡材料後出し ⚠業績基調が下向き（⚠減速）
  > 【業態】大阪京都間が主力の私鉄。京都観光に強み。中之島線沿線の開発に力。
  > 【いま】終値3,214円・直近5日-0.71%・📌その他重要開示コーポレート・ガバナンスに関する報告書 2026/12/04
  > 【調子】⚠減速（3/13） — 質注意
  > 【水準】⚪妥当（3.0/7）— PER10.81倍・PEG—・52週32.6% ／ 💰単元32.1万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調 🟡やや割高｜FAIL_INSEN｜終値878.2｜💰9.0万円｜—｜⚠日程不明 📐進捗 遅れ -34.8%
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化 🟡やや割高｜PASS｜終値2122.0｜💰21.2万円｜momentum 逆指値2129 SL2000.3 上限2150.3 乖離0.3%（⏸位置不適(25MA下 -3.45%)）｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -18.7% ⚠業績基調が下向き（🔻悪化） 📆雇用統計明け
  > 【業態】電炉中堅、厚中板専業。産業・工作機械向け。エンジニアリング、物流、レンタルも。
  > 【いま】終値2,122円・直近5日-3.50%（材料未確認）
  > 【調子】🔻悪化（3/13） — 質注意
  > 【水準】🟡やや割高（2.8/7）— PER186.14倍・PEG—・52週30.3% ／ 💰単元21.2万円
  > 【戦略】当日高値超えの逆指値2129円で順張り参戦を検討。上限2150.3円・SL2000.3円目安
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調 🟡やや割高｜PASS｜終値2537.0｜💰25.4万円｜momentum 逆指値2548.5 SL2395.1 上限2574 乖離0.5%（⏸位置不適(25MA下 -2.55%／52週 25.4%)）｜⚠日程不明 📐進捗 上振れ 18.6% 📆雇用統計明け
  > 【業態】神奈川、私鉄大手。横浜駅前を再開発。都心へ直通乗入で沿線価値が向上。
  > 【いま】終値2,537円・直近5日-1.28%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🟡やや割高（2.8/7）— PER11.38倍・PEG—・52週25.4% ／ 💰単元25.4万円
  > 【戦略】当日高値超えの逆指値2548.5円で順張り参戦を検討。上限2574円・SL2395.1円目安
- 4204 Sekisui Chemical Co., Ltd.｜granville_tenkan｜✅順調 🟡やや割高｜FAIL_INSEN｜終値2689.0｜💰26.9万円｜—｜⚠日程不明 📐進捗 上振れ 18.3%
- 4540 Tsumura & Co.｜granville_tenkan｜✅順調 🟡やや割高｜PASS｜終値3927.0｜💰39.3万円｜momentum 逆指値3945 SL3707.4 上限3984.4 乖離0.5%｜⚠日程不明 📐進捗 上振れ 18.7% 📆雇用統計明け
  > 【業態】漢方薬特化で最大手。高齢者、がん患者、婦人処方薬を拡大。中国事業も。
  > 【いま】終値3,927円・直近5日-0.93%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🟡やや割高（2.0/7）— PER9.99倍・PEG—・52週46.5% ／ 💰単元39.3万円
  > 【戦略】当日高値超えの逆指値3945円で順張り参戦を検討。上限3984.4円・SL3707.4円目安
- 5423 Tokyo Steel Manufacturing Co., Ltd.｜granville_tenkan｜🔻悪化 🔴過熱｜FAIL_INSEN｜終値1654.0｜💰16.9万円｜—｜⚠日程不明
- 6745 ホーチキ｜granville_tenkan｜✅順調 🔴過熱｜FAIL_INSEN｜終値2249.0｜💰22.1万円｜—｜⚠日程不明 📐進捗 上振れ 23.9%
- 8795 T&Dホールディングス｜sr_universe/granville_tenkan｜⚠減速 🔴過熱｜FAIL_INSEN｜終値4901.0｜💰51.2万円｜—｜⚠日程不明 📐進捗 上振れ 23.8%
- 2264 Morinaga Milk Industry Co., Ltd.｜granville_tenkan｜➖横ばい ⚪妥当｜PASS｜終値1243.5｜💰12.4万円｜momentum 逆指値1244 SL1168.9 上限1256.4 乖離0.0%｜⚠日程不明 📆雇用統計明け
  > 【業態】乳業大手。乳飲料、アイス、チーズなど好採算、高シェア製品強み。乳酸菌の販売も。
  > 【いま】終値1,243.5円・直近5日+1.10%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】⚪妥当（3.0/7）— PER19.10倍・PEG—・52週73.0% ／ 💰単元12.4万円
  > 【戦略】当日高値超えの逆指値1244円で順張り参戦を検討。上限1256.4円・SL1168.9円目安
- 8801 三井不動産｜granville_tenkan/sr_universe｜➖横ばい ⚪妥当｜FAIL_INSEN｜終値1503.5｜💰15.2万円｜—｜⚠日程不明 📐進捗 遅れ -16.9%
- 8803 Heiwa Real Estate Co., Ltd.｜granville_tenkan｜➖横ばい 🟡やや割高｜PASS｜終値2319.0｜💰23.2万円｜momentum 逆指値2322 SL2181.7 上限2345.2 乖離0.1%（⏸位置不適(25MA下 -0.42%)）｜⚠日程不明 📆雇用統計明け
  > 【業態】各地の証券取引所賃貸が収益源。一般賃貸、マンション分譲なども。REIT強化。
  > 【いま】終値2,319円・直近5日-0.77%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🟡やや割高（2.0/7）— PER13.32倍・PEG86.446・52週40.8% ／ 💰単元23.2万円
  > 【戦略】当日高値超えの逆指値2322円で順張り参戦を検討。上限2345.2円・SL2181.7円目安
- 9007 Odakyu Electric Railway Co., Ltd.｜granville_tenkan｜➖横ばい 🟡やや割高｜PASS｜終値1772.0｜💰17.7万円｜momentum 逆指値1774.5 SL1667.6 上限1792.2 乖離0.1%（⏸位置不適(25MA下 -1.03%)）｜⚠日程不明 📆雇用統計明け
  > 【業態】新宿拠点で箱根、江ノ島など観光も強み。複々線で沿線強化。新宿再開発。
  > 【いま】終値1,772円・直近5日-1.42%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🟡やや割高（2.0/7）— PER15.67倍・PEG—・52週70.1% ／ 💰単元17.7万円
  > 【戦略】当日高値超えの逆指値1774.5円で順張り参戦を検討。上限1792.2円・SL1667.6円目安
- 4528 ONO Pharmaceutical Co., Ltd.｜granville_tenkan｜⚠減速 🔴過熱｜FAIL_INSEN｜終値2523.0｜💰26.7万円｜—｜⚠日程不明
- 9735 セコム｜granville_tenkan｜➖横ばい 🔴過熱｜PASS｜終値7787.0｜💰77.9万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 📐進捗 上振れ 16.0%
  > 【業態】警備最大手。賃貸センサー付システム警備が主力。防災、在宅医療など。海外強化。
  > 【いま】終値7,787円・直近5日+4.36%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER28.88倍・PEG—・52週98.2% ／ 💰単元77.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 6072 ERTH Group Co.,Ltd.｜granville_tenkan｜🔻悪化 🟢値頃｜FAIL_UWAHIGE｜終値743.0｜💰7.6万円｜—｜⚠日程不明 ⚠バリュートラップ疑い
- 1928 積水ハウス｜granville_tenkan/sr_universe｜⚠減速 ⚪妥当｜PASS｜終値3376.0｜💰33.8万円｜momentum 逆指値3389 SL3184.7 上限3422.9 乖離0.4%（⏸位置不適(25MA下 -3.52%／52週 30.0%)）｜⏰決算 12/10(残4営業日) 📐進捗 上振れ 19.0% ⚠業績基調が下向き（⚠減速） ⚠市場に劣後 RS20 -7.5pt 📆雇用統計明け
  > 【業態】プレハブ住宅大手。鉄骨主体、木造も注力。賃貸、マンションや都市開発に積極。
  > 【いま】終値3,376円・直近5日-2.51%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】⚪妥当（3.0/7）— PER9.77倍・PEG—・52週30.0% ／ 💰単元33.8万円
  > 【戦略】当日高値超えの逆指値3389円で順張り参戦を検討。上限3422.9円・SL3184.7円目安
- 7649 Sugi Holdings Co.,Ltd.｜granville_tenkan｜⚠減速 ⚪妥当｜PASS｜終値1357.0｜💰13.6万円｜momentum 逆指値1364 SL1281.7 上限1377.6 乖離0.5%（⏸位置不適(25MA下 -0.9%／52週 20.5%)）｜⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】中部地盤にドラッグストア「スギ薬局」をチェーン展開。調剤薬局併設店に強み。
  > 【いま】終値1,357円・直近5日-1.02%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】⚪妥当（3.0/7）— PER18.44倍・PEG6.898・52週20.5% ／ 💰単元13.6万円
  > 【戦略】当日高値超えの逆指値1364円で順張り参戦を検討。上限1377.6円・SL1281.7円目安
- 9025 Konoike Transport Co., Ltd.｜granville_tenkan｜⚠減速 ⚪妥当｜PASS｜終値2858.0｜💰28.6万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
  > 【業態】総合物流大手。鉄鋼や食品など構内物流に強み。冷凍・冷蔵倉庫を強化。
  > 【いま】終値2,858円・直近5日+1.46%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】⚪妥当（3.0/7）— PER10.85倍・PEG—・52週25.3% ／ 💰単元28.6万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 9404 Nippon Television Holdings, Inc.｜granville_tenkan｜🔻悪化 ⚪妥当｜PASS｜終値2878.0｜💰28.8万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
  > 【業態】読売グループの民放大手。視聴率でトップ争い。動画配信「Hulu」、フィットネスも。
  > 【いま】終値2,878円・直近5日+0.81%（材料未確認）
  > 【調子】🔻悪化（1/13） — 質注意
  > 【水準】⚪妥当（3.0/7）— PER13.61倍・PEG—・52週17.4% ／ 💰単元28.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 9869 Kato Sangyo Co., Ltd.｜granville_tenkan/granville_oshime｜⚠減速 🔴過熱｜PASS｜終値6790.0｜💰67.9万円｜momentum 逆指値6820 SL6401.4 上限6888.2 乖離0.4%｜⚠日程不明 ⚠業績基調が下向き（⚠減速） ⚠1単元でリスク枠超過（41,860円） 📆雇用統計明け
  > 【業態】加工食品卸の大手。自社ブランド持つ。常温流通品に強み。海外進出志向。
  > 【いま】終値6,790円・直近5日+1.80%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER15.29倍・PEG—・52週75.2% ／ 💰単元67.9万円
  > 【戦略】当日高値超えの逆指値6820円で順張り参戦を検討。上限6888.2円・SL6401.4円目安／⚠1単元リスク41,860円（枠超過）
- 9936 Ohsho Food Service Corp.｜granville_tenkan｜⚠減速 🔴過熱｜PASS｜終値2964.0｜💰29.6万円｜momentum 逆指値2972 SL2792.7 上限3001.7 乖離0.3%｜⚠日程不明 📐進捗 遅れ -29.0% ⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】関西地盤で中華店「餃子の王将」をチェーン展開。のれん分けでFC店も。
  > 【いま】終値2,964円・直近5日-1.00%・📌その他重要開示「創業祭」開催のお知らせ
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER26.58倍・PEG—・52週53.6% ／ 💰単元29.6万円
  > 【戦略】当日高値超えの逆指値2972円で順張り参戦を検討。上限3001.7円・SL2792.7円目安
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速 🔴過熱｜PASS｜終値3045.0｜💰30.4万円｜momentum 逆指値3060 SL2871.7 上限3090.6 乖離0.5%｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】製粉老舗で業界2位。加工食品、バイオ事業など多角化推進。アジアにも展開。
  > 【いま】終値3,045円・直近5日+1.16%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER11.88倍・PEG—・52週92.5% ／ 💰単元30.4万円
  > 【戦略】当日高値超えの逆指値3060円で順張り参戦を検討。上限3090.6円・SL2871.7円目安
- 9401 東京放送ホールディングス｜granville_tenkan｜⚠減速 🔴過熱｜FAIL_INSEN｜終値6512.0｜💰63.8万円｜—｜⚠日程不明 📐進捗 遅れ -18.1%
- 9605 Toei Company, Ltd.｜granville_tenkan｜🔻悪化 🔴過熱｜PASS｜終値6270.0｜💰62.7万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明 📐進捗 上振れ 17.2% ⚠業績基調が下向き（🔻悪化）
  > 【業態】映画中位。アニメ・戦隊物などテレビ映画で首位級。海外で拡大。テレ朝日系に。
  > 【いま】終値6,270円・直近5日+0.48%（材料未確認）
  > 【調子】🔻悪化（1/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER31.10倍・PEG—・52週80.8% ／ 💰単元62.7万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 7181 JAPAN POST INSURANCE Co., Ltd.｜granville_tenkan｜🔻悪化 🔴過熱｜FAIL_INSEN｜終値1833.5｜💰19.0万円｜—｜⚠日程不明 📐進捗 遅れ -29.9% ⚡材料後出し
- 2432 DeNA Co., Ltd.｜granville_tenkan｜業績データ取得不可 🟢値頃｜PASS｜終値2626.0｜💰26.3万円｜momentum 逆指値2642 SL2483 上限2668.4 乖離0.6%｜⚠日程不明 📆雇用統計明け
  > 【業態】交流サイト「モバゲー」運営。ゲーム課金が収益の柱。AI、医療関連など多角化展開。
  > 【いま】終値2,626円・直近5日+1.43%（材料未確認）
  > 【調子】業績データ取得不可（—/13）
  > 【水準】🟢値頃（5.6/7）— PER—倍・PEG—・52週59.0% ／ 💰単元26.3万円
  > 【戦略】当日高値超えの逆指値2642円で順張り参戦を検討。上限2668.4円・SL2483円目安
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示) 🟢値頃｜FAIL_UWAHIGE｜終値1373.0｜💰14.0万円｜—｜⚠日程不明 📐進捗 上振れ 38.6%
- 3401 Teijin Limited｜granville_tenkan｜業績データ取得不可(経常益予想非開示) 🟢値頃｜FAIL_INSEN｜終値1779.0｜💰17.9万円｜—｜⚠日程不明
- 3182 オイシックス｜granville_tenkan｜取得不可 🟡やや割高｜PASS｜終値1722.0｜💰17.2万円｜⛔提案なし(指名鮮度切れ 19営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 【業態】有機野菜・青果物、加工品をネット販売。移動店舗、直納強化。傘下にシダックス。
  > 【いま】終値1,722円・直近5日-0.81%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】🟡やや割高（2.0/7）— PER10.11倍・PEG—・52週65.1% ／ 💰単元17.2万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 19営業日)）
- 4543 Terumo Corporation｜granville_tenkan｜業績データ取得不可(経常益予想非開示) 🔴過熱｜PASS｜終値2529.0｜💰25.3万円｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明
  > 【業態】医療器具大手。心臓・血管分野に強み。カテーテルや人工心肺装置で世界高シェア。
  > 【いま】終値2,529円・直近5日-4.13%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】🔴過熱（0.0/7）— PER31.11倍・PEG—・52週75.1% ／ 💰単元25.3万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示) ⏸判定不能｜FAIL_UWAHIGE｜終値2604.0｜💰25.7万円｜—｜⚠日程不明
- 4765 ＳＢＩグローバルアセットマネジメント｜granville_tenkan/granville_oshime｜取得不可 ⏸判定不能｜FAIL_INSEN｜終値593.0｜💰6.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 6482 Yushin Company｜granville_tenkan｜－未評価 －未評価（次回①-9で算定）｜FAIL_UWAHIGE｜終値698.0｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値2345.0｜💰—｜—｜⚠日程不明
- 7988 Nifco Inc.｜granville_tenkan｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値2527.0｜💰—｜—｜⚠日程不明 ⚡材料後出し
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜－未評価 －未評価（次回①-9で算定）｜PASS｜終値1022.0｜💰10.2万円｜momentum 逆指値1023 SL960.7 上限1033.2 乖離0.1%（⏸位置不適(52週 13.5%)）｜⚠日程不明 📆雇用統計明け
  > 【業態】埼玉地盤の食品スーパー。「マミーマート」が主力。低価格業態や生鮮強化店も。
  > 【いま】終値1,022円・直近5日+1.89%（材料未確認）
  > 【調子】－未評価（—/13）
  > 【水準】－未評価（次回①-9で算定）（—/7）— PER—倍・PEG—・52週13.5% ／ 💰単元10.2万円
  > 【戦略】当日高値超えの逆指値1023円で順張り参戦を検討。上限1033.2円・SL960.7円目安
- 6574 コンヴァノ｜granville_oshime｜🚀確変 🟢値頃｜FAIL_INSEN｜終値820.0｜💰8.1万円｜—｜⚠日程不明 📐進捗 遅れ -65.4%
- 9824 Senshu Electric Co., Ltd.｜granville_oshime/granville_rebound｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値6930.0｜💰70.7万円｜—｜⏰決算 12/08(残2営業日)
- 4611 Dai Nippon Toryo Company, Limited｜granville_oshime｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値1919.0｜💰19.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 14.1%
- 446A Northsand, Inc.｜granville_oshime｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値3035.0｜💰23.7万円｜—｜⏰決算 12/11(残5営業日)
- 9551 METAWATER Co.Ltd.｜granville_oshime｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値3720.0｜💰37.1万円｜—｜⚠日程不明 📐進捗 遅れ -71.7%
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調 ⚪妥当｜PASS｜終値4515.0｜💰45.1万円｜oshime 指値4405 SL4381.4 乖離-2.4%｜⚠日程不明 📐進捗 上振れ 36.2% 📆雇用統計明け
  > 【業態】関西地盤の家電量販大手。地域密着型店を展開。PC、玩具、ソフト専門店も。
  > 【いま】終値4,515円・直近5日-2.17%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】⚪妥当（4.2/7）— PER23.45倍・PEG0.223・52週89.9% ／ 💰単元45.1万円
  > 【戦略】4405円までの押し目を指値で待つ。SL4381.4円（25日線基準）
- 3968 セグエグループ｜granville_oshime｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値876.0｜💰7.9万円｜—｜⚠日程不明 📐進捗 上振れ 13.4%
- 4443 Ｓａｎｓａｎ｜changepoint🔔/granville_oshime/granville_rebound｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値1852.0｜💰18.7万円｜—｜
- 7537 Marubun Corporation｜granville_oshime｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値2088.0｜💰20.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 26.0%
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値2337.0｜💰20.7万円｜—｜⚠日程不明
- 3673 ブロードリーフ｜granville_oshime｜⚡好調 💎割安｜PASS｜終値338.0｜💰3.4万円｜⛔提案なし(指名鮮度切れ 20営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 【業態】自動車整備向け部品取引のクラウドサービス提供。自動車部品データベースに強み。
  > 【いま】終値338円・直近5日+4.64%（材料未確認）
  > 【調子】⚡好調（7/13） — 税引前代替
  > 【水準】💎割安（6.0/7）— PER26.61倍・PEG0.319・52週20.5% ／ 💰単元3.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 7970 Shin-Etsu Polymer Co., Ltd.｜granville_oshime｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値2324.0｜💰23.5万円｜—｜⚠日程不明
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値344.2｜💰3.6万円｜—｜⚠日程不明
- 2492 インフォマート（インフォＭＴ）｜granville_oshime｜⚡好調 🟡やや割高｜FAIL_UWAHIGE｜終値756.0｜💰7.9万円｜—｜⚠日程不明
- 456A Human Made Inc.｜granville_oshime｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値1807.0｜💰18.7万円｜—｜⏰決算 12/11(残5営業日) 📐進捗 上振れ 14.7%
- 3547 UNISIA HOLDINGS CO.｜granville_oshime｜⚡好調 🔴過熱｜PASS｜終値1982.0｜💰19.8万円｜oshime 指値1931 SL1921.3 乖離-2.6%｜📑TOPIX低減対象（次 01/29 第2回/8） 📆雇用統計明け
  > 【業態】居酒屋「串カツ田中」の直営・FC。関東中心に展開。非アルコール店やテイクアウト進出。
  > 【いま】終値1,982円・直近5日+7.31%（材料未確認）
  > 【調子】⚡好調（7/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER42.99倍・PEG132.850・52週71.2% ／ 💰単元19.8万円
  > 【戦略】1931円までの押し目を指値で待つ。SL1921.3円（25日線基準）
- 9621 CTI Engineering Co., Ltd.｜granville_oshime｜⚡好調 ⚪妥当｜PASS｜終値3385.0｜💰33.9万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】総合建設コンサル大手。道路、河川に強み。資格保有者の比率大。海外に力。
  > 【いま】終値3,385円・直近5日+2.58%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（4.2/7）— PER12.99倍・PEG1.056・52週72.6% ／ 💰単元33.9万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4674 クレスコ｜granville_oshime｜⚡好調 ⚪妥当｜PASS｜終値1922.0｜💰19.2万円｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明 📐進捗 遅れ -12.4%
  > 【業態】情報・通信業（ソフト・システム開発・金融向けシステム・組み込みソフト関連）
  > 【いま】終値1,922円・直近5日+3.84%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（4.0/7）— PER13.70倍・PEG0.784・52週68.4% ／ 💰単元19.2万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 2384 ＳＢＳホールディングス｜granville_oshime｜⚡好調 ⚪妥当｜PASS｜終値5940.0｜💰59.4万円｜oshime 指値5680 SL5656 乖離-4.4%（⏸位置不適(25日線 下向き -0.23%)）｜⚠日程不明 📐進捗 上振れ 13.7% 📆雇用統計明け
  > 【業態】総合物流会社。物流一括受託が主力。食品輸送に力。物流施設の流動化も。
  > 【いま】終値5,940円・直近5日+7.22%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（3.0/7）— PER16.27倍・PEG0.708・52週96.3% ／ 💰単元59.4万円
  > 【戦略】5680円までの押し目を指値で待つ。SL5656円（25日線基準）
- 4498 Cybertrust Japan Co.Ltd.｜granville_oshime｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値2190.0｜💰15.7万円｜—｜⚠日程不明 📐進捗 上振れ 21.7%
- 2326 Digital Arts Inc.｜granville_oshime｜⚡好調 🟡やや割高｜FAIL_UWAHIGE｜終値6480.0｜💰58.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 18.4%
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調 🟡やや割高｜FAIL_UWAHIGE｜終値2184.0｜💰20.5万円｜—｜⚠日程不明
- 6947 図研｜granville_rebound/granville_oshime｜⚡好調 🟡やや割高｜PASS｜終値5900.0｜💰59.0万円｜oshime 指値5290 SL5261.2 乖離-10.3%（⏳待機: 到達まで乖離-10.3%）｜⚠日程不明 📐進捗 上振れ 23.2% 📆雇用統計明け
  > 【業態】プリント基板用CAD/CAMシステムで世界首位級。自動車関連や生産管理に注力。
  > 【いま】終値5,900円・直近5日+12.17%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟡やや割高（2.0/7）— PER20.39倍・PEG1.148・52週97.1% ／ 💰単元59.0万円
  > 【戦略】5290円までの押し目を指値で待つ。SL5261.2円（25日線基準）
- 4475 Hennge K.K.｜changepoint🔔🔔/granville_oshime/changepoint｜⚡好調 🔴過熱｜FAIL_INSEN｜終値3015.0｜💰26.5万円｜—｜⚠日程不明
- 4398 ブロードバンドセキュリティ｜granville_oshime/granville_rebound｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値2412.0｜💰22.4万円｜—｜⚠日程不明 📐進捗 遅れ -14.8%
- 3042 セキュアヴェイル（セキュアヴェ）｜granville_oshime/granville_rebound｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値716.0｜💰6.3万円｜—｜⚠日程不明
- 436A サイバーソリューションズ（サイバＳＯＬ）｜granville_oshime｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値1704.0｜💰15.6万円｜—｜📉決算反応日 12/07 ⚡材料後出し
- 7947 FP Corporation｜granville_oshime｜⚡好調 ⚪妥当｜FAIL_UWAHIGE｜終値3260.0｜💰31.6万円｜—｜⚠日程不明 📐進捗 上振れ 10.5%
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値2096.0｜💰20.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 4373 Simplex Holdings,Inc.｜granville_oshime｜⚡好調 🟡やや割高｜PASS｜終値1257.0｜💰12.6万円｜oshime 指値1177 SL1171.2 乖離-6.4%（⏸位置不適(25日線 下向き -0.81%)）｜⚠日程不明 📆雇用統計明け
  > 【業態】金融機関向けシステム構築が主軸。コンサル・運用・保守、DX化推進を展開。
  > 【いま】終値1,257円・直近5日+5.99%（材料未確認）
  > 【調子】⚡好調（5/13） — 税引前代替
  > 【水準】🟡やや割高（2.0/7）— PER22.73倍・PEG1.134・52週90.2% ／ 💰単元12.6万円
  > 【戦略】1177円までの押し目を指値で待つ。SL1171.2円（25日線基準）
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調 🔴過熱｜PASS｜終値913.0｜💰9.1万円｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 10.6%
  > 【業態】アーティストの有料ファンサイト運営と電子チケットが主力。関連EC事業・コンテンツ配信も。
  > 【いま】終値913円・直近5日-0.87%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🔴過熱（1.4/7）— PER18.22倍・PEG1.743・52週79.6% ／ 💰単元9.1万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime｜⚡好調 🔴過熱｜PASS｜終値5350.0｜💰53.5万円｜⛔型不一致(既に支持帯以下)｜⏰決算 12/11(残5営業日)
  > 【業態】未取得（次回以降に取得）
  > 【いま】終値5,350円・直近5日+0.56%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🔴過熱（0.0/7）— PER28.83倍・PEG3.067・52週75.3% ／ 💰単元53.5万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 6877 ＯＢＡＲＡ　ＧＲＯＵＰ（ＯＢＡＲＡＧ）｜granville_oshime｜⚡好調 ⏸判定不能（時価総額不整合）｜FAIL_INSEN｜終値6980.0｜💰69.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5036 日本ビジネスシステムズ｜granville_oshime｜✅順調 ⚪妥当｜PASS｜終値1457.0｜💰14.6万円｜⛔提案なし(指名鮮度切れ 20営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 【業態】マイクロソフト製品を中心としたITサービスの提供。クラウドサービスに強み。
  > 【いま】終値1,457円・直近5日+4.59%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】⚪妥当（4.0/7）— PER10.44倍・PEG1.933・52週19.8% ／ 💰単元14.6万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調 ⚪妥当｜FAIL_INSEN｜終値5520.0｜💰55.1万円｜—｜📉決算反応日 12/07 ⚡材料後出し
- 9889 JBCC Holdings Inc.｜granville_oshime｜✅順調 ⚪妥当｜FAIL_UWAHIGE｜終値2209.0｜💰20.7万円｜—｜⚠日程不明
- 3762 テクマトリックス（テクマト）｜granville_oshime｜✅順調 🔴過熱｜FAIL_UWAHIGE｜終値3435.0｜💰32.0万円｜—｜⚠日程不明
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調 🔴過熱｜PASS｜終値6040.0｜💰60.4万円｜oshime 指値5450 SL5425 乖離-9.8%（⏳待機: 到達まで乖離-9.8%）｜⚠日程不明 📐進捗 上振れ 24.4% 📆雇用統計明け
  > 【業態】食品軽包装資材商社。食品加工業向け中心。東北・北関東地盤。M&Aで拡大。
  > 【いま】終値6,040円・直近5日+3.42%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER29.19倍・PEG7.213・52週99.1% ／ 💰単元60.4万円
  > 【戦略】5450円までの押し目を指値で待つ。SL5425円（25日線基準）
- 5133 Terilogy Holdings Corporation｜granville_rebound/granville_oshime｜➖横ばい ⚪妥当｜FAIL_INSEN｜終値390.0｜💰3.5万円｜—｜⚠日程不明
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい ⚪妥当｜FAIL_INSEN｜終値1760.0｜💰17.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 2664 Cawachi Limited｜granville_oshime｜🔻悪化 🔴過熱｜PASS｜終値4240.0｜💰42.4万円｜oshime 指値4120 SL4101 乖離-2.8%｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 13.0% ⚠業績基調が下向き（🔻悪化） 📆雇用統計明け
  > 【業態】北関東・東北にドラッグチェーン展開。超大型店に注力。調剤、雑貨、食品販売大。
  > 【いま】終値4,240円・直近5日+4.31%（材料未確認）
  > 【調子】🔻悪化（2/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER30.81倍・PEG—・52週98.6% ／ 💰単元42.4万円
  > 【戦略】4120円までの押し目を指値で待つ。SL4101円（25日線基準）
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速 ⚪妥当｜FAIL_INSEN｜終値723.0｜💰7.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 336A ダイナミックマッププラットフォーム｜granville_oshime/granville_rebound｜取得不可 🟢値頃｜FAIL_INSEN｜終値1055.0｜💰10.6万円｜—｜⚠日程不明
- 3697 SHIFT, Inc.｜granville_oshime｜業績データ取得不可(経常益予想非開示) ⚪妥当｜FAIL_UWAHIGE｜終値1272.0｜💰11.3万円｜—｜
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可 ⚪妥当｜FAIL_INSEN｜終値2242.0｜💰22.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4432 ウイングアーク１ｓｔ｜granville_oshime｜業績データ取得不可(経常益予想非開示) 🔴過熱｜PASS｜終値3480.0｜💰34.8万円｜⛔型不一致(既に支持帯以下)｜
  > 【業態】企業の情報活用を促進するクラウドサービス提供。帳票・文書管理、データ分析等。
  > 【いま】終値3,480円・直近5日+0.43%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】🔴過熱（0.0/7）— PER16.19倍・PEG—・52週75.7% ／ 💰単元34.8万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値3030.0｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 4686 JUSTSYSTEMS CORPORATION｜granville_oshime｜取得不可 ⏸判定不能｜PASS｜終値4815.0｜💰48.1万円｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明
  > 【業態】日本語変換、法人向けソフト等を展開。通信教育が拡大。キーエンスの持分法適用。
  > 【いま】終値4,815円・直近5日+0.94%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週75.9% ／ 💰単元48.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値3165.0｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6570 Kyowa Corporation Co. Ltd.｜granville_rebound｜🚀確変 🟢値頃｜FAIL_INSEN｜終値2942.0｜💰29.1万円｜—｜⚠日程不明 📐進捗 上振れ 28.1%
- 5027 AnyMind Group Inc.｜granville_rebound｜🚀確変 ⚪妥当｜FAIL_INSEN｜終値590.0｜💰6.0万円｜—｜⚠日程不明 📐進捗 上振れ 11.2%
- 3851 日本一ソフトウェア｜granville_rebound｜🚀確変 💎割安｜FAIL_INSEN｜終値854.0｜💰8.7万円｜—｜⚠日程不明 📐進捗 上振れ 51.0%
- 6138 ダイジェット工業（ダイジェト）｜granville_rebound｜🚀確変 💎割安｜FAIL_INSEN｜終値1595.0｜💰16.2万円｜—｜⚠日程不明 📐進捗 上振れ 10.1%
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🚀確変 ⚪妥当｜FAIL_INSEN｜終値235.0｜💰2.2万円｜—｜⚠日程不明
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値996.0｜💰10.1万円｜—｜
- 6317 Kitagawa Corporation｜granville_rebound｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値2842.0｜💰28.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 78.2%
- 7713 Sigma Koki Co., Ltd.｜granville_rebound｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値2625.0｜💰26.7万円｜—｜
- 2489 アドウェイズ｜granville_rebound｜⚠減速 💎割安｜FAIL_INSEN｜終値321.0｜💰3.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 93.0% ⚠バリュートラップ疑い
- 3696 CERES INC.｜granville_rebound｜🔥絶好調 💎割安｜FAIL_INSEN｜終値1880.0｜💰19.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 22.2%
- 7609 Daitron Co., Ltd.｜granville_rebound｜🔥絶好調 💎割安｜FAIL_INSEN｜終値3785.0｜💰37.3万円｜—｜⚠日程不明 📐進捗 上振れ 26.2%
- 5256 Fusic Co.,Ltd.｜granville_rebound｜🔥絶好調 🟢値頃｜FAIL_UWAHIGE｜終値2850.0｜💰27.5万円｜—｜⚠日程不明 📐進捗 遅れ -66.0%
- 8050 SEIKO GROUP CORPORATION｜granville_rebound｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値8578.0｜💰88.8万円｜—｜⚠日程不明
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値3025.0｜💰29.3万円｜—｜
- 5033 Nulab Inc.｜granville_rebound｜🔥絶好調 ⚪妥当｜PASS｜終値1244.0｜💰12.4万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 遅れ -19.6% ⚡材料後出し
  > 【業態】クラウドサービス開発・提供。プロジェクト管理「Backlog」が柱。作図共有ツールも。
  > 【いま】終値1,244円・直近5日-0.48%・📌その他重要開示当社サービス「Cacoo」における不正アクセスに関する調査の結果について（第四報）
  > 【調子】🔥絶好調（8/13）
  > 【水準】⚪妥当（3.0/7）— PER16.37倍・PEG0.220・52週87.4% ／ 💰単元12.4万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 5252 日本ナレッジ｜granville_rebound｜🔥絶好調 🟡やや割高｜FAIL_INSEN｜終値795.0｜💰8.2万円｜—｜⚠日程不明
- 9104 Mitsui O.S.K.Lines,Ltd.｜granville_rebound｜⚡好調 💎割安｜FAIL_INSEN｜終値6898.0｜💰68.6万円｜—｜⚠日程不明 📐進捗 遅れ -11.1%
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調 🟢値頃｜PASS｜終値427.0｜💰4.3万円｜reversal 指値427 SL418｜📐進捗 上振れ 12.1% 📆雇用統計明け
  > 【業態】中古バイク買い取り最大手。専門店「バイク王」で買い取り・小売を全国展開。
  > 【いま】終値427円・直近5日+0.47%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.6/7）— PER8.15倍・PEG0.210・52週53.1% ／ 💰単元4.3万円
  > 【戦略】当日終値427円の指値で反転を取りにいく。SL418円（直近5日安値）
- 4937 Waqoo Inc.｜granville_rebound｜⚡好調 🟢値頃｜FAIL_UWAHIGE｜終値2034.0｜💰19.7万円｜—｜⚠日程不明
- 6742 京三製作所｜granville_rebound｜⚡好調 🟢値頃｜FAIL_INSEN｜終値901.0｜💰9.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3850 INTRAMART CORPORATION｜granville_rebound｜⚡好調 💎割安｜FAIL_UWAHIGE｜終値3195.0｜💰31.3万円｜—｜⚠日程不明 📐進捗 上振れ 46.6%
- 4040 NANKAI CHEMICAL COMPANY LIMITED｜granville_rebound｜⚡好調 💎割安｜FAIL_INSEN｜終値3650.0｜💰37.5万円｜—｜⚠日程不明 📐進捗 上振れ 20.1%
- 7083 AHC Group Inc｜granville_rebound｜⚡好調 ⚪妥当｜FAIL_UWAHIGE｜終値1059.0｜💰10.8万円｜—｜📐進捗 遅れ -19.7%
- 6638 Mimaki Engineering Co., Ltd.｜granville_rebound｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値1992.0｜💰19.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 20.3%
- 6958 日本シイエムケイ｜granville_rebound｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値690.0｜💰7.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -42.9%
- 7826 フルヤ金属｜granville_rebound｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値8600.0｜💰89.3万円｜—｜⚠日程不明 📐進捗 上振れ 14.6%
- 7213 LECIP Holdings Corporation｜granville_rebound｜⚡好調 💎割安｜FAIL_INSEN｜終値579.0｜💰5.7万円｜—｜⚠日程不明
- 4667 Aisan Technology Co.,Ltd.｜granville_rebound/changepoint/changepoint🔔｜⚡好調 🟢値頃｜FAIL_INSEN｜終値678.0｜💰6.3万円｜—｜⚠日程不明 📐進捗 遅れ -93.8%
- 6904 Harada Industry Co., Ltd.｜granville_rebound｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値654.0｜💰6.7万円｜—｜⚠日程不明 📐進捗 上振れ 51.4%
- 4052 Ficha Inc.｜granville_rebound｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値587.0｜💰5.8万円｜—｜⚠日程不明 📐進捗 上振れ 32.0%
- 3763 Pro-Ship Incorporated｜granville_rebound｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値1767.0｜💰18.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 428A Cypress Holdings Co., Ltd.｜granville_rebound｜✅順調 ⚪妥当｜FAIL_INSEN｜終値1389.0｜💰13.9万円｜—｜⚡材料後出し
- 3371 ソフトクリエイトホールディングス｜granville_rebound｜✅順調 🔴過熱｜PASS｜終値2154.0｜💰21.5万円｜⛔提案なし(指名鮮度切れ 18営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 【業態】ITソリューション、ECサイト構築パッケージが主力。IT、EC関連のクラウド、ソリューション事業注力。
  > 【いま】終値2,154円・直近5日+8.90%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER12.96倍・PEG141.354・52週76.2% ／ 💰単元21.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 18営業日)）
- 4025 多木化学｜granville_rebound｜✅順調 🔴過熱｜FAIL_INSEN｜終値5920.0｜💰59.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 31.9%
- 4396 System Support Holdings Inc.｜granville_rebound｜✅順調 ⚪妥当｜FAIL_UWAHIGE｜終値1336.0｜💰12.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -47.2%
- 4849 en Inc.｜granville_rebound｜⚠減速 🟡やや割高｜FAIL_UWAHIGE｜終値1583.0｜💰15.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 99.1%
- 5599 S&J Corporation｜granville_rebound｜✅順調 🟡やや割高｜FAIL_INSEN｜終値1527.0｜💰14.8万円｜—｜⚠日程不明 📐進捗 遅れ -20.2%
- 6676 BUFFALO INC.｜granville_rebound｜⚠減速 🟡やや割高｜FAIL_INSEN｜終値3405.0｜💰33.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 57.6%
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化 🟢値頃｜FAIL_INSEN｜終値1042.0｜💰10.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚠バリュートラップ疑い
- 3909 Showcase, Inc. (Japan)｜granville_rebound｜🔻悪化 ⚪妥当｜FAIL_INSEN｜終値496.0｜💰5.1万円｜—｜⚠日程不明 📐進捗 遅れ -96.0%
- 4884 Kringle Pharma, Inc.｜granville_rebound｜⚠減速 🔴過熱｜FAIL_UWAHIGE｜終値633.0｜💰5.9万円｜—｜⚠日程不明
- 3858 Ubiquitous AI Corporation｜granville_rebound｜⚠減速 🟢値頃｜PASS｜終値519.0｜💰5.2万円｜reversal 指値519 SL323｜ストップ高 ⚠日程不明 ⚠業績基調が下向き（⚠減速） ⚠バリュートラップ疑い ℹ相対強い RS20 26.7pt 📆雇用統計明け
  > 【業態】組込みソフトの開発会社。海外製品の組込みも。IoT関連ソリューションに注力。
  > 【いま】終値519円・直近5日+58.23%（材料未確認）
  > 【調子】⚠減速（1/13） — 赤字企業(経常赤字)
  > 【水準】🟢値頃（5.6/7）— PER—倍・PEG—・52週45.9% ／ 💰単元5.2万円
  > 【戦略】当日終値519円の指値で反転を取りにいく。SL323円（直近5日安値）
- 3565 Ascentech KK｜granville_rebound｜🔻悪化 ⚪妥当｜FAIL_UWAHIGE｜終値464.0｜💰4.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 4240 Cluster Technology Co., Ltd.｜granville_rebound｜🔻悪化 🟡やや割高｜FAIL_INSEN｜終値447.0｜💰4.5万円｜—｜⚠日程不明
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可 💎割安｜FAIL_INSEN｜終値294.0｜💰2.9万円｜—｜⚠日程不明
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算) 🟢値頃｜FAIL_UWAHIGE｜終値1012.0｜💰11.9万円｜—｜⚠日程不明
- 8551 北日本銀行｜granville_rebound｜取得不可 ⚪妥当｜FAIL_INSEN｜終値1917.0｜💰19.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3845 I-Freek Mobile Inc.｜granville_rebound｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値301.0｜💰—｜—｜⚠日程不明
- 7360 ONDECK Co., Ltd.｜granville_rebound｜－未評価 －未評価（次回①-9で算定）｜FAIL_INSEN｜終値874.0｜💰—｜—｜

## 変化点銘柄
- 265A Hmcomm Inc.｜changepoint🔔🔔｜🚀確変 🟢値頃｜FAIL_INSEN｜終値644.0｜💰7.2万円｜—｜⚠日程不明 📐進捗 上振れ 13.2% 🔒実弾封印中(PL3紙ログ収集中)
- 6866 Hioki E.E. Corporation｜changepoint/changepoint🔔/changepoint🔔🔔｜🔥絶好調 💎割安｜FAIL_INSEN｜終値8710.0｜💰87.0万円｜—｜⚠日程不明 📐進捗 上振れ 10.5% 🔒実弾封印中(PL3紙ログ収集中)
- 7318 Serendip Holdings Co.,Ltd.｜changepoint/changepoint🔔🔔｜🔥絶好調 💎割安｜FAIL_UWAHIGE｜終値912.0｜💰7.9万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中) ⚡材料後出し
- 593A Tier IV, Inc.｜changepoint🔔🔔/changepoint/changepoint🔔｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値1791.0｜💰17.2万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 3923 ラクス｜changepoint🔔🔔/changepoint🔔｜⚠減速 ⚪妥当｜FAIL_INSEN｜終値888.2｜💰9.4万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4165 PLAID Inc.｜changepoint🔔🔔｜✅順調 ⚪妥当｜FAIL_INSEN｜終値219.0｜💰2.4万円｜—｜⚠日程不明 📐進捗 遅れ -44.6% 🔒実弾封印中(PL3紙ログ収集中)
- 5803 Fujikura Ltd.｜changepoint🔔/changepoint｜🚀確変 💎割安｜FAIL_INSEN｜終値2468.0｜💰24.7万円｜—｜⚠日程不明 📐進捗 上振れ 30.1% 🔒実弾封印中(PL3紙ログ収集中)
- 5136 tripla Co.,Ltd.｜changepoint🔔｜🚀確変 ⚪妥当｜FAIL_INSEN｜終値2485.0｜💰24.7万円｜—｜📐進捗 上振れ 64.1% 🔒実弾封印中(PL3紙ログ収集中)
- 4011 Headwaters Co.,Ltd｜changepoint🔔｜🚀確変 🟢値頃｜FAIL_INSEN｜終値1598.0｜💰15.5万円｜—｜⚠日程不明 📐進捗 遅れ -19.4% 🔒実弾封印中(PL3紙ログ収集中) ⚡材料後出し
- 6136 OSG CORP｜changepoint🔔｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値3205.0｜💰32.8万円｜—｜🔒実弾封印中(PL3紙ログ収集中)
- 8697 Japan Exchange Group, Inc.｜changepoint🔔/changepoint｜🔥絶好調 ⚪妥当｜FAIL_INSEN｜終値2256.5｜💰22.1万円｜—｜⚠日程不明 📐進捗 上振れ 24.0% 🔒実弾封印中(PL3紙ログ収集中)
- 9218 メンタルヘルステクノロジーズ｜changepoint🔔｜⚡好調 🟢値頃｜FAIL_INSEN｜終値750.0｜💰7.2万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 5590 NETSTARS Co.,Ltd.｜changepoint🔔｜⚡好調 💎割安｜FAIL_INSEN｜終値640.0｜💰6.1万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4488 AI inside Inc.｜changepoint🔔｜⚡好調 🟢値頃｜FAIL_INSEN｜終値1700.0｜💰16.6万円｜—｜⚠日程不明 📐進捗 上振れ 38.5% 🔒実弾封印中(PL3紙ログ収集中)
- 286A ユカリア｜changepoint🔔｜⚡好調 💎割安｜FAIL_INSEN｜終値669.0｜💰6.7万円｜—｜⚠日程不明 📐進捗 遅れ -50.7% 🔒実弾封印中(PL3紙ログ収集中)
- 6597 HPC SYSTEMS Inc.｜changepoint/changepoint🔔｜⚡好調 💎割安｜FAIL_INSEN｜終値2645.0｜💰22.5万円｜—｜⚠日程不明 📐進捗 遅れ -20.2% 🔒実弾封印中(PL3紙ログ収集中)
- 4071 Plus Alpha Consulting Co.,Ltd.｜changepoint🔔｜✅順調 ⚪妥当｜FAIL_INSEN｜終値1865.0｜💰19.6万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中) ⚡材料後出し
- 6284 日精エー・エス・ビー機械｜changepoint🔔｜✅順調 ⚪妥当｜FAIL_INSEN｜終値8180.0｜💰78.9万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 3993 PKSHA Technology Inc.｜changepoint🔔/changepoint｜取得不可 🟢値頃｜FAIL_INSEN｜終値2912.0｜💰28.2万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 3989 シェアテク｜changepoint🔔｜業績データ取得不可(売上/経常欠損) ⏸判定不能｜FAIL_INSEN｜終値1532.0｜💰15.3万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4493 Cyber Security Cloud, Inc.｜changepoint｜➖横ばい 🟡やや割高｜FAIL_INSEN｜終値2092.0｜💰17.6万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)

## 🤖AI特需銘柄（スキャン由来 ai/sr/dm/an）
- 波: 📡エネマネ・計量／❄️冷却・空調／🌐光通信／🔬基板・素材／🏢大型・指数寄与／25MA 上回り率 📡エネマネ・計量 85.71%・❄️冷却・空調 83.33%・🌐光通信 54.55%・🔬基板・素材 50.0%・🏢大型・指数寄与 58.62%
- スキャン候補（当夜 scored_at 一致）: {'ai_momentum': 0, 'ai_reversal': 0, 'dm_momentum': 4, 'dm_reversal': 3, 'an_momentum': 1, 'an_reversal': 0, 'sr_momentum': 3, 'sr_reversal': 1}
- 4063 信越化学工業｜ai_momentum/ai_reversal/sr_universe｜⚡好調 🟡やや割高｜FAIL_INSEN｜終値5979.0｜💰60.7万円｜—｜⚠日程不明
- 6505 東洋電機製造｜ai_reversal/ai_momentum｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値3175.0｜💰31.4万円｜—｜
- 6988 日東電工｜ai_momentum/ai_reversal｜⚡好調 🔴過熱｜FAIL_INSEN｜終値3718.0｜💰37.5万円｜—｜⚠日程不明
- 6367 ダイキン工業｜ai_momentum/sr_universe/sr_momentum｜✅順調 🔴過熱｜FAIL_INSEN｜終値24300.0｜💰237.8万円｜—｜⚠日程不明
- 6834 精工技研｜ai_reversal｜🚀確変 💎割安｜FAIL_INSEN｜終値4255.0｜💰41.7万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 24.0%
- 4062 イビデン｜ai_reversal/sr_reversal/an_reversal/sr_universe｜🚀確変 🟢値頃｜FAIL_INSEN｜終値6052.0｜💰59.1万円｜—｜⚠日程不明 📐進捗 遅れ -20.5%
- 6857 アドバンテスト｜ai_reversal/sr_universe/sr_reversal/an_reversal｜🚀確変 ⚪妥当｜FAIL_INSEN｜終値27950.0｜💰280.6万円｜—｜⚠日程不明
- 5801 古河電気工業｜ai_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2107.5｜💰21.2万円｜—｜⚠日程不明 📐進捗 上振れ 31.9%
- 8035 東京エレクトロン｜ai_reversal/sr_universe｜🔥絶好調 💎割安｜FAIL_INSEN｜終値8536.0｜💰86.0万円｜—｜⚠日程不明
- 6918 アバールデータ｜ai_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2904.0｜💰28.3万円｜—｜⚠日程不明 📐進捗 遅れ -17.0%
- 7433 伯東｜ai_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値1569.0｜💰15.5万円｜—｜⚠日程不明
- 6613 QDレーザ｜ai_reversal｜🔥絶好調 🔴過熱｜FAIL_INSEN｜終値1655.0｜💰16.6万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 11.8% 織り込み済みの可能性（押し目待ち推奨圏）
- 4182 三菱ガス化学｜ai_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値3181.0｜💰32.2万円｜—｜⚠日程不明
- 4368 扶桑化学工業｜ai_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2882.0｜💰29.1万円｜—｜⚠日程不明
- 6779 日本電波工業｜ai_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値1855.0｜💰18.9万円｜—｜⚠日程不明
- 2760 東京エレクトロンデバイス｜ai_reversal｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値4170.0｜💰40.6万円｜—｜⚠日程不明
- 6762 TDK｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値2468.5｜💰25.5万円｜—｜⚠日程不明
- 6981 村田製作所｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値5618.0｜💰55.4万円｜—｜⚠日程不明
- 7735 SCREENホールディングス｜ai_reversal/sr_universe｜🔥絶好調 💎割安｜FAIL_INSEN｜終値7718.0｜💰79.5万円｜—｜⚠日程不明 📐進捗 遅れ -10.4%
- 1961 三機工業｜ai_reversal｜🔥絶好調 💎割安｜FAIL_INSEN｜終値2634.0｜💰26.6万円｜—｜⚠日程不明 📐進捗 上振れ 39.8%
- 5384 フジミインコーポレーテッド｜ai_reversal｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値2945.0｜💰29.5万円｜—｜⚠日程不明 📐進捗 上振れ 20.0%
- 6227 AIメカテック｜ai_reversal｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値4020.0｜💰40.8万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 6752 パナソニックHD｜ai_reversal/an_reversal｜⚡好調 💎割安｜FAIL_INSEN｜終値3169.0｜💰30.8万円｜—｜⚠日程不明
- 8159 Tachibana Eletech Co., Ltd.｜granville_oshime/ai_reversal｜⚡好調 🟢値頃｜FAIL_INSEN｜終値4540.0｜💰44.9万円｜—｜⚠日程不明 📐進捗 上振れ 33.1%
- 6971 京セラ｜ai_reversal｜⚡好調 ⚪妥当｜FAIL_INSEN｜終値2917.0｜💰29.1万円｜—｜⚠日程不明 📐進捗 遅れ -13.6%
- 4022 ラサ工業｜ai_reversal｜⚡好調 💎割安｜FAIL_INSEN｜終値1302.0｜💰13.2万円｜—｜⚠日程不明 📐進捗 上振れ 17.6%
- 255A GLテクノHD｜ai_reversal｜✅順調 ⚪妥当｜FAIL_INSEN｜終値3755.0｜💰38.2万円｜—｜⚠日程不明
- 6965 浜松ホトニクス｜ai_reversal｜✅順調 🟡やや割高｜FAIL_INSEN｜終値2168.0｜💰21.2万円｜—｜⚠日程不明
- 5208 有沢製作所｜ai_reversal｜✅順調 🔴過熱｜FAIL_INSEN｜終値2199.0｜💰22.4万円｜—｜⚠日程不明 📐進捗 上振れ 23.9%
- 6643 戸上電機製作所｜ai_reversal｜✅順調 ⚪妥当｜FAIL_INSEN｜終値4855.0｜💰47.8万円｜—｜⚠日程不明 📐進捗 上振れ 23.6%
- 6501 日立製作所｜ai_reversal/sr_universe｜✅順調 🔴過熱｜FAIL_INSEN｜終値5682.0｜💰53.7万円｜—｜⚠日程不明
- 2802 味の素｜ai_reversal/sr_reversal/dm_reversal/sr_universe｜➖横ばい ⚪妥当｜FAIL_INSEN｜終値4344.0｜💰43.8万円｜—｜⚠日程不明
- 9503 関西電力｜ai_reversal/dm_reversal｜🔻悪化 🟡やや割高｜FAIL_UWAHIGE｜終値2734.0｜💰27.3万円｜—｜⚠日程不明 📐進捗 遅れ -36.3%
- 1982 日比谷総合設備｜ai_reversal｜➖横ばい 🔴過熱｜FAIL_INSEN｜終値3320.0｜💰33.1万円｜—｜⚠日程不明 📐進捗 上振れ 14.1%
- 9432 NTT｜ai_reversal/sr_universe｜⚠減速 🔴過熱｜PASS｜終値173.5｜💰1.7万円｜reversal 指値173.5 SL165｜⚠日程不明 📐進捗 遅れ -10.3% ⚠業績基調が下向き（⚠減速） ℹ相対強い RS20 6.3pt 📆雇用統計明け
  > 【業態】国内通信事業最大手。持ち株会社制で地域電話独占。携帯、光回線高シェア。
  > 【いま】終値173.5円・直近5日+2.85%（材料未確認）
  > 【調子】⚠減速（1/13） — 税引前代替
  > 【水準】🔴過熱（1.0/7）— PER14.11倍・PEG—・52週79.8% ／ 💰単元1.7万円
  > 【戦略】当日終値173.5円の指値で反転を取りにいく。SL165円（直近5日安値）
- 6146 ディスコ｜ai_reversal/sr_universe｜取得不可 ⏸判定不能｜FAIL_INSEN｜終値45760.0｜💰448.9万円｜—｜⚠日程不明
- 6723 ルネサスエレクトロニクス｜ai_reversal/sr_universe｜取得不可 ⏸判定不能｜FAIL_INSEN｜終値2809.5｜💰27.8万円｜—｜⚠日程不明
- 9984 ソフトバンクグループ｜ai_reversal/sr_universe｜業績データ取得不可(経常益予想非開示) ⏸判定不能｜FAIL_INSEN｜終値3169.0｜💰32.4万円｜—｜⚠日程不明
- 3407 旭化成｜sr_universe/sr_momentum｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値1664.5｜💰16.8万円｜—｜⚠日程不明 📐進捗 上振れ 15.2%
- 4307 野村総合研究所｜sr_universe/an_momentum/sr_momentum｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値7223.0｜💰68.5万円｜—｜⚠日程不明 📐進捗 遅れ -31.2% 🧬アンソロ 🤝②提携・採用層 🧭SR ②ソフト・情報通信
- 4502 武田薬品工業｜sr_universe/sr_momentum｜⚡好調 ⚪妥当｜FAIL_UWAHIGE｜終値7394.0｜💰71.7万円｜—｜⚠日程不明
- 7832 バンダイナムコホールディングス｜sr_momentum/sr_universe｜⚡好調 🔴過熱｜PASS｜終値7135.0｜💰71.3万円｜momentum 逆指値7196 SL6763.3 上限7268 乖離0.9%｜⚠日程不明 ⚠1単元でリスク枠超過（43,270円） 📆雇用統計明け
  > 【業態】総合娯楽企業。玩具で首位級。人気キャラクターやゲーム、映像、娯楽施設など。
  > 【いま】終値7,135円・直近5日-2.38%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🔴過熱（1.0/7）— PER28.26倍・PEG1.627・52週89.5% ／ 💰単元71.3万円
  > 【戦略】当日高値超えの逆指値7196円で順張り参戦を検討。上限7268円・SL6763.3円目安／⚠1単元リスク43,270円（枠超過）
- 4452 花王｜sr_universe/dm_momentum/sr_momentum｜⚡好調 🔴過熱｜FAIL_UWAHIGE｜終値4236.0｜💰41.4万円｜—｜⚠日程不明 📐進捗 上振れ 10.7%
- 4684 オービック｜sr_universe/sr_momentum｜⚡好調 🔴過熱｜FAIL_UWAHIGE｜終値6648.0｜💰64.2万円｜—｜⚠日程不明 🧭SR ②ソフト・情報通信
- 4568 第一三共｜granville_tenkan/sr_universe/sr_momentum｜✅順調 🟡やや割高｜PASS｜終値2941.5｜💰29.4万円｜momentum 逆指値2949.5 SL2772.1 上限2979 乖離0.3%｜⚠日程不明 📐進捗 遅れ -18.0% 🧭SR ④内需ディフェンシブ 📆雇用統計明け
  > 【業態】国内製薬大手。循環器と感染症に強み。がん新薬で英アストラゼネカと提携。
  > 【いま】終値2,941.5円・直近5日+2.42%（材料未確認）
  > 【調子】✅順調（4/13） — 税引前代替
  > 【水準】🟡やや割高（2.0/7）— PER21.35倍・PEG1.500・52週44.7% ／ 💰単元29.4万円
  > 【戦略】当日高値超えの逆指値2949.5円で順張り参戦を検討。上限2979円・SL2772.1円目安
- 9983 ファーストリテイリング｜sr_universe/dm_momentum/sr_momentum｜✅順調 🔴過熱｜FAIL_UWAHIGE｜終値78890.0｜💰846.4万円｜—｜
- 9201 日本航空｜sr_universe/sr_momentum｜🔻悪化 ⚪妥当｜FAIL_UWAHIGE｜終値3525.0｜💰35.2万円｜—｜⚠日程不明
- 9843 ニトリホールディングス｜sr_momentum/dm_momentum/sr_universe｜➖横ばい 🔴過熱｜FAIL_UWAHIGE｜終値3647.0｜💰36.4万円｜—｜⚠日程不明
- 4716 日本オラクル｜sr_reversal/sr_universe/sr_momentum｜取得不可 ⏸判定不能｜FAIL_INSEN｜終値10495.0｜💰100.7万円｜—｜⚠日程不明
- 8309 三井住友トラストグループ｜sr_universe/sr_momentum｜取得不可 ⏸判定不能｜FAIL_INSEN｜終値1686.5｜💰17.4万円｜—｜⚠日程不明
- 8766 東京海上ホールディングス｜sr_reversal/sr_universe/sr_momentum｜取得不可 ⏸判定不能｜FAIL_UWAHIGE｜終値605.1｜💰6.1万円｜—｜⚠日程不明
- 5401 日本製鉄｜sr_universe/granville_tenkan/sr_reversal｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値683.7｜💰7.0万円｜—｜⚠日程不明 ⚡材料後出し
- 6963 ローム｜sr_reversal/sr_universe｜🔥絶好調 🟢値頃｜FAIL_INSEN｜終値3010.0｜💰30.0万円｜—｜⚠日程不明 📐進捗 遅れ -54.3%
- 7267 本田技研工業｜sr_universe/sr_reversal｜🔥絶好調 ⚪妥当｜PASS｜終値1834.0｜💰18.3万円｜reversal 指値1834 SL1774｜⚠日程不明 📆雇用統計明け
  > 【業態】2輪で世界首位、4輪も世界上位。米で高収益。小型ジェット拡大。脱エンジンへ舵。
  > 【いま】終値1,834円・直近5日+3.27%（材料未確認）
  > 【調子】🔥絶好調（8/13） — 税引前代替
  > 【水準】⚪妥当（4.0/7）— PER14.28倍・PEG0.048・52週84.1% ／ 💰単元18.3万円
  > 【戦略】当日終値1834円の指値で反転を取りにいく。SL1774円（直近5日安値）
- 4005 住友化学｜granville_tenkan/sr_reversal/sr_universe｜⚡好調 💎割安｜FAIL_INSEN｜終値471.0｜💰4.9万円｜—｜⚠日程不明
- 5367 Nikkato Corporation｜granville_rebound/sr_reversal/sr_universe｜⚡好調 🟢値頃｜FAIL_INSEN｜終値992.0｜💰10.2万円｜—｜⚠日程不明 📐進捗 上振れ 52.0%
- 1605 INPEX｜sr_reversal/sr_universe｜⚠減速 🟢値頃｜FAIL_UWAHIGE｜終値3460.0｜💰34.8万円｜—｜⚠日程不明 ⚠バリュートラップ疑い
- 9202 ANAホールディングス｜sr_universe/sr_reversal｜🔻悪化 🔴過熱｜PASS｜終値3252.0｜💰32.5万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 📐進捗 上振れ 26.0% 🧭SR ⑧テーマ（空運・高配当・REIT・防衛） ⚠業績基調が下向き（🔻悪化）
  > 【業態】国内線、国際線で首位。アジア近距離路線に強み。傘下にピーチ、ウイングス。
  > 【いま】終値3,252円・直近5日-0.49%（材料未確認）
  > 【調子】🔻悪化（3/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER14.15倍・PEG—・52週77.2% ／ 💰単元32.5万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 2914 日本たばこ産業｜sr_reversal/dm_reversal/sr_universe｜業績データ取得不可 ⚪妥当｜FAIL_INSEN｜終値6088.0｜💰60.2万円｜—｜⚠日程不明
- 4478 freee K.K.｜changepoint/changepoint🔔/changepoint🔔🔔/sr_reversal/sr_universe/granville_rebound｜取得不可 ⚪妥当｜FAIL_INSEN｜終値2835.0｜💰29.5万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 4689 LINEヤフー｜sr_universe/sr_reversal｜取得不可 ⚪妥当｜FAIL_UWAHIGE｜終値517.1｜💰5.2万円｜—｜⚠日程不明
- 4911 資生堂｜dm_momentum｜🔥絶好調 ⚪妥当｜FAIL_UWAHIGE｜終値4352.0｜💰43.4万円｜—｜⚠日程不明 ⚡材料後出し
- 7550 ゼンショーホールディングス｜dm_momentum｜⚡好調 🔴過熱｜PASS｜終値13245.0｜💰132.4万円｜momentum 逆指値13340 SL12534.9 上限13473.4 乖離0.7%｜⚠日程不明 ⚠1単元でリスク枠超過（80,510円） 📆雇用統計明け
  > 【業態】未取得（次回以降に取得）
  > 【いま】終値13,245円・直近5日-2.75%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🔴過熱（1.0/7）— PER40.33倍・PEG1.930・52週87.3% ／ 💰単元132.4万円
  > 【戦略】当日高値超えの逆指値13340円で順張り参戦を検討。上限13473.4円・SL12534.9円目安／⚠1単元リスク80,510円（枠超過）
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調 🔴過熱｜PASS｜終値3659.0｜💰36.6万円｜momentum 逆指値3666 SL3445.1 上限3702.7 乖離0.2%（⏸位置不適(25MA下 -1.04%)）｜⚠日程不明 📆雇用統計明け
  > 【業態】ファミレス最大手。「ガスト」が主力。国内重視で強みの郊外から都市部に進出。
  > 【いま】終値3,659円・直近5日-2.03%（材料未確認）
  > 【調子】⚡好調（6/13） — 税引前代替
  > 【水準】🔴過熱（0.0/7）— PER40.61倍・PEG2.868・52週81.7% ／ 💰単元36.6万円
  > 【戦略】当日高値超えの逆指値3666円で順張り参戦を検討。上限3702.7円・SL3445.1円目安
- 9861 吉野家ホールディングス｜dm_momentum｜⚡好調 🔴過熱｜PASS｜終値5130.0｜💰51.3万円｜momentum 逆指値5142 SL4832.5 上限5193.4 乖離0.2%｜⚠日程不明 ⚠1単元でリスク枠超過（30,950円） 📆雇用統計明け
  > 【業態】牛丼屋老舗。収益柱「吉野家」と「はなまるうどん」を全国展開。ラーメン店も。
  > 【いま】終値5,130円・直近5日+3.57%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🔴過熱（0.0/7）— PER55.10倍・PEG3.037・52週98.6% ／ 💰単元51.3万円
  > 【戦略】当日高値超えの逆指値5142円で順張り参戦を検討。上限5193.4円・SL4832.5円目安／⚠1単元リスク30,950円（枠超過）
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調 ⚪妥当｜PASS｜終値1825.0｜💰18.2万円｜momentum 逆指値1833.5 SL1723 上限1851.8 乖離0.5%｜⚠日程不明 📐進捗 上振れ 60.4% 📆雇用統計明け
  > 【業態】北関東地盤の家電量販大手。デンコードーなど買収で全国。現金値引きに特徴。
  > 【いま】終値1,825円・直近5日+5.13%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（4.0/7）— PER14.10倍・PEG1.476・52週42.9% ／ 💰単元18.2万円
  > 【戦略】当日高値超えの逆指値1833.5円で順張り参戦を検討。上限1851.8円・SL1723円目安
- 3028 アルペン｜dm_momentum｜⚡好調 ⚪妥当｜PASS｜終値2665.0｜💰26.6万円｜momentum 逆指値2671 SL2509.8 上限2697.7 乖離0.2%｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📆雇用統計明け
  > 【業態】スポーツ専門店最大手。スポーツ、ゴルフ、アウトドア用品店を全国展開。フィットネス事業も。
  > 【いま】終値2,665円・直近5日+0.34%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（3.0/7）— PER16.12倍・PEG0.888・52週91.8% ／ 💰単元26.6万円
  > 【戦略】当日高値超えの逆指値2671円で順張り参戦を検討。上限2697.7円・SL2509.8円目安
- 9143 SG Holdings Co., Ltd.｜granville_tenkan/dm_momentum｜⚡好調 🟡やや割高｜PASS｜終値1664.0｜💰16.6万円｜momentum 逆指値1668 SL1567.4 上限1684.7 乖離0.2%｜⚠日程不明 🏠内需 🚃鉄道・通信・公益 📆雇用統計明け
  > 【業態】佐川急便グループ持株会社。宅配、企業間物流に強み。ロジスティードHDと提携。
  > 【いま】終値1,664円・直近5日+4.00%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🟡やや割高（2.0/7）— PER15.28倍・PEG2.255・52週96.4% ／ 💰単元16.6万円
  > 【戦略】当日高値超えの逆指値1668円で順張り参戦を検討。上限1684.7円・SL1567.4円目安
- 2809 キユーピー｜dm_momentum｜⚡好調 🔴過熱｜PASS｜終値4938.0｜💰49.4万円｜momentum 逆指値4948 SL4650.2 上限4997.5 乖離0.2%｜📆雇用統計明け
  > 【業態】マヨネーズ・ドレッシング最大手。サラダ・惣菜も。医・介護食やファインケミカルにも展開。
  > 【いま】終値4,938円・直近5日+1.79%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🔴過熱（0.0/7）— PER26.14倍・PEG3.743・52週94.4% ／ 💰単元49.4万円
  > 【戦略】当日高値超えの逆指値4948円で順張り参戦を検討。上限4997.5円・SL4650.2円目安
- 1878 Daito Trust Construction Co., Ltd.｜granville_tenkan/dm_momentum｜✅順調 ⚪妥当｜FAIL_UWAHIGE｜終値3277.0｜💰33.5万円｜—｜⚠日程不明
- 3087 ドトール・日レスホールディングス｜dm_momentum｜✅順調 🔴過熱｜FAIL_UWAHIGE｜終値4260.0｜💰41.4万円｜—｜📐進捗 上振れ 20.6%
- 2801 キッコーマン｜dm_momentum/dm_reversal｜✅順調 🔴過熱｜PASS｜終値1778.0｜💰17.8万円｜momentum 逆指値1791.5 SL1683.5 上限1809.4 乖離0.8%（⏸位置不適(25MA下 -0.79%)）｜⚠日程不明 🏠内需 🥫食品・日用品 ⚠市場に劣後 RS20 -7.5pt 📆雇用統計明け
  > 【業態】醤油で首位。酒類や食品も展開。北米事業が収益。アジアでデルモンテ商標権。
  > 【いま】終値1,778円・直近5日-0.73%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER26.92倍・PEG68.373・52週73.5% ／ 💰単元17.8万円
  > 【戦略】当日高値超えの逆指値1791.5円で順張り参戦を検討。上限1809.4円・SL1683.5円目安
- 2229 カルビー｜dm_momentum｜✅順調 🔴過熱｜PASS｜終値3449.0｜💰34.5万円｜momentum 逆指値3450 SL3242.1 上限3484.5 乖離0.0%｜⚠日程不明 📆雇用統計明け
  > 【業態】スナック菓子首位。ポテトチップス主力、えびせん、シリアル製品も。海外でEコマース拡大。
  > 【いま】終値3,449円・直近5日+3.33%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER23.98倍・PEG—・52週100.0% ／ 💰単元34.5万円
  > 【戦略】当日高値超えの逆指値3450円で順張り参戦を検討。上限3484.5円・SL3242.1円目安
- 2269 明治ホールディングス｜dm_momentum｜✅順調 🔴過熱｜FAIL_UWAHIGE｜終値4776.0｜💰46.8万円｜—｜⚠日程不明 📐進捗 上振れ 32.0%
- 2587 サントリー食品インターナショナル｜dm_momentum｜✅順調 🔴過熱｜PASS｜終値5373.0｜💰53.7万円｜momentum 逆指値5385 SL5061 上限5438.9 乖離0.2%｜⚠日程不明 ⚠1単元でリスク枠超過（32,400円） 📆雇用統計明け
  > 【業態】サントリーHDの中核。清涼飲料大手。缶コーヒーや茶飲料に強み。海外へ積極展開。
  > 【いま】終値5,373円・直近5日+2.11%（材料未確認）
  > 【調子】✅順調（3/13） — 税引前代替
  > 【水準】🔴過熱（0.0/7）— PER20.12倍・PEG—・52週91.9% ／ 💰単元53.7万円
  > 【戦略】当日高値超えの逆指値5385円で順張り参戦を検討。上限5438.9円・SL5061円目安／⚠1単元リスク32,400円（枠超過）
- 2670 エービーシー・マート｜dm_momentum｜✅順調 🔴過熱｜PASS｜終値3238.0｜💰32.4万円｜momentum 逆指値3256 SL3059.7 上限3288.6 乖離0.6%｜📆雇用統計明け
  > 【業態】靴小売店「ABCマート」を全国展開。スポーツ、カジュアルが軸。海外出店を強化。
  > 【いま】終値3,238円・直近5日-1.13%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🔴過熱（0.0/7）— PER16.81倍・PEG4.270・52週85.4% ／ 💰単元32.4万円
  > 【戦略】当日高値超えの逆指値3256円で順張り参戦を検討。上限3288.6円・SL3059.7円目安
- 2702 日本マクドナルドホールディングス｜dm_momentum｜⚠減速 🔴過熱｜PASS｜終値10360.0｜💰103.6万円｜⛔提案なし(材料後出し)｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚡材料後出し ⚠業績基調が下向き（⚠減速）
  > 【業態】世界的ハンバーガーチェーンで外食国内首位級。大都市圏中心に直営店を展開。
  > 【いま】終値10,360円・直近5日+1.62%・📌その他重要開示月次IRニュース
  > 【調子】⚠減速（3/13） — 減収
  > 【水準】🔴過熱（0.0/7）— PER37.74倍・PEG3.605・52週97.7% ／ 💰単元103.6万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 9616 共立メンテナンス｜dm_momentum｜✅順調 🔴過熱｜FAIL_INSEN｜終値4117.0｜💰39.9万円｜—｜⚠日程不明
- 9532 大阪ガス｜dm_momentum｜➖横ばい 🔴過熱｜FAIL_UWAHIGE｜終値6244.0｜💰61.1万円｜—｜⚠日程不明
- 2810 ハウス食品グループ本社｜dm_momentum｜➖横ばい 🔴過熱｜PASS｜終値5010.0｜💰50.1万円｜momentum 逆指値5013 SL4711.3 上限5063.1 乖離0.1%｜⚠日程不明 ⚠1単元でリスク枠超過（30,170円） 📆雇用統計明け
  > 【業態】カレー、シチュー用ルウでトップ。飲料、健康食品も。乳酸菌事業を拡大。米国で豆腐。
  > 【いま】終値5,010円・直近5日-0.46%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER25.57倍・PEG—・52週95.9% ／ 💰単元50.1万円
  > 【戦略】当日高値超えの逆指値5013円で順張り参戦を検討。上限5063.1円・SL4711.3円目安／⚠1単元リスク30,170円（枠超過）
- 2875 東洋水産｜dm_momentum｜➖横ばい 🔴過熱｜PASS｜終値11705.0｜💰117.0万円｜momentum 逆指値11740 SL11030.9 上限11857.4 乖離0.3%｜⚠日程不明 📐進捗 上振れ 15.8% 🏠内需 🥫食品・日用品 ⚠1単元でリスク枠超過（70,910円） 📆雇用統計明け
  > 【業態】即席麺国内大手。マルちゃんブランドの即席麺・水産・低温食品を展開。
  > 【いま】終値11,705円・直近5日+7.58%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER16.90倍・PEG—・52週76.6% ／ 💰単元117.0万円
  > 【戦略】当日高値超えの逆指値11740円で順張り参戦を検討。上限11857.4円・SL11030.9円目安／⚠1単元リスク70,910円（枠超過）
- 7630 壱番屋｜dm_momentum｜➖横ばい 🔴過熱｜FAIL_INSEN｜終値1240.0｜💰12.4万円｜—｜📋カルテ窓 12/25(残15営業日)
- 8276 平和堂｜dm_momentum｜⚠減速 🟡やや割高｜FAIL_UWAHIGE｜終値2628.0｜💰26.4万円｜—｜📋カルテ窓 12/24(残14営業日) 📐進捗 遅れ -18.3%
- 9948 アークス｜dm_momentum｜⚠減速 🟡やや割高｜PASS｜終値3680.0｜💰36.8万円｜momentum 逆指値3705 SL3478 上限3742.1 乖離0.7%｜🏠内需 🛒食品スーパー ⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】北海道最大の食品スーパー。青森、岩手も首位。ローコスト経営に強み。M&A積極。
  > 【いま】終値3,680円・直近5日+0.55%（材料未確認）
  > 【調子】⚠減速（1/13）
  > 【水準】🟡やや割高（2.0/7）— PER15.81倍・PEG6.902・52週61.2% ／ 💰単元36.8万円
  > 【戦略】当日高値超えの逆指値3705円で順張り参戦を検討。上限3742.1円・SL3478円目安
- 9042 Hankyu Hanshin Holdings, Inc.｜granville_tenkan/dm_momentum｜⚠減速 🔴過熱｜PASS｜終値4976.0｜💰49.8万円｜momentum 逆指値4977 SL4677.4 上限5026.8 乖離0.0%｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】阪急阪神グループの持株会社。鉄道主軸にホテル、エンタメ等多角。梅田再開発。
  > 【いま】終値4,976円・直近5日+11.00%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER12.76倍・PEG—・52週84.9% ／ 💰単元49.8万円
  > 【戦略】当日高値超えの逆指値4977円で順張り参戦を検討。上限5026.8円・SL4677.4円目安
- 9531 東京ガス｜dm_momentum｜⚠減速 🔴過熱｜PASS｜終値7234.0｜💰72.3万円｜momentum 逆指値7257 SL6820.6 上限7329.6 乖離0.3%｜⚠日程不明 ⚠業績基調が下向き（⚠減速） ⚠1単元でリスク枠超過（43,640円） 📆雇用統計明け
  > 【業態】都市ガス最大手。地域冷暖房に力。海外ガス田開発も。電力事業を拡大。
  > 【いま】終値7,234円・直近5日+7.65%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER17.25倍・PEG—・52週66.3% ／ 💰単元72.3万円
  > 【戦略】当日高値超えの逆指値7257円で順張り参戦を検討。上限7329.6円・SL6820.6円目安／⚠1単元リスク43,640円（枠超過）
- 9602 東宝｜dm_momentum｜⚠減速 🔴過熱｜PASS｜終値1920.0｜💰19.2万円｜momentum 逆指値1930.5 SL1814.2 上限1949.8 乖離0.5%｜📐進捗 遅れ -18.8% 🏠内需 🎢レジャー・サービス ⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】阪急系の邦画配給最大手。テレビ放送・動画配信に強み。不動産賃貸高収益。
  > 【いま】終値1,920円・直近5日+3.45%（材料未確認）
  > 【調子】⚠減速（0/13） — 減収
  > 【水準】🔴過熱（0.0/7）— PER33.28倍・PEG—・52週98.6% ／ 💰単元19.2万円
  > 【戦略】当日高値超えの逆指値1930.5円で順張り参戦を検討。上限1949.8円・SL1814.2円目安
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調 🟡やや割高｜PASS｜終値2360.0｜💰23.6万円｜reversal 指値2360 SL2202｜⚠日程不明 📆雇用統計明け
  > 【業態】宅配便最大手。集配網と配送品質に定評。物流増で生産性の改革を強化。
  > 【いま】終値2,360円・直近5日+4.80%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟡やや割高（2.8/7）— PER46.73倍・PEG0.780・52週96.5% ／ 💰単元23.6万円
  > 【戦略】当日終値2360円の指値で反転を取りにいく。SL2202円（直近5日安値）
- 7581 サイゼリヤ｜dm_reversal｜⚡好調 🟡やや割高｜PASS｜終値8690.0｜💰86.9万円｜oshime 指値8680 SL8633.2 乖離-0.1%｜🏠内需 🍜外食 📆雇用統計明け
  > 【業態】イタリアンレストラン「サイゼリヤ」を直営展開。低価格メニューに特色。中国展開に注力。
  > 【いま】終値8,690円・直近5日+1.52%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟡やや割高（2.0/7）— PER31.94倍・PEG1.354・52週89.5% ／ 💰単元86.9万円
  > 【戦略】8680円までの押し目を指値で待つ。SL8633.2円（25日線基準）
- 8113 ユニ・チャーム｜dm_reversal｜✅順調 🔴過熱｜PASS｜終値1089.5｜💰10.9万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 🏠内需 🥫食品・日用品
  > 【業態】衛生用品大手。生理用品、紙おむつで首位。ペットケア用品も。アジアに強み。
  > 【いま】終値1,089.5円・直近5日+1.11%（材料未確認）
  > 【調子】✅順調（4/13） — 税引前代替
  > 【水準】🔴過熱（1.0/7）— PER26.77倍・PEG3.477・52週72.5% ／ 💰単元10.9万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4927 ポーラ・オルビスホールディングス｜dm_reversal/granville_oshime｜✅順調 🔴過熱｜FAIL_UWAHIGE｜終値1465.0｜💰14.5万円｜—｜⚠日程不明
- 9021 西日本旅客鉄道｜dm_reversal｜➖横ばい 🟡やや割高｜PASS｜終値3192.0｜💰31.9万円｜reversal 指値3192 SL3115｜⚠日程不明 📆雇用統計明け
  > 【業態】北陸、近畿、中国に鉄道を展開。関西圏、山陽新幹線と北陸新幹線が主力。
  > 【いま】終値3,192円・直近5日-2.12%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🟡やや割高（2.0/7）— PER12.21倍・PEG—・52週68.7% ／ 💰単元31.9万円
  > 【戦略】当日終値3192円の指値で反転を取りにいく。SL3115円（直近5日安値）
- 3099 三越伊勢丹ホールディングス｜dm_reversal｜➖横ばい 🔴過熱｜FAIL_INSEN｜終値1830.5｜💰19.3万円｜—｜⚠日程不明 📐進捗 上振れ 12.6%
- 7516 コーナン商事｜dm_reversal｜➖横ばい 🔴過熱｜PASS｜終値4900.0｜💰49.0万円｜reversal 指値4900 SL4660｜📐進捗 上振れ 18.4% 📆雇用統計明け
  > 【業態】大阪地盤のホームセンター大手。関東に進出、同業買収も。大型店舗展開に注力。
  > 【いま】終値4,900円・直近5日+1.98%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER11.31倍・PEG9.538・52週97.3% ／ 💰単元49.0万円
  > 【戦略】当日終値4900円の指値で反転を取りにいく。SL4660円（直近5日安値）
- 3048 Bic Camera Inc.｜granville_oshime/dm_reversal｜⚠減速 🟡やや割高｜PASS｜終値1818.0｜💰18.2万円｜reversal 指値1818 SL1739｜⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】家電量販店大手。首都圏駅前に大型店を展開。ネット販売も。傘下にコジマ。
  > 【いま】終値1,818円・直近5日+0.03%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🟡やや割高（2.0/7）— PER14.68倍・PEG9.701・52週75.0% ／ 💰単元18.2万円
  > 【戦略】当日終値1818円の指値で反転を取りにいく。SL1739円（直近5日安値）
- 2267 Yakult Honsha Co., Ltd.｜granville_tenkan/dm_reversal｜⚠減速 🔴過熱｜PASS｜終値2827.5｜💰28.3万円｜reversal 指値2827.5 SL2613.5｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】乳酸菌飲料最大手。独自の販売員網に強み。医薬品推進。海外収益が柱。
  > 【いま】終値2,827.5円・直近5日+2.22%・📌その他重要開示Corporate Governance Report
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER17.08倍・PEG—・52週64.0% ／ 💰単元28.3万円
  > 【戦略】当日終値2827.5円の指値で反転を取りにいく。SL2613.5円（直近5日安値）
- 2695 くら寿司｜dm_reversal｜⚠減速 🔴過熱｜PASS｜終値1697.0｜💰17.0万円｜reversal 指値1697 SL1643｜⏰決算 12/10(残4営業日) 📐進捗 遅れ -32.6% ⚠業績基調が下向き（⚠減速） 📆雇用統計明け
  > 【業態】関西地盤の回転ずしチェーン「くら寿司」を直営で全国展開。店舗運営をIT化。
  > 【いま】終値1,697円・直近5日-1.57%（材料未確認）
  > 【調子】⚠減速（0/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER45.01倍・PEG—・52週49.0% ／ 💰単元17.0万円
  > 【戦略】当日終値1697円の指値で反転を取りにいく。SL1643円（直近5日安値）
- 4704 トレンドマイクロ｜an_momentum｜✅順調 🔴過熱｜FAIL_INSEN｜終値8238.0｜💰78.0万円｜—｜⚠日程不明 📐進捗 上振れ 21.9%
- 408A iシェアーズ AI グローバル・イノベーション アクティブ ETF（ベストAI）｜an_reversal｜取得不可 ⏸判定不能｜FAIL_INSEN｜終値238.3｜💰0.2万円｜—｜⚠日程不明

## 📡常駐観測（SR ユニバース）
- 常駐 82銘柄（うち SR 単独 36）: PASS 4件 — 提案なし（ボードの SR タブで見る）

## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 6533 Orchestra Holdings Inc.｜FAIL_INSEN｜📌その他重要開示 12-04 18:45 スポンサードリサーチレポート公開のお知らせ（2026年12月期 第3四半期決算フォローアップ）
- 4011 Headwaters Co.,Ltd｜FAIL_INSEN｜📌その他重要開示 12-04 17:00 [Delayed]Financial Supplementary Materials for the Third Quarter of FY2026
- 4011 Headwaters Co.,Ltd｜FAIL_INSEN｜📌その他重要開示 12-04 17:00 [Delayed]Consolidated Financial Results for the Third Quarter of the Fiscal Year Ending December 31, 2026
- 4293 セプテーニ・ホールディングス（セプテニＨＤ）｜FAIL_INSEN｜📌その他重要開示 12-04 17:00 株式会社シェアードリサーチによるアナリストレポート公開のお知らせ
- 4765 ＳＢＩグローバルアセットマネジメント｜FAIL_INSEN｜📌その他重要開示 12-04 17:00 Monthly Disclosure of Assets Under Management (End of November 2026)
- 4765 ＳＢＩグローバルアセットマネジメント｜FAIL_INSEN｜📌その他重要開示 12-04 17:00 運用資産残高の月次開示（2026年11月末）
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 17:00 Notice Concerning Disposal of Treasury Shares in Connection with the Continuation of the Share-based Compensation Program
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 17:00 Notice Concerning Determination of Matters Related to Share Acquisition Under the Share-based Compensation Program
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 17:00 株式報酬制度における株式取得に係る事項の決定に関するお知らせ
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 17:00 株式報酬制度の継続に伴う自己株式の処分に関するお知らせ
- 3769 GMO Payment Gateway, Inc.｜FAIL_INSEN｜📌その他重要開示 12-04 16:00 GMOペイメントゲートウェイ、CDP2026「気候変動」分野で最高評価の「Aリスト」企業に2年連続選定
- 4071 Plus Alpha Consulting Co.,Ltd.｜FAIL_INSEN｜📌その他重要開示 12-04 16:00 独立役員届出書
- 8601 大和証券グループ本社｜FAIL_INSEN｜📌その他重要開示 12-04 16:00 「サンタチャリティプログラム」10周年～役職員等の募金、今年度は過去最高の1,400万円超～
- 8919 KATITAS CO. LTD.｜FAIL_UWAHIGE｜📌その他重要開示 12-04 16:00 Announcement of Results of Tender Offer Bid for Shares in Toubujyuhan Co., Ltd.  (Securities Code: 3297) and Change in Subsidiary
- 8919 KATITAS CO. LTD.｜FAIL_UWAHIGE｜📌その他重要開示 12-04 16:00 株式会社東武住販（証券コード：3297）の株式に対する公開買付けの結果及び子会社の異動に関するお知らせ
- 262A INTERMESTIC INC.｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 November 2026 Monthly Domestic Sales Summary for fiscal year Jan. 1, 2026 through Dec. 31, 2026 (% YoY)
- 262A INTERMESTIC INC.｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 2026年11月度(2026年12月期)国内月次売上速報
- 2702 日本マクドナルドホールディングス｜PASS｜📌その他重要開示 12-04 15:30 月次IRニュース
- 3556 RenetJapanGroup, Inc.｜PASS｜👥主要株主・大量保有 12-04 15:30 第三者割当による新株式、第26回新株予約権および第27回新株予約権の発行に係る払込の完了ならびに主要株主の異動に関するお知らせ
- 3994 マネーフォワード｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 Notice Regarding Expected Recording of Sales of Operational Investment Securities at Consolidated Subsidiary Fund
- 3994 マネーフォワード｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 当社子会社ファンドにおける営業投資有価証券売上高の計上見込みに関するお知らせ
- 4258 AMIYA Corporation｜FAIL_INSEN｜📦特需・大口 12-04 15:30 （開示事項の経過）サイバーソリューションズ株式会社との資本業務提携の進捗、並びに同社株式の買集め行為に該当する株式取得に関するお知らせ
- 428A Cypress Holdings Co., Ltd.｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 （取消）「支配株主等に関する事項について」の取消について
- 436A サイバーソリューションズ（サイバＳＯＬ）｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 2027年4月期第2四半期決算説明資料
- 436A サイバーソリューションズ（サイバＳＯＬ）｜FAIL_INSEN｜📊決算発表 12-04 15:30 2027年４月期 第２四半期（中間期）決算短信〔ＩＦＲＳ〕(非連結)
- 436A サイバーソリューションズ（サイバＳＯＬ）｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 主要株主及び主要株主である筆頭株主、支配株主（親会社を除く。）の異動並びに政令で定める買集め行為に関するお知らせ
- 436A サイバーソリューションズ（サイバＳＯＬ）｜FAIL_INSEN｜📦特需・大口 12-04 15:30 （開示事項の経過）株式会社網屋との資本業務提携の進捗、並びに株式の売出しに関するお知らせ
- 4911 資生堂｜FAIL_UWAHIGE｜📌その他重要開示 12-04 15:30 Notice Regarding the End of Production at the Shanghai Factory of Chinese Subsidiary Shiseido Cosmetics Manufacturing Co., Ltd.
- 4911 資生堂｜FAIL_UWAHIGE｜📌その他重要開示 12-04 15:30 中国子会社 資生堂化粧品製造有限公司 上海工場の生産終了に関するお知らせ
- 5033 Nulab Inc.｜PASS｜📌その他重要開示 12-04 15:30 当社サービス「Cacoo」における不正アクセスに関する調査の結果について（第四報）
- 5401 日本製鉄｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 (Information Update) Notice Regarding Tender Offer by a Subsidiary for its Own Shares, and Tender by Nippon Steel Corporation
- 5401 日本製鉄｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 （開示事項の経過）当社子会社による自己株式の公開買付け及び当社による応募に関するお知らせ
- 6448 ブラザー工業（ブラザー）｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 Notice Regarding the Status of Share Repurchases
- 6448 ブラザー工業（ブラザー）｜FAIL_INSEN｜🔁自己株式取得 12-04 15:30 自己株式の取得状況に関するお知らせ
- 6914 OPTEX GROUP Company Limited｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 Notice of Acquisition of Shares of AITEC SYSTEM Co., Ltd. (Making It a Wholly Owned Subsidiary)
- 6914 OPTEX GROUP Company Limited｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 株式会社アイテックシステムの株式取得（完全子会社化）に関するお知らせ
- 7181 JAPAN POST INSURANCE Co., Ltd.｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 Notice Concerning the Status of the Acquisition of Treasury Stock
- 7181 JAPAN POST INSURANCE Co., Ltd.｜FAIL_INSEN｜🔁自己株式取得 12-04 15:30 自己株式の取得状況に関するお知らせ（会社法第459条第１項の規定による定款の定めに基づく自己株式の取得）
- 7318 Serendip Holdings Co.,Ltd.｜FAIL_UWAHIGE｜📦特需・大口 12-04 15:30 日本ものづくり事業承継基金1号ファンドによるエイチアップ（株）との資本業務提携について【ファンド第４号案件】
- 8830 住友不動産｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 Corporate Governance Report（December 4, 2026）
- 8830 住友不動産｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 コーポレート・ガバナンスに関する報告書 2026/12/04
- 9006 Keikyu Corporation｜PASS｜📌その他重要開示 12-04 15:30 Notice on the Acquisition Status of Treasury Shares
- 9006 Keikyu Corporation｜PASS｜🔁自己株式取得 12-04 15:30 自己株式の取得状況に関するお知らせ
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 15:30 Notice of Revision of Full-year Earnings Forecasts
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 15:30 Notice on Determination of Matters Concerning Acquisition of Treasury Shares
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 15:30 FY2026 2nd Quarter Financial Results Supplementary Materials
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 15:30 2026年度第２四半期（中間期）決算補足説明資料
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 15:30 Consolidated Financial Results for the Six Months Ended September 30, 2026
- 9008 Keio Corporation｜PASS｜📊決算発表 12-04 15:30 2027年３月期第２四半期（中間期）決算短信〔日本基準〕(連結)
- 9008 Keio Corporation｜PASS｜🔁自己株式取得 12-04 15:30 自己株式取得に係る事項の決定に関するお知らせ（会社法第165条第２項の規定による定款の定めに基づく自己株式の取得）
- 9008 Keio Corporation｜PASS｜📌その他重要開示 12-04 15:30 通期業績予想の修正に関するお知らせ
- 9302 三井倉庫ホールディングス｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 [Updated]Consolidated Financial Results for the Six Months Ended September 30, 2026 (Under Japanese GAAP)
- 9678 Kanamoto Co., Ltd.｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 [Summary] Fiscal Year Ended October 31, 2026 Financial Statements Bulletin (Japan GAAP)
- 9678 Kanamoto Co., Ltd.｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 Notification Concerning Upward Revisions to the Numerical Targets of the Medium-Term Management Plan “Progress 65”
- 9678 Kanamoto Co., Ltd.｜FAIL_INSEN｜📢上方修正 12-04 15:30 中期経営計画「Progress 65」の数値目標の上方修正に関するお知らせ
- 9678 Kanamoto Co., Ltd.｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 Notice Regarding Revision of Dividend Forecast (Increased Dividend)
- 9678 Kanamoto Co., Ltd.｜FAIL_INSEN｜📌その他重要開示 12-04 15:30 配当予想の修正(増配)に関するお知らせ
- 9678 Kanamoto Co., Ltd.｜FAIL_INSEN｜📊決算発表 12-04 15:30 2026年10月期　決算短信〔日本基準〕（連結）
- 9045 Keihan Holdings Co., Ltd.｜PASS｜📌その他重要開示 12-04 15:19 コーポレート・ガバナンスに関する報告書 2026/12/04
- 7988 Nifco Inc.｜FAIL_INSEN｜📌その他重要開示 12-04 15:10 Notice Concerning Completion of Payment for Disposal of Treasury Stock through the Employee Stock Ownership Association, and Partial Forfeiture
- 7988 Nifco Inc.｜FAIL_INSEN｜📌その他重要開示 12-04 15:10 従業員持株会を通じた株式付与のための自己株式の処分の払込完了及び一部失権に関するお知らせ

## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&page=1〜34（12/03 20:00〜12/04 の掲載分を突合・同一見出しの重複は除外）・フォールバックなし・①-9へ引き渡し 4件
- 📌 1801 大成建｜12-04 14:00｜Notice Regarding the Status of Share Repurchase
- 🔁 1801 大成建｜12-04 14:00｜自己株式の取得状況に関するお知らせ
- 📌 2267 ヤクルト｜12-04 14:45｜Corporate Governance Report
- 📌 2267 ヤクルト｜12-04 14:12｜コーポレート・ガバナンスに関する報告書 2026/12/04
- 📌 262A インターメス｜12-04 15:30｜November 2026 Monthly Domestic Sales Summary for fiscal year Jan. 1, 2026 through Dec. 31, 2026 (% YoY)
- 📌 262A インターメス｜12-04 15:30｜2026年11月度(2026年12月期)国内月次売上速報
- 📌 2702 マクドナルド｜12-04 15:30｜月次IRニュース
- 👥 3556 リネットＪ｜12-04 15:30｜第三者割当による新株式、第26回新株予約権および第27回新株予約権の発行に係る払込の完了ならびに主要株主の異動に関するお知らせ
- 📌 3556 リネットＪ｜12-04 12:30｜第三者割当に係る株式譲渡報告確約書（新株式）
- 📌 3769 ＧＭＯ－ＰＧ｜12-04 16:00｜GMOペイメントゲートウェイ、CDP2026「気候変動」分野で最高評価の「Aリスト」企業に2年連続選定
- 📌 3994 マネフォ｜12-04 15:30｜Notice Regarding Expected Recording of Sales of Operational Investment Securities at Consolidated Subsidiary Fund
- 📌 3994 マネフォ｜12-04 15:30｜当社子会社ファンドにおける営業投資有価証券売上高の計上見込みに関するお知らせ
- 📌 4011 ヘッドウォ｜12-04 17:00｜[Delayed]Financial Supplementary Materials for the Third Quarter of FY2026
- 📌 4011 ヘッドウォ｜12-04 17:00｜[Delayed]Consolidated Financial Results for the Third Quarter of the Fiscal Year Ending December 31, 2026
- 📌 4071 ＰＡコンサル｜12-04 16:00｜独立役員届出書
- 📦 4258 網屋｜12-04 15:30｜（開示事項の経過）サイバーソリューションズ株式会社との資本業務提携の進捗、並びに同社株式の買集め行為に該当する株式取得に関するお知らせ
- 📌 4272 日化薬｜12-04 10:00｜Notice regarding Acquisition of Treasury Stock Results
- 🔁 4272 日化薬｜12-04 10:00｜自己株式の取得状況に関するお知らせ
- 📌 428A サイプレス｜12-04 15:30｜（取消）「支配株主等に関する事項について」の取消について
- 📌 428A サイプレス｜12-04 12:00｜2027年8月期11月度売上速報についてのお知らせ
- 📌 4293 セプテニＨＤ｜12-04 17:00｜株式会社シェアードリサーチによるアナリストレポート公開のお知らせ
- 📌 436A サイバＳＯＬ｜12-04 15:30｜2027年4月期第2四半期決算説明資料
- 📊 436A サイバＳＯＬ｜12-04 15:30｜2027年４月期 第２四半期（中間期）決算短信〔ＩＦＲＳ〕(非連結)
- 📌 436A サイバＳＯＬ｜12-04 15:30｜主要株主及び主要株主である筆頭株主、支配株主（親会社を除く。）の異動並びに政令で定める買集め行為に関するお知らせ
- 📦 436A サイバＳＯＬ｜12-04 15:30｜（開示事項の経過）株式会社網屋との資本業務提携の進捗、並びに株式の売出しに関するお知らせ
- 📌 4743 ＩＴＦＯＲ｜12-04 11:30｜SESSAパートナーズによるアナリストレポート発行のお知らせ（2027年3月期第2四半期）
- 📌 4765 ＳＢＩＧＡＭ｜12-04 17:00｜Monthly Disclosure of Assets Under Management (End of November 2026)
- 📌 4765 ＳＢＩＧＡＭ｜12-04 17:00｜運用資産残高の月次開示（2026年11月末）
- 📌 4911 資生堂｜12-04 15:30｜Notice Regarding the End of Production at the Shanghai Factory of Chinese Subsidiary Shiseido Cosmetics Manufacturing Co., Ltd.
- 📌 4911 資生堂｜12-04 15:30｜中国子会社 資生堂化粧品製造有限公司 上海工場の生産終了に関するお知らせ
- 📌 5033 ヌーラボ｜12-04 15:30｜当社サービス「Cacoo」における不正アクセスに関する調査の結果について（第四報）
- 📌 5256 フュージック｜12-04 11:00｜個人投資家向けIRイベント「ログミーIR Meet 2026冬」への出展に関するお知らせ
- 📌 5401 日本製鉄｜12-04 15:30｜(Information Update) Notice Regarding Tender Offer by a Subsidiary for its Own Shares, and Tender by Nippon Steel Corporation
- 📌 5401 日本製鉄｜12-04 15:30｜（開示事項の経過）当社子会社による自己株式の公開買付け及び当社による応募に関するお知らせ
- 📌 6448 ブラザー｜12-04 15:30｜Notice Regarding the Status of Share Repurchases
- 🔁 6448 ブラザー｜12-04 15:30｜自己株式の取得状況に関するお知らせ
- 📌 6533 オーケストラ｜12-04 18:45｜スポンサードリサーチレポート公開のお知らせ（2026年12月期 第3四半期決算フォローアップ）
- 📌 6914 オプテクスＧ｜12-04 15:30｜Notice of Acquisition of Shares of AITEC SYSTEM Co., Ltd. (Making It a Wholly Owned Subsidiary)
- 📌 6914 オプテクスＧ｜12-04 15:30｜株式会社アイテックシステムの株式取得（完全子会社化）に関するお知らせ
- 📌 6918 アバール｜12-04 12:00｜法定事後開示書類（株式交換）（株式会社テクノマセマティカル）
- 📌 7181 かんぽ生命｜12-04 15:30｜Notice Concerning the Status of the Acquisition of Treasury Stock
- 🔁 7181 かんぽ生命｜12-04 15:30｜自己株式の取得状況に関するお知らせ（会社法第459条第１項の規定による定款の定めに基づく自己株式の取得）
- 📦 7318 セレンＨＤ｜12-04 15:30｜日本ものづくり事業承継基金1号ファンドによるエイチアップ（株）との資本業務提携について【ファンド第４号案件】
- 📌 7988 ニフコ｜12-04 15:10｜Notice Concerning Completion of Payment for Disposal of Treasury Stock through the Employee Stock Ownership Association, and Partial Forfeiture
- 📌 7988 ニフコ｜12-04 15:10｜従業員持株会を通じた株式付与のための自己株式の処分の払込完了及び一部失権に関するお知らせ
- 📌 8032 紙パル商｜12-04 13:00｜[Updated] Consolidated Financial Results for the Six Months Ended September 30, 2026 [Under Japanese GAAP]
- 📌 8601 大和｜12-04 16:00｜「サンタチャリティプログラム」10周年～役職員等の募金、今年度は過去最高の1,400万円超～
- 📌 8830 住友不｜12-04 15:30｜Corporate Governance Report（December 4, 2026）
- 📌 8830 住友不｜12-04 15:30｜コーポレート・ガバナンスに関する報告書 2026/12/04
- 📌 8919 カチタス｜12-04 16:00｜Announcement of Results of Tender Offer Bid for Shares in Toubujyuhan Co., Ltd.  (Securities Code: 3297) and Change in Subsidiary
- 📌 8919 カチタス｜12-04 16:00｜株式会社東武住販（証券コード：3297）の株式に対する公開買付けの結果及び子会社の異動に関するお知らせ
- 📌 9006 京急｜12-04 15:30｜Notice on the Acquisition Status of Treasury Shares
- 🔁 9006 京急｜12-04 15:30｜自己株式の取得状況に関するお知らせ
- 📌 9008 京王｜12-04 17:00｜Notice Concerning Disposal of Treasury Shares in Connection with the Continuation of the Share-based Compensation Program
- 📌 9008 京王｜12-04 17:00｜Notice Concerning Determination of Matters Related to Share Acquisition Under the Share-based Compensation Program
- 📌 9008 京王｜12-04 17:00｜株式報酬制度における株式取得に係る事項の決定に関するお知らせ
- 📌 9008 京王｜12-04 17:00｜株式報酬制度の継続に伴う自己株式の処分に関するお知らせ
- 📌 9008 京王｜12-04 15:30｜Notice of Revision of Full-year Earnings Forecasts
- 📌 9008 京王｜12-04 15:30｜Notice on Determination of Matters Concerning Acquisition of Treasury Shares
- 📌 9008 京王｜12-04 15:30｜FY2026 2nd Quarter Financial Results Supplementary Materials
- 📌 9008 京王｜12-04 15:30｜2026年度第２四半期（中間期）決算補足説明資料
- 📌 9008 京王｜12-04 15:30｜Consolidated Financial Results for the Six Months Ended September 30, 2026
- 📊 9008 京王｜12-04 15:30｜2027年３月期第２四半期（中間期）決算短信〔日本基準〕(連結)
- 🔁 9008 京王｜12-04 15:30｜自己株式取得に係る事項の決定に関するお知らせ（会社法第165条第２項の規定による定款の定めに基づく自己株式の取得）
- 📌 9008 京王｜12-04 15:30｜通期業績予想の修正に関するお知らせ
- 📌 9045 京阪ＨＤ｜12-04 15:19｜コーポレート・ガバナンスに関する報告書 2026/12/04
- 📌 9302 三井倉ＨＤ｜12-04 15:30｜[Updated]Consolidated Financial Results for the Six Months Ended September 30, 2026 (Under Japanese GAAP)
- 🔁 9401 ＴＢＳＨＤ｜12-04 11:00｜自己株式立会外買付取引（ToSTNeT-3）による自己株式の取得結果に関するお知らせ
- 📌 9401 ＴＢＳＨＤ｜12-04 11:00｜Notice Concerning Results of Acquisition of Treasury Shares Through Off-Auction Treasury Shares Repurchase Trading System (ToSTNeT-3)
- 📌 9627 アインＨＤ｜12-04 11:00｜アイングループ省エネ・節電の取り組みについて
- 📌 9678 カナモト｜12-04 15:30｜[Summary] Fiscal Year Ended October 31, 2026 Financial Statements Bulletin (Japan GAAP)
- 📌 9678 カナモト｜12-04 15:30｜Notification Concerning Upward Revisions to the Numerical Targets of the Medium-Term Management Plan “Progress 65”
- 📢 9678 カナモト｜12-04 15:30｜中期経営計画「Progress 65」の数値目標の上方修正に関するお知らせ
- 📌 9678 カナモト｜12-04 15:30｜Notice Regarding Revision of Dividend Forecast (Increased Dividend)
- 📌 9678 カナモト｜12-04 15:30｜配当予想の修正(増配)に関するお知らせ
- 📊 9678 カナモト｜12-04 15:30｜2026年10月期　決算短信〔日本基準〕（連結）
- 📌 9936 王将フード｜12-04 10:00｜「創業祭」開催のお知らせ

## 総当りゲート
### 5手法（164）
- PASS（18）: 3038 3091 3097 3556 4743 4768 4967 6238 6412 7157 9008 9037 9048 9065 9303 9434 9468 9627
- PASS_DOJI（1）: 2685
- FAIL_UWAHIGE（24）: 1721 1951 2726 3205 3349 3798 4053 4377 4434 4503 4746 5537 6071 6418 6750 7184 7261 7678 7747 7821 8032 8919 8923 9107
- FAIL_INSEN（121）: 135A 1435 146A 147A 1662 1663 167A 1911 1926 1960 1968 1979 1980 212A 2331 262A 2975 3116 3131 3186 3498 3675 3769 3915 3932 3964 3994 4008 4028 4042 4043 4061 4095 4180 4188 4206 421A 4249 4258 4272 4286 4293 4633 4634 4755 4771 4776 4975 5019 5021 5186 5201 5246 5444 5463 558A 5602 5703 5741 5821 6016 6080 6141 6167 6264 6277 6379 6387 6432 6436 6448 6454 6473 6474 6588 6724 6741 6758 6804 6845 6850 6862 6914 6943 6952 6969 6998 7004 7173 7366 7389 7409 7480 7637 8133 8151 8154 8336 8343 8346 8359 8386 8388 8393 8399 8508 8600 8616 8704 8966 9166 9204 9301 9302 9308 9336 9554 9556 9722 9960 9962
### スキャン（99）
- PASS（31）: 2229 2267 2587 2670 2695 2702 2801 2809 2810 2875 3028 3048 3197 4568 7267 7516 7550 7581 7832 8113 8282 9021 9042 9064 9143 9202 9432 9531 9602 9861 9948
- FAIL_UWAHIGE（18）: 1605 1878 2269 3087 4307 4452 4502 4684 4689 4911 4927 8276 8766 9201 9503 9532 9843 9983
- FAIL_INSEN（50）: 1961 1982 255A 2760 2802 2914 3099 3407 4005 4022 4062 4063 408A 4182 4368 4478 4704 4716 5208 5367 5384 5401 5801 6146 6227 6367 6501 6505 6613 6643 6723 6752 6762 6779 6834 6857 6918 6963 6965 6971 6981 6988 7433 7630 7735 8035 8159 8309 9616 9984
### グランビル（172）
- PASS（50）: 1928 2001 2206 2264 2384 2432 2502 2664 2730 3182 3371 3377 3391 3399 3547 3661 3673 3858 417A 4373 4432 4507 4540 4543 4674 4686 5033 5036 5461 6099 6947 7504 7649 8056 8173 8803 9003 9006 9007 9025 9045 9075 9404 9605 9621 9735 9823 9869 9936 9956
- FAIL_UWAHIGE（33）: 141A 1925 2326 2488 2492 2602 3077 3565 3697 3762 3765 3850 3968 4396 446A 4523 4849 4884 4937 5256 5930 6072 6482 6744 7083 7419 7947 8425 8934 9418 9513 9882 9889
- FAIL_INSEN（89）: 153A 1938 2429 2489 3002 3042 3231 3252 336A 3401 3402 3491 3496 3569 3696 3753 3763 3845 3851 3909 4025 4040 4052 4091 4192 4204 4228 4240 428A 4343 436A 4398 4431 4443 4475 4498 4528 4554 456A 4611 4616 4667 4765 4933 4994 5027 5133 5252 5411 5423 5599 6013 6138 6196 6317 6533 6570 6574 6638 6676 6742 6745 6877 6904 6958 7181 7213 7239 7360 7537 7609 7713 7826 7970 7988 8016 8050 8070 8410 8551 8795 8801 8804 9104 9279 9401 9551 9678 9824
### 変化点（21）
- FAIL_UWAHIGE（1）: 7318
- FAIL_INSEN（20）: 265A 286A 3923 3989 3993 4011 4071 4165 4488 4493 5136 5590 5803 593A 6136 6284 6597 6866 8697 9218
### 常駐観測（36）
- PASS（4）: 4661 7203 8951 9020
- FAIL_UWAHIGE（3）: 4519 8267 9433
- FAIL_INSEN（29）: 1801 1812 3289 3382 5020 5713 5802 6301 6594 6920 7011 7012 7013 7182 7201 7741 8031 8058 8306 8316 8411 8591 8601 8604 8802 8830 8952 9501 9603
- 除籍（30暦日超）: 3002 グンゼ（first_seen 2026-11-02） — SBIグループ登録解除候補

## 機械詳細
- 候補収集: 指名95銘柄（新規23・再指名72）・未マージPR由来0（直近24hの未マージブランチ1本に当夜 scored_at の候補なし）・熟成トリガー0・スキャン {'ai_momentum': 0, 'ai_reversal': 0, 'dm_momentum': 4, 'dm_reversal': 3, 'an_momentum': 1, 'an_reversal': 0, 'sr_momentum': 3, 'sr_reversal': 1}・常駐観測 sr_universe 82銘柄（除籍適用なし）
- 前夜提案のプール外評価 1件: 3002
- スキップ 0件・log 追記1件（2026-12-04 evaluated 492）
- ヘッドライン付与 104件（PASS全件と一致）・業態 未取得のまま 3件
- ヘッドライン抜粋（通知の通過10件）: {'method': 4, 'ai': 3, 'granville': 3}
- kabutan 新規取得: 決算ページ 106件（PASS/PASS_DOJI＋保有）・トップページ 8/50件（打ち切り0）・profile_cache 総数 1200・本夜追加 5・業種埋め戻し 0（試行3件: REIT で業種なし・残り 3）
- gate_history: gate_history/2026-12-04.json を新規作成（verdicts 492件・nominations 95件）
- grades.json 1244銘柄/698KB・業種別PER中央値 28業種・spm 付与 1156件
- pool_bars.json 493銘柄/414KB（1306 含む）
- earnings_calendar.json 1257銘柄/191KB・次回決算日 付与 282件・前年同期発表日 付与 744件
- method_score 保持80件／null412件（{'kenmo_momentum': 16, 'stf_kakuhen': 15, 'choruko_reversal': 27, 'sr_momentum': 3, 'sr_reversal': 1, 'granville_rebound': 2, 'dm_momentum': 4, 'dm_reversal': 3, 'granville_oshime': 5, 'granville_tenkan': 4}）
- earnings_log 総数 511／本夜追記 3／リターン補完 23／日足なしで未補完 279・gyoseki history 退避 0（業績グレード再計算は未実施・キャッシュ値使用・該当は recalc_queue 4件で①-9へ）
- 鮮度ゲート: 鮮度切れ除外 21件・nom_age分布 0-2:166/3-10:209/11+:117・last_seen欠損 0件
- 記録の凍結: verdicts 492件＝評価件数・nominations 95件・業種 付与済み 473／未付与 19
- トレンド文脈: ctx {'レンジ': 200, '不一致': 187, '合致': 67, '判定不能': 38}・PASS のうち ctx 合致 21件・形態が付いた銘柄 291件（SR 常駐単独銘柄は型が無く判定不能）
- 3日ルール: 判定2銘柄・streak≥3 1・streak=2 0・判定不可0
- 開示の分類別件数（プール∪保有に一致）: 📢1/📉0/📊3/🔁7/👥1/🏛0/📦3/📌62
- 熟成由来の候補 0件・権利情報 rights_cache 総数 505・本夜 配当更新0件／優待取得0件（T+1/T+2 に権利落ちなし・保有は90日以内）
- 次回決算日: 付与 282件／未発表 975件・前年同期発表日 付与 744件
- STEP 4.8 週末ブリーフ: 実行（week_open=true）
- master.json の変更行数: +12800/-12229（W=2）
