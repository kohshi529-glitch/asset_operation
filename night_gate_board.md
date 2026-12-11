# 夜間ゲート 2026-12-11
## サマリー
- 評価 445 / PASS 39（PASS_DOJI 7）/ 発注可能提案 21件 / 市場: 弱気（日経 59813.82・前夜 SOX -4.69%）
- 実行モード: 通常（2026-12-11 金 営業日・翌 2026-12-14 月 営業日）/ base_day 2026-12-11 / week_open true（翌営業日が月曜）
- 📆 翌営業日 12/14: なし（T+2 12/15: なし）
- 📑指数: 低減対象 提案1件／PASS1件／プール50件・新規採用 10件（index_flags 2026-10-07 公表分）・次の低減日 01/29 第2回/8（あと32営業日・10営業日超先のため予告なし）
- 業績グレードはキャッシュ値（当夜の 📢📉📊 は recalc_queue で ①-9 へ引き渡し・本夜は再計算なし）。値頃感は PASS/PASS_DOJI を当日終値で再計算
- 全面安の日（PASS 39/445・陰線 FAIL 278）。ゲートは当日足 1 本の判定であり、地合いの影響を強く受ける
## 検証結果
- V1: ✅ proposals 21＝results entry_price 21＝模擬行 21＝通知母数 21
- V2: ✅ PASS+DOJI 39＝提案 21＋除外 14＋常駐観測 4・order_status null 0件
- V3: ✅ code重複 0件
- V4: ✅ 既存 static 変更 0件
- V5: ✅ 変更キー ['earnings_log', 'gyoseki_cache', 'night_gate', 'pipeline']・night_gate 内 ['log', 'pool', 'recalc_queue', 'results']・pipeline.runs ['night_gate']・profile_cache 既存書換 0・gyoseki_cache 変更 3件（next_earnings のみ）
- V6: ✅ 絵文字不整合 0件
- V7: ✅ 必須セクション存在・week_open=true（📅今週のカタリストあり）
- V8: ✅ 模擬行 21行: ｜後ろ空・単元記載・カンマなし
- V9: ✅ 2026-12-11.json 新規作成・一致 True
- V10: ✅ base_day 4箇所 ['2026-12-11']
- V11: ✅ master.json +9327/-9872（W=2 往復一致・.new 経由で差し替え）・上限70,000行以内
- V12: ✅ proposals/模擬行/results の順序一致
- V13: ✅ grades 1271銘柄（和集合 1271）/755KB・20キー True・nx一致 True・業種中央値再計算一致 True・gyf/trp型・pg/psr範囲 True・ix件数一致 True
- V14: ✅ 出所不明・写し違い 0・保持 35件 {'kenmo_momentum': 15, 'stf_kakuhen': 5, 'granville_oshime': 2, 'choruko_reversal': 9, 'ai_reversal': 1, 'dm_reversal': 1, 'granville_tenkan': 2}／null 410件
- V15: ✅ PASS 39件中 39件付与・5キー True・4項目に未取得/取得不可 5件（業績キャッシュのグレード値そのものが「取得不可」のものはグレード欠損の表示）
- V16: ✅ 📊 当夜 5件（追記 5・既存重複除く）・grade_before は再計算前（再計算なし）・history最大 3・earnings_log 523件
- V17: ✅ pool_bars 447銘柄・先読みゼロ・保有2銘柄すべて収録 True・3日ルール判定 2/判定不可 0
- V18: ✅ 鮮度切れ 7件すべて nom_age>10・誤除外0・全件 nom_age 保持
- V19: ✅ verdicts 445＝評価 445・ctx {'レンジ': 231, '合致': 56, '不一致': 95, '不一致（長期下向き）': 62, '判定不能': 1}・nominations 59＝last_seen当夜 59（新規 20）・写し漏れなし
- V20: ✅ 1278銘柄・nx非null 279・hist有 1212・pxd 831・201KB
- V21: ✅ recent_pass 506銘柄・出所あり・保有情報不使用（保有のみ銘柄の混入 0件）
- V22: ✅ PASS_DOJI 7件 規則どおり True（📡・鮮度切れ・材料後出しが先に決まった行は対象外）・⏸位置不適の条件成立/✅誤通過0 True・トラップ True・RS20 付与 445/445・RSタグ整合 True
## 保有アラート
- 保有2銘柄・アラート7件（詳細は通知）
## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 506・日程不明（❓）443・🚨6／📉4／⏰6／📋28（保有情報は使っていない）
- 🚨決算直前 12/14(残1営業日) 3038 Kobe Bussan Co., Ltd.｜最後の提案 12/10（reversal 2799・✅即時可）｜当夜 FAIL_INSEN
- 🚨決算直前 12/11(残0営業日) 446A Northsand, Inc.｜最後の提案 12/10（oshime 2596.4・⏳待機: 到達まで乖離-18.0%）｜当夜 FAIL_INSEN
- 🚨決算直前 12/11(残0営業日) 9556 INTLOOP, Inc.｜最後の提案 12/10（momentum 1779・⏸位置不適(52週 12.8%)）｜当夜 FAIL_INSEN
- 🚨決算直前 12/14(残1営業日) 9166 GENDA Inc.｜最後の提案 12/08（reversal 589・✅即時可）｜当夜 FAIL_INSEN
- 🚨決算直前 12/11(残0営業日) 456A Human Made Inc.｜最後の提案 12/02（oshime 1969・✅即時可）｜当夜 FAIL_UWAHIGE
- 🚨決算直前 12/11(残0営業日) 6336 石井表記｜最後の提案 11/17（reversal 1164・✅即時可）｜当夜 評価外
- 📉決算反応日 12/11 9627 Ain Holdings Inc.｜最後の提案 12/11（reversal 5630・✅即時可）｜当夜 PASS
- 📉決算反応日 12/11 1928 積水ハウス｜最後の提案 12/04（momentum 3389・⏸位置不適(25MA下 -3.52%／52週 30.0%)）｜当夜 FAIL_INSEN
- 📉決算反応日 12/11 2695 くら寿司｜最後の提案 12/04（reversal 1697・✅即時可）｜当夜 FAIL_INSEN
- 📉決算反応日 12/11 3491 ＧＡ　ｔｅｃｈｎｏｌｏｇｉｅｓ（ＧＡテクノ）｜最後の提案 11/27（momentum 1471・⏸位置不適(52週 27.4%)）｜当夜 評価外
- ⏰決算 12/15(残2営業日) 4431 Smaregi, Inc.｜最後の提案 12/09（reversal 3165・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/15(残2営業日) 9279 GIFT HOLDINGS INC.｜最後の提案 12/09（momentum 2430・⏸位置不適(25MA下 -3.53%)）｜当夜 FAIL_INSEN
- ⏰決算 12/15(残2営業日) 212A FIT EASY Inc.｜最後の提案 12/08（momentum 2868・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/15(残2営業日) 5136 tripla Co.,Ltd.｜最後の提案 12/08（momentum 2702・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/15(残2営業日) 3565 Ascentech KK｜最後の提案 11/24（reversal 425・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/16(残3営業日) 8975 Ichigo Office REIT Investment Corporation｜最後の提案 11/16（reversal 88800・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/12(残19営業日) 3349 COSMOS Pharmaceutical Corporation｜最後の提案 12/11（reversal 5805・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/13(残20営業日) 3377 BIKE-O & Co., Ltd.｜最後の提案 12/11（reversal 434・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/08(残18営業日) 3391 Tsuruha Holdings Inc.｜最後の提案 12/11（reversal 2520・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/07(残17営業日) 7649 Sugi Holdings Co.,Ltd.｜最後の提案 12/11（momentum 1367・⏸位置不適(25MA下 -0.85%／52週 21.1%)）｜当夜 PASS
- 📋カルテ窓 01/13(残20営業日) 3048 Bic Camera Inc.｜最後の提案 12/10（reversal 1738.5・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 12/25(残10営業日) 3086 J.フロント リテイリング｜最後の提案 12/10（reversal 3178・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/05(残15営業日) 3186 Nextage Co., Ltd.｜最後の提案 12/10（reversal 2453・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/07(残17営業日) 428A Cypress Holdings Co., Ltd.｜最後の提案 12/10（reversal 1419・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残20営業日) 4343 AEON Fantasy Co.,LTD.｜最後の提案 12/10（oshime 3045.1・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/25(残10営業日) 7545 Nishimatsuya Chain Co., Ltd.｜最後の提案 12/10（reversal 1774・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/12(残19営業日) 8194 ライフコーポレーション｜最後の提案 12/10（reversal 2750・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 12/25(残10営業日) 8233 Takashimaya Company, Limited｜最後の提案 12/10（reversal 2114・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残20営業日) 6136 OSG CORP｜最後の提案 12/09（changepoint 3262・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残20営業日) 7581 サイゼリヤ｜最後の提案 12/09（reversal 8430・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/12(残19営業日) 7713 Sigma Koki Co., Ltd.｜最後の提案 12/09（reversal 2762・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 12/25(残10営業日) 6264 Marumae Co., Ltd.｜最後の提案 12/08（momentum 1463・⏸位置不適(52週 23.5%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残20営業日) 6432 Takeuchi Mfg.Co., Ltd.｜最後の提案 12/08（reversal 7040・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/06(残16営業日) 2670 エービーシー・マート｜最後の提案 12/07（momentum 3274・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 12/28(残11営業日) 2685 AND ST HD Co.Ltd.｜最後の提案 12/07（momentum 2918・⏳確認足待ち）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/12(残19営業日) 2726 PAL GROUP Holdings Co., Ltd.｜最後の提案 12/07（reversal 1414・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残20営業日) 7360 ONDECK Co., Ltd.｜最後の提案 12/07（reversal 862・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/25(残10営業日) 7630 壱番屋｜最後の提案 12/07（momentum 1242・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/12(残19営業日) 7516 コーナン商事｜最後の提案 12/04（reversal 4900・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/07(残17営業日) 9948 アークス｜最後の提案 12/04（momentum 3705・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残20営業日) 5246 ＥＬＥＭＥＮＴＳ｜最後の提案 12/03（momentum 894・⏸位置不適(25MA下 -0.37%)）｜当夜 評価外
- 📋カルテ窓 01/13(残20営業日) 6505 東洋電機製造｜最後の提案 11/27（reversal 3100・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/07(残17営業日) 8016 オンワード HD｜最後の提案 11/19（momentum 792・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/06(残16営業日) 3612 WORLD CO.,LTD.｜最後の提案 11/16（reversal 1522・✅即時可）｜当夜 評価外
## 📅今週のカタリスト
- 対象期間: 12/14(月)〜12/18(金)（候補＝今夜の PASS/PASS_DOJI 銘柄と catalyst_schedule のイベントのみ）
- (a) 今週のカタリスト日程:
  - 12/14(月) 日本総険(5840) 福証Q-Board上場予定
  - 12/15(火) FOLIO HD(677A)・パイフォトニクス(680A)・Berry(681A) 購入申込期限 12/15
  - 12/15(火) スマートニュース(676A)東証グロース・WHI Holdings(679A)東証プライム 上場予定
  - 12/16(水) IGHD(686A)・コネクティ(688A)・GROWTH VERSE(710A)・コスモルート(687A) 購入申込期限 12/16
  - 12/17(木) FOLIO HD(677A)東証グロース・パイフォトニクス(680A)名証ネクスト 上場予定
  - 12/17(木) ユニテックフーズ(711A)・ヒューマンアジャスト(249A) 購入申込期限 12/17
  - 12/18(金) Berry(681A) 東証グロース上場予定
  - 12/18(金) IGホールディングス(686A)東証スタンダード・コネクティ(688A)/GROWTH VERSE(710A)東証グロース 上場予定
- (b) 今週の市場イベント（日付計算）: 12/18(金): 日銀結果（後場から）
- (b) 市場イベント（検索スニペット）: 日銀金融政策決定会合 12/17〜18（結果 12/18・スニペット出典 三井住友DSアセット「2026年12月の注目イベント」）。日銀短観の日付は検索では未確認（推定しない）
- (c) 週末材料: 該当なし（金曜夜の実行で週末は未経過。週明けの材料は月曜夜の実行で拾う）
- (d) theme_watch / changepoint_watch のシグナル点灯: 🔔 4375 Safie Inc.（theme 内製化圧力残存SaaS）／🔔🔔 4441 Tobila Systems Inc.（changepoint・-9.09pt）／🔔🔔 593A Tier IV, Inc.（changepoint・-5.76pt）／🔔🔔 5136 tripla Co., Ltd.（changepoint・0.47pt）／🔔 8084 Ryoden Corporation（changepoint・0.74pt）／🔔 4375 Safie Inc.（changepoint・0.34pt）
- カタリストは日程であって売買理由ではない。跨ぐか手仕舞うかは事前に決める（教訓⑲）
## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-12-10 の提案 71件 → 約定 39・不約定 32・判定不能 0（判定日 12/11）
- 4249 momentum 注文2823 → 不約定（始値2,781・高値2,794・安値2,746）
- 6570 momentum 注文3730 → 不約定（始値3,590・高値3,645・安値3,450）
- 8704 momentum 注文1203 → 不約定（始値1,168・高値1,180・安値1,150）
- 421A momentum 注文3435 → 不約定（始値3,250・高値3,370・安値3,215）
- 135A momentum 注文3255 → 不約定（始値3,085・高値3,200・安値3,060）
- 4286 momentum 注文1871 → 約定 1871・終値 1,869（-0.11%）
- 5537 momentum 注文3165 → 不約定（始値3,050・高値3,100・安値2,990）
- 6418 momentum 注文1615 → 約定 1615・終値 1,566（-3.03%）
- 6071 momentum 注文867 → 約定 867・終値 861（-0.69%）
- 9556 momentum 注文1779 → 不約定（始値1,658・高値1,658・安値1,437）
- 7685 reversal 注文2096 → 約定 2041.0・終値 1,979（-3.04%）
- 3498 reversal 注文6200 → 約定 6100.0・終値 5,940（-2.62%）
- 3186 reversal 注文2453 → 約定 2403.0・終値 2,410（+0.29%）
- 7545 reversal 注文1774 → 約定 1764.0・終値 1,769（+0.28%）
- 2782 reversal 注文3710 → 約定 3675.0・終値 3,675（+0.00%）
- 4784 reversal 注文331 → 約定 326.0・終値 313（-3.99%）
- 3769 reversal 注文7826 → 約定 7623.0・終値 7,211（-5.40%）
- 8233 reversal 注文2114 → 約定 2074.0・終値 2,081（+0.34%）
- 6080 oshime 注文4292 → 約定 4265.0・終値 4,230（-0.82%）
- 9024 reversal 注文3578 → 約定 3508.0・終値 3,548（+1.14%）
- 3038 reversal 注文2799 → 約定 2799・終値 2,812（+0.45%）
- 6460 reversal 注文3382 → 約定 3312.0・終値 3,274（-1.15%）
- 7821 reversal 注文1985 → 約定 1961.0・終値 1,942（-0.97%）
- 8698 reversal 注文550 → 約定 533.0・終値 518（-2.81%）
- 4180 momentum 注文1353 → 不約定（始値1,300・高値1,301・安値1,233）
- 3994 momentum 注文6270 → 不約定（始値5,923・高値5,969・安値5,801）
- 3091 momentum 注文2976 → 不約定（始値2,944・高値2,965・安値2,870）
- 1980 momentum 注文3630 → 不約定（始値3,460・高値3,600・安値3,460）
- 7747 momentum 注文4215 → 不約定（始値4,098・高値4,157・安値4,043）
- 6367 momentum 注文24025 → 不約定（始値23,475・高値23,800・安値23,285）
- 6501 reversal 注文5593 → 約定 5371.0・終値 5,306（-1.21%）
- 4307 momentum 注文7520 → 不約定（始値7,290・高値7,420・安値7,114）
- 7832 momentum 注文7321 → 不約定（始値7,099・高値7,227・安値7,025）
- 9201 momentum 注文3568 → 約定 3568・終値 3,569（+0.03%）
- 4661 reversal 注文3746 → 約定 3694.0・終値 3,653（-1.11%）
- 9202 reversal 注文3340 → 約定 3340・終値 3,399（+1.77%）
- 4680 momentum 注文1596 → 不約定（始値1,574・高値1,584・安値1,503）
- 1878 momentum 注文3410 → 不約定（始値3,376・高値3,396・安値3,306）
- 2801 momentum 注文1784 → 約定 1784・終値 1,764（-1.12%）
- 9532 momentum 注文6174 → 不約定（始値6,070・高値6,154・安値6,042）
- 8276 momentum 注文2633 → 約定 2633・終値 2,616（-0.65%）
- 9042 momentum 注文5068 → 約定 5068・終値 5,016（-1.03%）
- 3099 reversal 注文1861.5 → 約定 1813.0・終値 1,774（-2.18%）
- 3048 reversal 注文1738.5 → 約定 1720.0・終値 1,726（+0.32%）
- 2267 momentum 注文2859.5 → 約定 2859.5・終値 2,850（-0.33%）
- 3086 reversal 注文3178 → 約定 3108.0・終値 3,061（-1.51%）
- 8194 reversal 注文2750 → 約定 2750・終値 2,755（+0.18%）
- 4587 momentum 注文870 → 不約定（始値839・高値844・安値823）
- 8012 momentum 注文1250.5 → 不約定（始値1,200・高値1,215・安値1,196）
- 8697 momentum 注文2294.5 → 不約定（始値2,230・高値2,246・安値2,191）
- 2429 momentum 注文3030 → 不約定（始値2,975・高値3,010・安値2,954）
- 1820 momentum 注文5770 → 約定 5770・終値 5,774（+0.07%）
- 9003 momentum 注文2576.5 → 約定 2576.5・終値 2,560（-0.62%）
- 4204 momentum 注文2699 → 不約定（始値2,651・高値2,689・安値2,651）
- 7181 momentum 注文1822.5 → 不約定（始値1,782・高値1,806・安値1,756）
- 3053 oshime 注文222.2 → 約定 222.2・終値 219（-1.44%）
- 446A oshime 注文2596.4 → 不約定（始値3,115・高値3,160・安値2,887）
- 4919 oshime 注文3698.4 → 不約定（始値3,755・高値3,785・安値3,715）
- 8410 oshime 注文350.1 → 約定 347.70001220703125・終値 344（-1.09%）
- 3661 oshime 注文929 → 不約定（始値950・高値959・安値930）
- 4343 oshime 注文3045.1 → 不約定（始値3,290・高値3,330・安値3,220）
- 6196 oshime 注文1792.2 → 不約定（始値1,903・高値1,919・安値1,890）
- 3697 oshime 注文1143 → 不約定（始値1,224・高値1,230・安値1,154）
- 8153 oshime 注文4786.6 → 約定 4786.6・終値 4,750（-0.76%）
- 3753 momentum 注文227 → 不約定（始値206・高値209・安値200）
- 428A reversal 注文1419 → 約定 1405.0・終値 1,397（-0.57%）
- 6904 reversal 注文622 → 約定 612.0・終値 600（-1.96%）
- 4849 reversal 注文1638 → 約定 1638・終値 1,594（-2.69%）
- 3845 momentum 注文294 → 不約定（始値285・高値285・安値267）
- 4240 reversal 注文468 → 約定 452.0・終値 457（+1.11%）
- 593A changepoint 注文1796 → 約定 1720.0・終値 1,625（-5.52%）
## 模擬テンプレ
```
# base_day 2026-12-11 ／ 提案21件
# 使い方: 参戦する0〜3銘柄の行だけをコピーし、｜の後ろに参戦理由を書いてポジション株PJへ送る。
# 選ばなかった行は送らなくてよい（全行に理由を書く必要はない）。見送りは末尾の1行で足りる。
# 特定銘柄を理由つきで見送る場合のみ『模擬 見送り {code} ｜{理由}』を送る。
模擬 7678 kenmo_momentum 逆指値4640 SL4356.9 単元100 🎯 ｜
模擬 5741 choruko_reversal 指値1607 SL1550 単元100 ｜
模擬 9627 choruko_reversal 指値5630 SL5090 単元100 ｜
模擬 3349 choruko_reversal 指値5805 SL5649 単元100 ｜
模擬 7157 choruko_reversal 指値1147 SL1120 単元100 ｜
模擬 6969 stf_kakuhen 逆指値976 SL918 単元100 ｜
模擬 3205 stf_kakuhen 逆指値735 SL690 単元100 ｜
模擬 3932 stf_kakuhen 逆指値1586 SL1489.9 単元100 ｜
模擬 9984 ai_reversal 指値3318 SL2981.5 単元100 ｜
模擬 9201 sr_momentum 逆指値3579 SL3359.6 単元100 ｜
模擬 9020 sr_reversal 指値4026 SL3868 単元100 ｜
模擬 9202 sr_reversal 指値3399 SL3197 単元100 ｜
模擬 9602 dm_momentum 逆指値1896 SL1781.3 単元100 ｜
模擬 3391 dm_reversal 指値2520 SL2380 単元100 ｜
模擬 3003 dm_reversal 指値1949.5 SL1905 単元100 ｜
模擬 8113 dm_reversal 指値1077.5 SL1058.5 単元100 ｜
模擬 3231 granville_tenkan 逆指値891 SL836.6 単元100 ｜
模擬 8801 granville_tenkan 逆指値1556.5 SL1462.2 単元100 ｜
模擬 7649 granville_tenkan 逆指値1367 SL1284 単元100 ｜
模擬 3377 granville_rebound 指値434 SL424 単元100 ｜
模擬 4368 changepoint🔔 指値2755 SL2679 単元100 🔒 ｜
模擬 見送り ｜
```
## PASS内訳
- PASS 39件 = 提案 21件（✅即時可15／⏳待機・確認足待ち1／⏸位置不適4／⏸トラップ疑い1） + 常駐観測（提案なし）4件 + 除外 14件（型不一致5（うち十字線4）/材料後出し2/鮮度切れ7/その他0）
- 除外 8386 The Hyakujushi Bank, Ltd.: ⛔型不一致(十字線: トウバ)
- 除外 2782 Seria Co., Ltd.: ⛔型不一致(十字線: トウバ)
- 除外 4755 Rakuten Group, Inc.: ⛔提案なし(材料後出し)
- 除外 6857 アドバンテスト: ⛔提案なし(材料後出し)
- 除外 4417 Global Security Experts Inc.: ⛔型不一致(既に支持帯以下)
- 除外 436A CyberSolutions, Inc.: ⛔型不一致(十字線: トウバ)
- 除外 7083 AHC Group Inc: ⛔型不一致(十字線: トウバ)
- 鮮度切れ: 6752(nom_age 13)、6971(nom_age 16)、6643(nom_age 16)、9404(nom_age 19)、9605(nom_age 16)、5599(nom_age 12)、3909(nom_age 17)
- 常駐観測（提案なし）: 8267、8802、3289、7741
## 5手法銘柄
- 4249 MORIROKU COMPANY LTD.｜kenmo_momentum/granville_tenkan/granville_oshime｜🚀確変｜💎割安｜FAIL_INSEN｜2,749｜💰26.7万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 3374 Naigai Tec Corporation｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜1,780｜💰18.2万｜—｜⚠日程不明・📐進捗 上振れ 59.0%
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜1,140｜💰11.5万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 63.9%
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜2,807｜💰28.6万｜—｜⚠日程不明・📐進捗 上振れ 67.5%
- 6570 Kyowa Corporation Co. Ltd.｜kenmo_momentum/granville_rebound｜🚀確変｜🟢値頃｜FAIL_INSEN｜3,545｜💰34.0万｜—｜⚠日程不明・📐進捗 上振れ 28.1%
- 7480 Suzuden Corporation｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜3,555｜💰36.5万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 5136 tripla Co.,Ltd.｜kenmo_momentum/granville_oshime/changepoint🔔/changepoint🔔🔔/changepoint｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜2,525｜💰26.9万｜—｜⏰決算 12/15(残2営業日)・📐進捗 上振れ 64.1%
- 6862 Minato Holdings Inc.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_UWAHIGE｜2,873｜💰29.9万｜—｜⚠日程不明・📐進捗 上振れ 33.9%
- 7637 Hakudo Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜3,290｜💰33.8万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 23.6%
- 4434 Serverworks Co., Ltd.｜kenmo_momentum/granville_oshime｜🚀確変｜⚪妥当｜FAIL_INSEN｜2,977｜💰29.9万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1,340｜💰14.5万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・📋カルテ窓 12/25(残10営業日)・⚡材料後出し
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,154｜💰12.0万｜—｜⚠日程不明・📐進捗 上振れ 44.7%
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3,325｜💰32.9万｜—｜⚠日程不明
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3,115｜💰32.0万｜—｜
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜1,988｜💰20.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・📐進捗 上振れ 34.3%・⚡材料後出し
- 212A FIT EASY Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,850｜💰28.6万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⏰決算 12/15(残2営業日)
- 4286 CL Holdings Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜1,869｜💰17.5万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3,050｜💰31.6万｜—｜⚠日程不明・📐進捗 上振れ 85.9%
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,566｜💰15.7万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 37.3%
- 147A SORACOM,INC.｜kenmo_momentum｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜1,018｜💰10.6万｜—｜⚠日程不明・📐進捗 上振れ 17.7%
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜537｜💰5.4万｜—｜⚠日程不明・📐進捗 遅れ -80.0%
- 6071 IBJ, Inc.｜kenmo_momentum/kenmo_newhigh/stf_kakuhen/granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜861｜💰8.5万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 4377 Ｇ－ワンキャリア｜kenmo_momentum/stf_kakuhen/granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,409｜💰25.6万｜—｜⚠日程不明・📐進捗 上振れ 15.9%
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,529｜💰17.4万｜—｜🚨決算直前 12/11(残0営業日)
- 4771 F&M Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3,060｜💰30.3万｜—｜⚠日程不明・📐進捗 上振れ 68.0%
- 6387 SAMCO, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜5,770｜💰64.7万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 90.5%
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜576｜💰6.0万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 146A Columbia Works Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜2,995｜💰30.5万｜—｜⚠日程不明・📐進捗 遅れ -32.2%
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜841｜💰8.5万｜—｜⚠日程不明
- 4058 Toyokumo, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜2,033｜💰21.5万｜—｜⚠日程不明・📐進捗 上振れ 16.9%
- 558A SQUEEZE Inc.｜kenmo_momentum/kenmo_newhigh｜⚡好調｜🟡やや割高｜FAIL_INSEN｜6,270｜💰65.6万｜—｜⚠日程不明
- 7678 ASAKUMA CO.,LTD.｜kenmo_momentum/kenmo_newhigh/granville_oshime｜⚡好調｜🔴過熱｜PASS｜4,610｜💰46.1万｜逆指値4640(上限4686.4) SL4356.9・乖離0.7%｜⚠日程不明・🎯2手法一致
  > 【業態】愛知中心に「ステーキのあさくま」を店舗展開。テンポスホールディングス子会社。
  > 【いま】終値4,610円・直近5日+2.67%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🔴過熱（0.0/7） — PER118.21倍・PEG4.318・52週98.9% ／ 💰単元46.1万円
  > 【戦略】当日高値超えの逆指値4640円で順張り参戦を検討。上限4686.4円・SL4356.9円目安
- 9554 AViC Co. Ltd.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜1,533｜💰16.0万｜—｜⚠日程不明
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1,093｜💰11.0万｜—｜⚠日程不明・📐進捗 遅れ -48.1%
- 8151 TOYO Corporation｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜1,824｜💰18.7万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 9560 PROGRIT, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜970｜💰9.7万｜—｜
- 4441 Tobila Systems, Inc.｜kenmo_momentum/changepoint🔔🔔/changepoint｜⚡好調｜🔴過熱｜FAIL_INSEN｜1,350｜💰15.2万｜—｜📉決算反応日 12/11
- 3798 ULS Group Incorporated｜kenmo_momentum｜✅順調｜💎割安｜FAIL_INSEN｜499｜💰5.0万｜—｜⚠日程不明・📐進捗 遅れ -12.6%
- 4743 ITFOR Inc.｜kenmo_momentum/changepoint🔔｜✅順調｜💎割安｜FAIL_UWAHIGE｜1,562｜💰15.5万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 遅れ -23.4%
- 4238 Miraial Co., Ltd.｜kenmo_momentum｜—｜－未評価（次回①-9で算定）｜FAIL_UWAHIGE｜1,766｜💰—｜—｜⚠日程不明
- 6943 ＮＫＫスイッチズ｜kenmo_newhigh｜🚀確変｜🟢値頃｜FAIL_INSEN｜6,600｜💰67.7万｜—｜⚠日程不明
- 1960 サンテック｜kenmo_newhigh｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1,759｜💰17.6万｜—｜⚠日程不明・📐進捗 上振れ 62.5%
- 6238 フリュー｜kenmo_newhigh/granville_oshime｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜1,685｜💰17.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 遅れ -10.1%
- 7685 BuySell Technologies Co., Ltd.｜choruko_reversal｜🚀確変｜💎割安｜FAIL_INSEN｜1,979｜💰20.9万｜—｜⚠日程不明
- 8336 Musashino Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜2,207｜💰23.4万｜—｜⚠日程不明
- 9107 Kawasaki Kisen Kaisha, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3,073｜💰32.1万｜—｜⚠日程不明
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜5,940｜💰60.9万｜—｜
- 6474 Nachi-Fujikoshi Corp.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜969｜💰9.8万｜—｜📐進捗 上振れ 57.4%
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜2,410｜💰24.1万｜—｜📋カルテ窓 01/05(残15営業日)
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜747｜💰8.0万｜—｜⚠日程不明
- 4188 三菱ケミカルグループ｜choruko_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜1,022｜💰11.1万｜—｜⚠日程不明・📐進捗 遅れ -55.9%
- 6952 カシオ｜choruko_reversal｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2,128｜💰21.7万｜—｜⚠日程不明・📐進捗 上振れ 18.1%
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調｜⚪妥当｜PASS｜1,607｜💰16.1万｜終値指値1607 SL1550｜⚠日程不明・📐進捗 上振れ 12.4%
  > 【業態】アルミ総合メーカー。圧延板材で国内トップ・世界3位。加工製品向け部材提供も。
  > 【いま】終値1,607円・直近5日-0.43%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】⚪妥当（2.8/7） — PER5.60倍・PEG—・52週2.8% ／ 💰単元16.1万円
  > 【戦略】当日終値1607円の指値で反転を取りにいく。SL1550円（直近5日安値）
- 6914 OPTEX GROUP Company Limited｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜2,870｜💰29.5万｜—｜⚠日程不明・📐進捗 上振れ 16.8%
- 7261 Mazda Motor Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1,002｜💰10.4万｜—｜⚠日程不明
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜PASS_DOJI｜2,330｜💰23.3万｜発注対象外（⛔型不一致(十字線: トウバ)）｜⚠日程不明
  > 【業態】香川地盤の地銀で県内首位。大阪や岡山などに展開。大企業取引が多い。
  > 【いま】終値2,330円・直近5日-5.01%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】💎割安（6.0/7） — PER10.55倍・PEG0.312・52週44.7% ／ 💰単元23.3万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 4061 Denka Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜2,851｜💰28.6万｜—｜⚠日程不明・📐進捗 上振れ 71.4%
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜1,985｜💰21.3万｜—｜⚠日程不明
- 3116 Toyota Boshoku Corp.｜choruko_reversal/sr_universe｜⚡好調｜💎割安｜FAIL_UWAHIGE｜2,056｜💰20.5万｜—｜⚠日程不明・📐進捗 遅れ -36.8%
- 4887 SAWAI GROUP HOLDINGS Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜1,459｜💰15.3万｜—｜⚠日程不明・📐進捗 遅れ -57.3%
- 7004 Kanadevia Corporation｜choruko_reversal｜⚠減速｜💎割安｜FAIL_UWAHIGE｜977｜💰9.9万｜—｜⚠日程不明
- 7545 Nishimatsuya Chain Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜1,769｜💰17.7万｜—｜📋カルテ窓 12/25(残10営業日)・📐進捗 遅れ -10.2%
- 1968 Taihei Dengyo Kaisha, Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2,298｜💰23.1万｜—｜⚠日程不明・📐進捗 上振れ 11.4%
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2,771｜💰28.6万｜—｜⚠日程不明・📐進捗 上振れ 14.5%
- 2782 Seria Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜PASS_DOJI｜3,675｜💰36.8万｜発注対象外（⛔型不一致(十字線: トウバ)）｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・📐進捗 上振れ 20.0%
  > 【業態】100円ショップ大手。中部地方軸に全国展開。POS活用と商品開発に注力。
  > 【いま】終値3,675円・直近5日-9.26%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟢値頃（5.0/7） — PER14.96倍・PEG1.219・52週25.0% ／ 💰単元36.8万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 4633 Sakata Inx Corp.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2,450｜💰25.1万｜—｜⚠日程不明
- 9621 CTI Engineering Co., Ltd.｜choruko_reversal/granville_oshime/granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜3,145｜💰31.4万｜—｜⚠日程不明
- 9037 Hamakyorex Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,624｜💰16.4万｜—｜⚠日程不明
- 4784 GMO internet,Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜313｜💰3.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 16.8%
- 6432 Takeuchi Mfg.Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜6,700｜💰70.4万｜—｜📋カルテ窓 01/13(残20営業日)
- 1911 Sumitomo Forestry Co., Ltd.｜choruko_reversal/granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_INSEN｜1,081｜💰10.9万｜—｜⚠日程不明・📐進捗 上振れ 16.2%
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜7,211｜💰78.5万｜—｜⚠日程不明
- 8233 Takashimaya Company, Limited｜choruko_reversal｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜2,081｜💰20.6万｜—｜📋カルテ窓 12/25(残10営業日)
- 3291 Iida Group Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜1,908｜💰19.3万｜—｜⚠日程不明・📐進捗 上振れ 15.2%
- 8923 Tosei Corporation｜choruko_reversal/granville_oshime｜✅順調｜🟢値頃｜FAIL_UWAHIGE｜1,720｜💰17.4万｜—｜📋カルテ窓 01/13(残20営業日)
- 3279 Activia Properties, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜119,400｜💰11.8万｜—｜
- 9627 Ain Holdings Inc.｜choruko_reversal｜✅順調｜⚪妥当｜PASS｜5,630｜💰56.3万｜終値指値5630 SL5090｜📉決算反応日 12/11・📐進捗 遅れ -16.6%・⚠1単元でリスク枠超過（54,000円）
  > 【業態】調剤薬局首位。大型店を全国展開。女性向けドラッグストアも。雑貨フランフラン買収。
  > 【いま】終値5,630円・直近5日+8.48%（材料未確認）
  > 【調子】✅順調（4/13） — ⚠進捗遅れ
  > 【水準】⚪妥当（4.2/7） — PER13.21倍・PEG2.366・52週31.7% ／ 💰単元56.3万円
  > 【戦略】当日終値5630円の指値で反転を取りにいく。SL5090円（直近5日安値）／⚠1単元リスク54,000円（枠超過）
- 1663 K&O Energy Group, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1,857｜💰18.9万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 11.0%
- 4272 Nippon Kayaku Co., Ltd.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1,823｜💰18.7万｜—｜⚠日程不明・📐進捗 上振れ 13.1%
- 6080 M&A Capital Partners Co. Ltd.｜choruko_reversal/granville_oshime/changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜4,230｜💰40.8万｜—｜⚠日程不明・⚡材料後出し
- 4975 JCU Corporation｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜5,070｜💰53.1万｜—｜⚠日程不明
- 5021 コスモＨＤ｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜3,340｜💰34.3万｜—｜⚠日程不明・📐進捗 上振れ 12.4%
- 3097 The Monogatari Corporation｜choruko_reversal/granville_oshime｜✅順調｜🟡やや割高｜FAIL_INSEN｜5,210｜💰54.7万｜—｜⚠日程不明・📐進捗 遅れ -49.4%
- 9024 Seibu Holdings, Inc.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3,548｜💰34.2万｜—｜⚠日程不明・📐進捗 上振れ 36.3%
- 9301 三菱倉｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜1,280｜💰13.1万｜—｜⚠日程不明
- 9069 SENKO Group Holdings Co.Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜2,158｜💰22.7万｜—｜⚠日程不明
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜3,630｜💰36.5万｜—｜⚠日程不明・📐進捗 上振れ 12.4%
- 6277 Hosokawa Micron Corporation｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜5,920｜💰61.4万｜—｜⚠日程不明
- 4768 OTSUKA CORPORATION｜choruko_reversal/granville_rebound｜✅順調｜🔴過熱｜FAIL_INSEN｜4,104｜💰42.3万｜—｜⚠日程不明
- 1662 Japan Petroleum Exploration Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜1,507｜💰15.3万｜—｜⚠日程不明・📐進捗 上振れ 38.3%
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1,354｜💰13.8万｜—｜📋カルテ窓 01/12(残19営業日)
- 6412 Heiwa Holdings Inc.｜choruko_reversal/granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜1,958｜💰19.8万｜—｜⚠日程不明・📐進捗 遅れ -30.0%
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調｜⚪妥当｜PASS｜5,805｜💰58.0万｜終値指値5805 SL5649｜📋カルテ窓 01/12(残19営業日)
  > 【業態】九州地盤にドラッグストアを展開。郊外型大型店、食品や低価格戦略が強み。
  > 【いま】終値5,805円・直近5日-1.86%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（2.8/7） — PER14.98倍・PEG6.156・52週7.9% ／ 💰単元58.0万円
  > 【戦略】当日終値5805円の指値で反転を取りにいく。SL5649円（直近5日安値）
- 9065 Sankyu Inc.｜choruko_reversal/granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜1,640｜💰16.2万｜—｜⚠日程不明
- 4095 Nihon Parkerizing Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜1,695｜💰17.2万｜—｜⚠日程不明・📐進捗 上振れ 18.1%
- 5201 AGC Inc.｜choruko_reversal｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜4,821｜💰48.7万｜—｜⚠日程不明・📐進捗 上振れ 46.2%
- 9303 Sumitomo Warehouse Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜3,785｜💰37.9万｜—｜⚠日程不明・📐進捗 上振れ 17.0%
- 4776 Cybozu, Inc.｜choruko_reversal/granville_rebound｜✅順調｜🔴過熱｜FAIL_INSEN｜2,584｜💰26.1万｜—｜⚠日程不明・📐進捗 上振れ 15.0%
- 4043 Tokuyama Corporation｜choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜3,583｜💰36.5万｜—｜⚠日程不明・📐進捗 遅れ -16.5%
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜116,000｜💰11.4万｜—｜
- 6463 TPR Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜1,406｜💰13.9万｜—｜⚠日程不明
- 9468 カドカワ｜choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜3,670｜💰34.9万｜—｜⚠日程不明・📐進捗 遅れ -27.0%
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜2,901｜💰28.9万｜—｜📋カルテ窓 12/28(残11営業日)
- 8508 J Trust Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜607｜💰6.3万｜—｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・📐進捗 上振れ 40.4%
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜2,812｜💰27.4万｜—｜🚨決算直前 12/14(残1営業日)
- 6460 Sega Sammy Holdings Inc.｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜3,274｜💰31.7万｜—｜⚠日程不明・📐進捗 上振れ 12.6%
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜1,942｜💰19.0万｜—｜⚠日程不明・📐進捗 遅れ -18.2%
- 9008 Keio Corporation｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜733｜💰7.2万｜—｜⚠日程不明
- 6379 レイズネク｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜990｜💰10.0万｜—｜⚠日程不明・📐進捗 上振れ 21.9%
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal/granville_rebound｜🔻悪化｜🔴過熱｜FAIL_INSEN｜6,134｜💰62.0万｜—｜⚠日程不明・📐進捗 遅れ -19.3%
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜2,239｜💰23.8万｜—｜⚠日程不明
- 9166 GENDA Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜548｜💰5.9万｜—｜🚨決算直前 12/14(残1営業日)
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜1,362｜💰14.7万｜—｜⚠日程不明・📐進捗 遅れ -14.5%
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜1,172｜💰12.6万｜—｜⚠日程不明・📐進捗 上振れ 25.2%
- 4324 Dentsu Group Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜3,493｜💰35.7万｜—｜⚠日程不明
- 6141 DMG MORI CO., LTD.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜2,543｜💰26.1万｜—｜⚠日程不明
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜🟢値頃｜FAIL_INSEN｜2,060｜💰21.7万｜—｜⚠日程不明・📐進捗 上振れ 10.1%
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜838｜💰8.9万｜—｜⚠日程不明
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜1,215｜💰12.6万｜—｜⚠日程不明
- 8304 Aozora Bank, Ltd.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜2,755｜💰31.8万｜—｜⚠日程不明・📐進捗 上振れ 11.0%
- 319A Next Generation Technology Group, Inc.｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜16,230｜💰175.0万｜—｜⚠日程不明
- 7157 Lifenet Insurance Company｜choruko_reversal｜取得不可｜⚪妥当｜PASS｜1,147｜💰11.5万｜終値指値1147 SL1120・⏸トラップ疑い・確認足待ち｜⚠日程不明
  > 【業態】インターネット専業生保の草分け。簡素化、割安な保険料に特色。KDDIと提携。
  > 【いま】終値1,147円・直近5日-2.71%（材料未確認）
  > 【調子】取得不可（—/13） — ⚠減速
  > 【水準】⚪妥当（2.8/7） — PER11.25倍・PEG—・52週2.2% ／ 💰単元11.5万円
  > 【戦略】当日終値1147円の指値で反転を取りにいく。SL1120円（直近5日安値）
- 8032 紙パル商｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜1,127｜💰11.6万｜—｜⚠日程不明
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜PASS｜553｜💰5.5万｜発注対象外（⛔提案なし(材料後出し)）｜⚠日程不明・⚡材料後出し
  > 【業態】ネット通販大手。金融、旅行、電子書籍、携帯電話、通信インフラなど幅広く展開。
  > 【いま】終値553円・直近5日+6.40%・📌法定事前開示書類(会社分割)（楽天トータルソリューションズ株式会社）
  > 【調子】業績データ取得不可(売上予想非開示)（—/13）
  > 【水準】⏸判定不能（—/7） — PER—倍・PEG—・52週9.5% ／ 💰単元5.5万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可｜⏸判定不能｜FAIL_INSEN｜674｜💰7.0万｜—｜⚠日程不明
- 8698 Monex Group, Inc.｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜518｜💰5.4万｜—｜⚠日程不明
- 3131 Shinden Hightex Corp.｜stf_kakuhen/ai_reversal/granville_oshime/granville_rebound｜🚀確変｜💎割安｜FAIL_INSEN｜6,670｜💰72.0万｜—｜⚠日程不明・📐進捗 上振れ 32.9%・🤖AI特需
- 9308 乾汽船｜stf_kakuhen/granville_oshime/changepoint🔔/changepoint｜🚀確変｜🟢値頃｜FAIL_INSEN｜2,117｜💰21.8万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 6969 松尾電機｜stf_kakuhen｜🔥絶好調｜💎割安｜PASS_DOJI｜949｜💰9.5万｜逆指値976(上限985.8) SL918・乖離2.8%・⏳確認足待ち｜⚠日程不明・📐進捗 上振れ 21.9%・⚠市場に劣後 RS20 -13.8pt
  > 【業態】コンデンサ大手。自動車用、産業用、タンタルに強み。電流ヒューズも。デンソー向け大。
  > 【いま】終値949円・直近5日-8.84%（材料未確認）
  > 【調子】🔥絶好調（10/13） — ⚠下期依存
  > 【水準】💎割安（7.0/7） — PER6.27倍・PEG0.122・52週9.4% ／ 💰単元9.5万円
  > 【戦略】十字線高値超えの逆指値976円で確認足を待つ。上限985.8円・SL918円
- 3205 ダイドー｜stf_kakuhen｜🔥絶好調｜🟢値頃｜PASS｜733｜💰7.3万｜逆指値735(上限742.4) SL690・乖離0.3%・⏸位置不適(25MA下 -0.73%／52週 10.1%)｜⚠日程不明
  > 【業態】アパレル中堅。「ニューヨーカー」ブランドが主力。収益柱は不動産賃貸。中国積極展開。
  > 【いま】終値733円・直近5日-0.27%（材料未確認）
  > 【調子】🔥絶好調（10/13） — ⚠進捗遅れ
  > 【水準】🟢値頃（5.0/7） — PER25.81倍・PEG0.040・52週10.1% ／ 💰単元7.3万円
  > 【戦略】当日高値超えの逆指値735円で順張り参戦を検討。上限742.4円・SL690円目安
- 4180 Appier Group, Inc.｜stf_kakuhen/granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,233｜💰13.5万｜—｜⚠日程不明
- 9962 ミスミグループ本社（ミスミＧ）｜stf_kakuhen/granville_tenkan/changepoint🔔🔔｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3,580｜💰37.6万｜—｜⚠日程不明
- 3994 マネーフォワード｜stf_kakuhen/sr_reversal/granville_rebound/changepoint🔔🔔/changepoint🔔/changepoint/sr_universe｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜5,874｜💰61.5万｜—｜🧭SR ②ソフト・情報通信
- 2331 ＡＬＳＯＫ｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,458｜💰14.7万｜—｜⚠日程不明・📐進捗 上振れ 15.6%
- 3091 ブロンコビリー｜stf_kakuhen/dm_reversal/granville_oshime/changepoint🔔｜⚡好調｜⚪妥当｜FAIL_INSEN｜2,912｜💰29.1万｜—｜⚠日程不明・🏠内需
- 6850 チノー｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,965｜💰20.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 30.4%
- 1980 ダイダン｜stf_kakuhen/ai_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3,545｜💰34.5万｜—｜⚠日程不明・📐進捗 上振れ 52.8%・🤖AI特需
- 6016 ジャパンエンジン｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜10,310｜💰102.9万｜—｜⚠日程不明
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜FAIL_INSEN｜4,072｜💰41.9万｜—｜⚠日程不明・📐進捗 遅れ -35.4%
- 3932 アカツキ｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜PASS｜1,575｜💰15.8万｜逆指値1586(上限1601.9) SL1489.9・乖離0.7%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
  > 【業態】スマホゲームの企画・開発・運営。ゲーム、コミック配信を軸にIPコンテンツ領域を拡大。
  > 【いま】終値1,575円・直近5日+8.10%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】⚪妥当（4.2/7） — PER—倍・PEG—・52週93.2% ／ 💰単元15.8万円
  > 【戦略】当日高値超えの逆指値1586円で順張り参戦を検討。上限1601.9円・SL1489.9円目安
- 9434 ソフトバンク｜stf_kakuhen/ai_reversal/granville_tenkan/sr_universe｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜245｜💰2.4万｜—｜⚠日程不明・🤖AI特需
- 9048 名古屋鉄道｜value_gap｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,962｜💰19.8万｜—｜⚠日程不明・🤷熟成
## グランビル銘柄
- 4587 Peptidream Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜825｜💰10.4万｜—｜⚠日程不明・📐進捗 遅れ -40.6%
- 5411 JFEホールディングス｜granville_tenkan/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,820｜💰18.5万｜—｜⚠日程不明
- 9279 GIFT HOLDINGS INC.｜granville_tenkan/granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜2,327｜💰24.1万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⏰決算 12/15(残2営業日)
- 6013 Takuma Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3,215｜💰31.4万｜—｜⚠日程不明・📐進捗 上振れ 48.5%
- 3252 JINUSHI Co.,Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜2,846｜💰28.7万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 8012 Nagase & Co., Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1,202｜💰12.1万｜—｜⚠日程不明・📐進捗 上振れ 26.1%
- 6482 Yushin Company｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜697｜💰7.1万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 141A TRIAL Holdings.Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3,650｜💰40.8万｜—｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明
- 3402 Toray Industries, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,389｜💰14.6万｜—｜⚠日程不明
- 8697 Japan Exchange Group, Inc.｜granville_tenkan/changepoint🔔/changepoint｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,194｜💰22.2万｜—｜⚠日程不明・📐進捗 上振れ 24.0%
- 4023 Kureha Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜4,160｜💰42.6万｜—｜⚠日程不明
- 1938 NIPPON RIETEC CO., LTD.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2,856｜💰28.0万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 70.9%
- 1941 CHUDENKO CORPORATION｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜5,350｜💰52.6万｜—｜⚠日程不明
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜2,958｜💰30.0万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 2502 Asahi Group Holdings, Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1,824｜💰17.9万｜—｜⚠日程不明
- 3569 Seiren Co.,Ltd.｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜3,445｜💰34.9万｜—｜⚠日程不明
- 7944 Roland Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜3,950｜💰37.9万｜—｜⚠日程不明
- 7716 Nakanishi Inc.｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,581｜💰30.1万｜—｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明
- 4091 Nippon Sanso Holdings Corporation｜granville_tenkan｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜6,200｜💰63.7万｜—｜⚠日程不明・📐進捗 上振れ 16.9%
- 8934 Sun Frontier Fudousan Co., Ltd.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜2,312｜💰23.2万｜—｜⚠日程不明・📐進捗 上振れ 46.5%・⚡材料後出し
- 5930 Bunka Shutter Co., Ltd.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜1,836｜💰18.7万｜—｜⚠日程不明・📐進捗 遅れ -19.0%
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,753｜💰17.5万｜—｜⚠日程不明・📐進捗 上振れ 14.7%
- 9513 Electric Power Development Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜4,007｜💰40.2万｜—｜⚠日程不明・📐進捗 上振れ 18.7%
- 1820 Nishimatsu Construction Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜5,774｜💰56.6万｜—｜⚠日程不明・📐進捗 上振れ 66.1%
- 9031 Nishi-Nippon Railroad Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜3,065｜💰28.2万｜—｜⚠日程不明
- 2264 Morinaga Milk Industry Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜1,238｜💰12.5万｜—｜⚠日程不明
- 5423 Tokyo Steel Manufacturing Co., Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_INSEN｜1,673｜💰16.8万｜—｜⚠日程不明・📐進捗 遅れ -10.5%
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜✅順調｜🟢値頃｜FAIL_INSEN｜2,318｜💰23.4万｜—｜⚠日程不明
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan/sr_universe｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜2,318｜💰23.0万｜—｜⚠日程不明・📐進捗 上振れ 33.0%
- 7988 Nifco Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜2,512｜💰25.5万｜—｜⚠日程不明・📐進捗 上振れ 13.3%
- 9045 Keihan Holdings Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜3,196｜💰31.7万｜—｜⚠日程不明・📐進捗 上振れ 18.8%
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜1,012｜💰10.2万｜—｜⚠日程不明・⚡材料後出し
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜⚪妥当｜PASS｜890｜💰8.9万｜逆指値891(上限899.9) SL836.6・乖離0.1%・⏸位置不適(25MA下 -1.03%／52週 16.5%)｜⚠日程不明・📐進捗 遅れ -34.8%
  > 【業態】総合不動産大手。「プラウド」ブランドの分譲マンションと不動産投信に強み。
  > 【いま】終値890円・直近5日+1.34%（材料未確認）
  > 【調子】✅順調（3/13） — ⚠減速・⚠進捗遅れ・⚠下期依存
  > 【水準】⚪妥当（2.8/7） — PER8.88倍・PEG5.055・52週16.5% ／ 💰単元8.9万円
  > 【戦略】当日高値超えの逆指値891円で順張り参戦を検討。上限899.9円・SL836.6円目安
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜2,050｜💰21.5万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 遅れ -18.7%
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜2,560｜💰25.1万｜—｜⚠日程不明・📐進捗 上振れ 18.6%
- 4204 Sekisui Chemical Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜2,666｜💰26.6万｜—｜⚠日程不明・📐進捗 上振れ 18.3%
- 8252 Marui Group Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜2,843｜💰27.9万｜—｜⚠日程不明・📐進捗 上振れ 11.9%・⚡材料後出し
- 8801 三井不動産｜granville_tenkan/sr_universe｜➖横ばい｜⚪妥当｜PASS｜1,550｜💰15.5万｜逆指値1556.5(上限1572.1) SL1462.2・乖離0.4%・⏸位置不適(25MA下 -0.28%／52週 19.8%)｜⚠日程不明・📐進捗 遅れ -16.9%
  > 【業態】総合不動産、最大手。ビル賃貸が主力。街づくり主体に分譲、ホテル、商施設。
  > 【いま】終値1,550円・直近5日+3.09%（材料未確認）
  > 【調子】➖横ばい（2/13） — ⚠進捗遅れ
  > 【水準】⚪妥当（3.0/7） — PER14.64倍・PEG27.281・52週19.8% ／ 💰単元15.5万円
  > 【戦略】当日高値超えの逆指値1556.5円で順張り参戦を検討。上限1572.1円・SL1462.2円目安
- 9404 Nippon Television Holdings, Inc.｜granville_tenkan｜🔻悪化｜⚪妥当｜PASS｜2,878｜💰28.8万｜発注対象外（⛔提案なし(指名鮮度切れ 19営業日)）｜⚠日程不明・⚠業績基調が下向き（🔻悪化）
  > 【業態】読売グループの民放大手。視聴率でトップ争い。動画配信「Hulu」、フィットネスも。
  > 【いま】終値2,878円・直近5日+0.02%（材料未確認）
  > 【調子】🔻悪化（2/13）
  > 【水準】⚪妥当（3.0/7） — PER13.61倍・PEG—・52週17.4% ／ 💰単元28.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 19営業日)）
- 9007 Odakyu Electric Railway Co., Ltd.｜granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜1,773｜💰17.4万｜—｜⚠日程不明・⚡材料後出し
- 4528 ONO Pharmaceutical Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜2,474｜💰25.4万｜—｜⚠日程不明
- 1928 積水ハウス｜granville_tenkan/sr_universe｜⚠減速｜⚪妥当｜FAIL_INSEN｜3,240｜💰33.4万｜—｜📉決算反応日 12/11・📐進捗 上振れ 19.0%
- 7649 Sugi Holdings Co.,Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜PASS｜1,362｜💰13.6万｜逆指値1367(上限1380.7) SL1284・乖離0.4%・⏸位置不適(25MA下 -0.85%／52週 21.1%)｜📋カルテ窓 01/07(残17営業日)・⚠業績基調が下向き（⚠減速）
  > 【業態】中部地盤にドラッグストア「スギ薬局」をチェーン展開。調剤薬局併設店に強み。
  > 【いま】終値1,362円・直近5日+0.33%（材料未確認）
  > 【調子】⚠減速（1/13）
  > 【水準】⚪妥当（3.0/7） — PER18.50倍・PEG6.921・52週21.1% ／ 💰単元13.6万円
  > 【戦略】当日高値超えの逆指値1367円で順張り参戦を検討。上限1380.7円・SL1284円目安
- 9025 Konoike Transport Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜2,811｜💰28.1万｜—｜⚠日程不明
- 6072 ERTH Group Co.,Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜940｜💰8.9万｜—｜⚠日程不明
- 9869 Kato Sangyo Co., Ltd.｜granville_tenkan/granville_oshime｜⚠減速｜🟡やや割高｜FAIL_INSEN｜6,620｜💰66.3万｜—｜⚠日程不明
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜3,030｜💰29.9万｜—｜⚠日程不明
- 9605 Toei Company, Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜PASS｜6,250｜💰62.5万｜発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）｜⚠日程不明・⚠業績基調が下向き（🔻悪化）・📐進捗 上振れ 17.2%
  > 【業態】映画中位。アニメ・戦隊物などテレビ映画で首位級。海外で拡大。テレ朝日系に。
  > 【いま】終値6,250円・直近5日-0.32%（材料未確認）
  > 【調子】🔻悪化（1/13） — ⚠減速
  > 【水準】🔴過熱（0.0/7） — PER31.00倍・PEG—・52週79.5% ／ 💰単元62.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 1969 Takasago Thermal Engineering Co., Ltd.｜granville_tenkan｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜4,563｜💰44.0万｜—｜⚠日程不明
- 7181 JAPAN POST INSURANCE Co., Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_INSEN｜1,762｜💰18.1万｜—｜⚠日程不明・📐進捗 遅れ -29.9%
- 2432 DeNA Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜2,729｜💰26.6万｜—｜⚠日程不明
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_UWAHIGE｜1,384｜💰13.9万｜—｜⚠日程不明・📐進捗 上振れ 38.6%
- 3401 Teijin Limited｜granville_tenkan/granville_oshime｜業績データ取得不可(経常益予想非開示)｜🟢値頃｜FAIL_INSEN｜1,695｜💰17.8万｜—｜⚠日程不明
- 5101 Yokohama Rubber Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜7,395｜💰73.9万｜—｜⚠日程不明
- 4543 Terumo Corporation｜granville_tenkan｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜2,464｜💰25.0万｜—｜⚠日程不明
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜2,677｜💰26.0万｜—｜⚠日程不明
- 4041 Nippon Soda Co., Ltd.｜granville_tenkan｜—｜－未評価（次回①-9で算定）｜FAIL_INSEN｜3,885｜💰—｜—｜⚠日程不明
- 4406 New Japan Chemical Co., Ltd.｜granville_tenkan｜—｜－未評価（次回①-9で算定）｜FAIL_INSEN｜239｜💰—｜—｜⚠日程不明
- 4888 STELLA PHARMA CORPORATION｜granville_tenkan｜—｜－未評価（次回①-9で算定）｜FAIL_INSEN｜407｜💰—｜—｜⚠日程不明
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3,110｜💰31.6万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 23.9%
- 9344 Axis Consulting Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,415｜💰14.7万｜—｜⚠日程不明・📐進捗 上振れ 37.9%
- 4611 Dai Nippon Toryo Company, Limited｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,788｜💰19.3万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 14.1%
- 3053 Pepper Food Service Co., Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜219｜💰2.3万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 446A Northsand, Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,887｜💰29.3万｜—｜🚨決算直前 12/11(残0営業日)・⚡材料後出し
- 9551 METAWATER Co.Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3,785｜💰38.0万｜—｜⚠日程不明・📐進捗 遅れ -71.7%
- 3864 Mitsubishi Paper Mills, Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,221｜💰12.6万｜—｜⚠日程不明
- 7846 PILOT Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,086｜💰21.1万｜—｜⚠日程不明・📐進捗 上振れ 16.6%
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜4,325｜💰45.0万｜—｜⚠日程不明・📐進捗 上振れ 36.2%
- 7537 Marubun Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,035｜💰21.2万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 26.0%
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,054｜💰23.0万｜—｜⚠日程不明
- 4919 Milbon Co., Ltd.｜granville_oshime｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜3,755｜💰37.0万｜—｜⚠日程不明・📐進捗 上振れ 35.7%
- 7970 Shin-Etsu Polymer Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜2,259｜💰23.3万｜—｜⚠日程不明
- 4544 H.U.Group Holdings, Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜4,013｜💰38.6万｜—｜⚠日程不明
- 456A Human Made Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1,800｜💰16.9万｜—｜🚨決算直前 12/11(残0営業日)・📐進捗 上振れ 14.7%・⚡材料後出し
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜344｜💰3.4万｜—｜⚠日程不明・⚡材料後出し
- 3547 UNISIA HOLDINGS CO.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜1,918｜💰20.7万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 1762 Takamatsu Construction Group Co., Ltd.｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜4,420｜💰42.1万｜—｜⚠日程不明・📐進捗 上振れ 94.5%
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜2,172｜💰21.8万｜—｜⚠日程不明・📐進捗 上振れ 32.3%
- 2326 Digital Arts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜6,250｜💰67.9万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 18.4%
- 3479 TKP Corporation｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜1,983｜💰19.2万｜—｜
- 4417 Global Security Experts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜8,500｜💰85.0万｜発注対象外（⛔型不一致(既に支持帯以下)）｜⚠日程不明
  > 【業態】情報・通信業（ITコンサルティング・サイバーセキュリティ・情報セキュリティ関連）
  > 【いま】終値8,500円・直近5日+0.00%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🔴過熱（1.0/7） — PER63.86倍・PEG1.889・52週97.2% ／ 💰単元85.0万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_INSEN｜711｜💰7.3万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 9470 Gakken Holdings Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,081｜💰10.1万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 7947 FP Corporation｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3,265｜💰32.9万｜—｜⚠日程不明・📐進捗 上振れ 10.5%
- 4373 Simplex Holdings,Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1,271｜💰13.1万｜—｜⚠日程不明
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜930｜💰9.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 10.6%
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜2,217｜💰22.1万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜5,100｜💰53.9万｜—｜🚨決算直前 12/11(残0営業日)・⚡材料後出し
- 436A CyberSolutions, Inc.｜granville_oshime｜✅順調｜⚪妥当｜PASS_DOJI｜1,531｜💰15.3万｜発注対象外（⛔型不一致(十字線: トウバ)）｜⚠日程不明
  > 【業態】法人向けクラウドメールサービス等コミュニケーションツールやサイバーセキュリティ事業を展開。
  > 【いま】終値1,531円・直近5日-10.15%・📌2027年4月期 第2四半期決算説明会 動画・書き起こし記事公開のお知らせ
  > 【調子】✅順調（4/13）
  > 【水準】⚪妥当（4.2/7） — PER20.31倍・PEG1.007・52週44.9% ／ 💰単元15.3万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 9889 JBCC Holdings Inc.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_INSEN｜2,045｜💰21.1万｜—｜⚠日程不明
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜5,770｜💰59.7万｜—｜⚠日程不明
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜3,260｜💰31.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・📋カルテ窓 01/13(残20営業日)・📐進捗 上振れ 31.8%
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜5,790｜💰59.5万｜—｜⚠日程不明・📐進捗 上振れ 24.4%
- 5133 Terilogy Holdings Corporation｜granville_oshime/granville_rebound｜➖横ばい｜⚪妥当｜FAIL_INSEN｜366｜💰3.9万｜—｜⚠日程不明
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_INSEN｜1,899｜💰18.2万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 9824 Senshu Electric Co., Ltd.｜granville_oshime/granville_rebound｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜6,880｜💰66.6万｜—｜⚠日程不明
- 2664 Cawachi Limited｜granville_oshime｜🔻悪化｜🔴過熱｜FAIL_INSEN｜4,205｜💰41.6万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 13.0%
- 8255 Axial Retailing, Inc.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜1,459｜💰15.4万｜—｜⚠日程不明・📐進捗 上振れ 16.7%
- 3697 SHIFT, Inc.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜1,158｜💰12.3万｜—｜
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜2,242｜💰22.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 2004 Showa Sangyo Co., Ltd.｜granville_oshime｜—｜－未評価（次回①-9で算定）｜FAIL_UWAHIGE｜4,105｜💰—｜—｜⚠日程不明
- 4686 JUSTSYSTEMS CORPORATION｜granville_oshime｜取得不可｜⏸判定不能｜FAIL_INSEN｜4,795｜💰47.2万｜—｜⚠日程不明
- 7976 Mitsubishi Pencil Co., Ltd.｜granville_oshime｜—｜－未評価（次回①-9で算定）｜FAIL_INSEN｜3,390｜💰—｜—｜⚠日程不明
- 8153 Mos Food Services, Inc.｜granville_oshime｜—｜－未評価（次回①-9で算定）｜FAIL_INSEN｜4,750｜💰—｜—｜⚠日程不明
- 5027 AnyMind Group Inc.｜granville_rebound｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜588｜💰5.8万｜—｜⚠日程不明・📐進捗 上振れ 11.2%
- 7360 ONDECK Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜851｜💰8.6万｜—｜📋カルテ窓 01/13(残20営業日)・📐進捗 遅れ -17.6%
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜981｜💰10.1万｜—｜
- 7713 Sigma Koki Co., Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2,671｜💰27.6万｜—｜📋カルテ窓 01/12(残19営業日)
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜201｜💰2.2万｜—｜⚠日程不明・📐進捗 遅れ -10.9%
- 3696 CERES INC.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,837｜💰18.7万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 22.2%・⚡材料後出し
- 7609 Daitron Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜3,675｜💰38.5万｜—｜⚠日程不明・📐進捗 上振れ 26.2%
- 8050 SEIKO GROUP CORPORATION｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜8,096｜💰83.5万｜—｜⚠日程不明・📐進捗 上振れ 17.2%
- 5256 Fusic Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2,659｜💰26.6万｜—｜⚠日程不明・📐進捗 遅れ -66.0%
- 150A JSH Co.,Ltd.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜683｜💰8.0万｜—｜⚠日程不明
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3,145｜💰31.7万｜—｜⏰決算 12/15(残2営業日)
- 5033 Nulab Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,188｜💰12.1万｜—｜⚠日程不明・📐進捗 遅れ -19.6%
- 9104 Mitsui O.S.K.Lines,Ltd.｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜6,628｜💰68.6万｜—｜⚠日程不明・📐進捗 遅れ -11.1%
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調｜💎割安｜PASS｜434｜💰4.3万｜終値指値434 SL424｜📋カルテ窓 01/13(残20営業日)・📐進捗 上振れ 12.1%
  > 【業態】中古バイク買い取り最大手。専門店「バイク王」で買い取り・小売を全国展開。
  > 【いま】終値434円・直近5日+1.64%（材料未確認）
  > 【調子】⚡好調（7/13） — ⚠減速
  > 【水準】💎割安（5.6/7） — PER8.28倍・PEG0.214・52週58.5% ／ 💰単元4.3万円
  > 【戦略】当日終値434円の指値で反転を取りにいく。SL424円（直近5日安値）
- 4937 Waqoo Inc.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜1,970｜💰20.2万｜—｜⚠日程不明
- 428A Cypress Holdings Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,397｜💰14.2万｜—｜📋カルテ窓 01/07(残17営業日)
- 6184 Kamakura Shinsho, Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜537｜💰6.1万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・📉決算反応日 12/11
- 7083 AHC Group Inc｜granville_rebound｜⚡好調｜💎割安｜PASS_DOJI｜996｜💰10.0万｜発注対象外（⛔型不一致(十字線: トウバ)）｜📐進捗 遅れ -19.7%
  > 【業態】障害者向け福祉事業、就労支援やデイサービス介護事業。居酒屋店も展開。
  > 【いま】終値996円・直近5日-5.95%（材料未確認）
  > 【調子】⚡好調（6/13） — ⚠進捗遅れ
  > 【水準】💎割安（7.0/7） — PER21.89倍・PEG0.732・52週31.5% ／ 💰単元10.0万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 4040 NANKAI CHEMICAL COMPANY LIMITED｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜3,595｜💰36.5万｜—｜⚠日程不明・📐進捗 上振れ 20.1%
- 3763 Pro-Ship Incorporated｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,740｜💰17.6万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 19.9%
- 6638 Mimaki Engineering Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,957｜💰20.8万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 20.3%
- 7213 LECIP Holdings Corporation｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜593｜💰5.9万｜—｜⚠日程不明
- 4667 Aisan Technology Co.,Ltd.｜granville_rebound/changepoint/changepoint🔔｜⚡好調｜🟢値頃｜FAIL_INSEN｜651｜💰7.0万｜—｜⚠日程不明・📐進捗 遅れ -93.8%
- 6904 Harada Industry Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜600｜💰6.2万｜—｜⚠日程不明・📐進捗 上振れ 51.4%
- 4052 Ficha Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_INSEN｜536｜💰5.7万｜—｜⚠日程不明・📐進捗 上振れ 32.0%
- 4418 Japan Data Science Consortium Co Ltd.｜granville_rebound｜⚠減速｜🔴過熱｜FAIL_INSEN｜1,007｜💰11.8万｜—｜⚠日程不明・📐進捗 上振れ 74.9%
- 4396 System Support Holdings Inc.｜granville_rebound｜✅順調｜⚪妥当｜FAIL_INSEN｜1,351｜💰13.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 遅れ -47.2%
- 5599 S&J Corporation｜granville_rebound｜✅順調｜🔴過熱｜PASS｜1,607｜💰16.1万｜発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）｜⚠日程不明・📐進捗 遅れ -20.2%
  > 【業態】サイバーセキュリティ対策専業。企業中心に監視・受託・コンサルティングサービスを手掛ける。
  > 【いま】終値1,607円・直近5日+5.24%（材料未確認）
  > 【調子】✅順調（3/13） — ⚠減速・⚠進捗遅れ・⚠下期依存
  > 【水準】🔴過熱（1.0/7） — PER22.10倍・PEG2.726・52週42.4% ／ 💰単元16.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 4849 en Inc.｜granville_rebound｜⚠減速｜⏸判定不能（時価総額不整合）｜FAIL_INSEN｜1,594｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 99.1%
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜1,270｜💰11.2万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
- 3909 Showcase, Inc. (Japan)｜granville_rebound｜🔻悪化｜⚪妥当｜PASS_DOJI｜408｜💰4.1万｜発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）｜⚠日程不明・⚠業績基調が下向き（🔻悪化）・📐進捗 遅れ -96.0%
  > 【業態】Webサイト最適化・DXクラウドサービス。広告・メディア事業も。リユース事業売却。AIFC傘下。
  > 【いま】終値408円・直近5日-17.74%（材料未確認）
  > 【調子】🔻悪化（2/13） — 赤字・上限適用・⚠進捗遅れ
  > 【水準】⚪妥当（4.0/7） — PER31.88倍・PEG1.275・52週22.6% ／ 💰単元4.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 4884 Kringle Pharma, Inc.｜granville_rebound｜⚠減速｜🔴過熱｜FAIL_INSEN｜632｜💰6.5万｜—｜⚠日程不明
- 3858 Ubiquitous AI Corporation｜granville_rebound｜⚠減速｜⚪妥当｜FAIL_INSEN｜619｜💰7.2万｜—｜⚠日程不明
- 3845 I-Freek Mobile Inc.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜270｜💰3.0万｜—｜⚠日程不明・📐進捗 遅れ -10.6%
- 3565 Ascentech KK｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜423｜💰4.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⏰決算 12/15(残2営業日)
- 4240 Cluster Technology Co., Ltd.｜granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜457｜💰4.6万｜—｜⚠日程不明
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可｜💎割安｜FAIL_INSEN｜268｜💰2.9万｜—｜⚠日程不明
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算)｜🟢値頃｜FAIL_INSEN｜1,000｜💰10.3万｜—｜⚠日程不明・⚡材料後出し
- 4840 TriIs Incorporated｜granville_rebound｜—｜－未評価（次回①-9で算定）｜FAIL_INSEN｜753｜💰—｜—｜⚠日程不明
## 変化点銘柄
- 5803 Fujikura Ltd.｜changepoint🔔/changepoint｜🚀確変｜💎割安｜FAIL_UWAHIGE｜2,287｜💰24.3万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)・📐進捗 上振れ 30.1%
- 265A Hmcomm Inc.｜changepoint🔔🔔｜🚀確変｜🟢値頃｜FAIL_INSEN｜529｜💰5.9万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)・📐進捗 上振れ 13.2%
- 7695 Reform Technology, Inc.｜changepoint🔔｜🚀確変｜⚪妥当｜FAIL_INSEN｜843｜💰8.5万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)・📐進捗 上振れ 11.2%
- 6866 Hioki E.E. Corporation｜changepoint/changepoint🔔/changepoint🔔🔔｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜8,370｜💰88.6万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)・📐進捗 上振れ 10.5%
- 7318 Serendip Holdings Co.,Ltd.｜changepoint/changepoint🔔🔔｜🔥絶好調｜💎割安｜FAIL_INSEN｜870｜💰8.9万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)
- 4368 Fuso Chemical Co.,Ltd.｜changepoint🔔/changepoint｜🔥絶好調｜💎割安｜PASS｜2,755｜💰27.6万｜終値指値2755 SL2679｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)
  > 【業態】果実酸類大手。リンゴ酸で世界高シェア。電子材料ではウエハ研磨剤原料に強み。
  > 【いま】終値2,755円・直近5日-4.41%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7） — PER13.31倍・PEG0.306・52週23.7% ／ 💰単元27.6万円
  > 【戦略】発火日終値2755円の指値。追撃禁止・SL2679円。🔒実弾封印中（PL3紙ログ収集中）
- 6136 OSG CORP｜changepoint🔔｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3,227｜💰32.4万｜—｜📋カルテ窓 01/13(残20営業日)・🔒実弾封印中(PL3紙ログ収集中)
- 8084 Ryoden Corporation｜changepoint🔔/changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜2,216｜💰22.8万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)・📐進捗 上振れ 34.7%
- 9218 メンタルヘルステクノロジーズ｜changepoint🔔｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜751｜💰7.6万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)
- 5590 NETSTARS Co.,Ltd.｜changepoint🔔｜⚡好調｜💎割安｜FAIL_INSEN｜623｜💰6.3万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)
- 593A Tier IV, Inc.｜changepoint🔔🔔/changepoint/changepoint🔔｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,625｜💰17.1万｜—｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)・⚡材料後出し
- 6597 HPC SYSTEMS Inc.｜changepoint/changepoint🔔｜⚡好調｜🟢値頃｜FAIL_INSEN｜2,479｜💰27.3万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)・📐進捗 遅れ -20.2%
- 6284 日精エー・エス・ビー機械｜changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜8,180｜💰86.2万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)
- 4071 Plus Alpha Consulting Co.,Ltd.｜changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜1,871｜💰18.9万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)
- 4493 Cyber Security Cloud, Inc.｜changepoint｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜1,960｜💰20.9万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)
- 4375 Safie Inc.｜changepoint🔔/changepoint｜取得不可｜🟢値頃｜FAIL_INSEN｜649｜💰6.7万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)
- 3993 PKSHA Technology Inc.｜changepoint🔔/changepoint｜取得不可｜⚪妥当｜FAIL_INSEN｜2,729｜💰29.5万｜—｜⚠日程不明・🔒実弾封印中(PL3紙ログ収集中)
## 🤖AI特需銘柄（スキャン由来 ai/sr/dm/an）
- 波: ❄️冷却・空調（ai_scan base_day 2026-12-11・詳細は ai_scan_today.json）
- 4063 信越化学工業｜ai_momentum/ai_reversal/sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜5,466｜💰57.8万｜—｜⚠日程不明・🤖AI特需・🤖AI特需
- 6505 東洋電機製造｜ai_momentum/ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜3,050｜💰32.1万｜—｜📋カルテ窓 01/13(残20営業日)・🤖AI特需・🤖AI特需 📡エネマネ・計量/下流
- 6367 ダイキン工業｜ai_momentum/sr_momentum/sr_universe｜✅順調｜🔴過熱｜FAIL_INSEN｜23,295｜💰238.3万｜—｜⚠日程不明・🤖AI特需・🧭SR ⑥外需シクリカル
- 6834 精工技研｜ai_reversal｜🚀確変｜💎割安｜FAIL_UWAHIGE｜4,030｜💰42.5万｜—｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・📐進捗 上振れ 24.0%・🤖AI特需
- 4062 イビデン｜ai_reversal/sr_reversal/an_reversal/sr_universe｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜5,379｜💰59.2万｜—｜⚠日程不明・📐進捗 遅れ -20.5%・🤖AI特需・🧭SR ①AI・半導体ハード・🧬アンソロ
- 6857 アドバンテスト｜ai_reversal/sr_reversal/an_reversal/sr_universe｜🚀確変｜🟢値頃｜PASS_DOJI｜25,500｜💰255.0万｜発注対象外（⛔提案なし(材料後出し)）｜⚠日程不明・🤖AI特需・🧭SR ①AI・半導体ハード・🧬アンソロ・⚡材料後出し
  > 【業態】半導体試験装置で世界大手。DRAM用トップ。テストシステム、電子ビーム技術に強み。
  > 【いま】終値25,500円・直近5日-8.77%・📌Corporate Governance Report
  > 【調子】🚀確変（11/13） — 税引前代替
  > 【水準】🟢値頃（5.0/7） — PER24.83倍・PEG0.254・52週29.9% ／ 💰単元255.0万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 8035 東京エレクトロン｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜7,692｜💰87.8万｜—｜⚠日程不明・🤖AI特需
- 7433 伯東｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,520｜💰15.5万｜—｜⚠日程不明・🤖AI特需
- 6613 QDレーザ｜ai_reversal｜🔥絶好調｜🔴過熱｜FAIL_UWAHIGE｜1,521｜💰15.8万｜—｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・📐進捗 上振れ 11.8%・🤖AI特需
- 4182 三菱ガス化学｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜3,006｜💰32.2万｜—｜⚠日程不明・🤖AI特需
- 6779 日本電波工業｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,677｜💰18.6万｜—｜⚠日程不明・🤖AI特需
- 6762 TDK｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2,368｜💰24.7万｜—｜⚠日程不明・🤖AI特需・🧭SR ①AI・半導体ハード
- 6981 村田製作所｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜5,103｜💰54.9万｜—｜⚠日程不明・🤖AI特需・🧭SR ①AI・半導体ハード
- 7735 SCREENホールディングス｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜7,073｜💰79.4万｜—｜⚠日程不明・📐進捗 遅れ -10.4%・🤖AI特需
- 6227 AIメカテック｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3,765｜💰41.0万｜—｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・🤖AI特需
- 6752 パナソニックHD｜ai_reversal/an_reversal｜⚡好調｜💎割安｜PASS｜2,912｜💰29.1万｜発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）｜⚠日程不明・🤖AI特需・🧬アンソロ
  > 【業態】総合家電大手。AV、白モノ家電が軸。電池、照明、デバイス、住設も。車機器売却。
  > 【いま】終値2,912円・直近5日-8.09%（材料未確認）
  > 【調子】⚡好調（7/13） — 税引前代替
  > 【水準】💎割安（6.0/7） — PER12.59倍・PEG0.073・52週32.0% ／ 💰単元29.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 8159 Tachibana Eletech Co., Ltd.｜ai_reversal/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜4,320｜💰46.6万｜—｜⚠日程不明・📐進捗 上振れ 33.1%・🤖AI特需
- 6758 ソニーグループ｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜4,091｜💰41.9万｜—｜⚠日程不明・🤖AI特需
- 6971 京セラ｜ai_reversal｜⚡好調｜⚪妥当｜PASS｜2,810｜💰28.1万｜発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）｜⚠日程不明・📐進捗 遅れ -13.6%・🤖AI特需
  > 【業態】電子部品大手。セラミック関連に強み。素材、デバイス、情報通信機器など多角化。
  > 【いま】終値2,810円・直近5日-3.65%（材料未確認）
  > 【調子】⚡好調（6/13） — 税引前代替・⚠進捗遅れ
  > 【水準】⚪妥当（4.0/7） — PER22.25倍・PEG1.213・52週35.4% ／ 💰単元28.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 5208 有沢製作所｜ai_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜2,144｜💰22.2万｜—｜⚠日程不明・📐進捗 上振れ 23.9%・🤖AI特需
- 6643 戸上電機製作所｜ai_reversal｜✅順調｜⚪妥当｜PASS｜4,980｜💰49.8万｜発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）｜⚠日程不明・📐進捗 上振れ 23.6%・🤖AI特需
  > 【業態】高圧電力配電制御システム。電力向け依存度大。中国生産拡大。
  > 【いま】終値4,980円・直近5日+2.57%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（4.0/7） — PER8.10倍・PEG26.924・52週28.8% ／ 💰単元49.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 6501 日立製作所｜ai_reversal/sr_universe｜✅順調｜🔴過熱｜FAIL_INSEN｜5,306｜💰55.6万｜—｜⚠日程不明・🤖AI特需
- 2802 味の素｜ai_reversal/sr_reversal/dm_reversal/sr_universe｜➖横ばい｜⚪妥当｜FAIL_INSEN｜4,154｜💰43.4万｜—｜⚠日程不明・🤖AI特需・🧭SR ④内需ディフェンシブ・🏠内需
- 1982 日比谷総合設備｜ai_reversal/granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜3,265｜💰32.5万｜—｜⚠日程不明・📐進捗 上振れ 14.1%・🤖AI特需
- 9432 NTT｜ai_reversal/sr_universe｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜176｜💰1.7万｜—｜⚠日程不明・📐進捗 遅れ -10.3%・🤖AI特需
- 6146 ディスコ｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜43,310｜💰476.6万｜—｜⚠日程不明・🤖AI特需
- 6723 ルネサスエレクトロニクス｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜2,639｜💰27.9万｜—｜⚠日程不明・🤖AI特需
- 9984 ソフトバンクグループ｜ai_reversal/sr_universe｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜PASS｜3,318｜💰33.2万｜終値指値3318 SL2981.5｜⚠日程不明・🤖AI特需・⚠1単元でリスク枠超過（33,650円）
  > 【業態】投資持ち株会社。傘下に投資のビジョンファンド、通信、英半導体設計アーム。
  > 【いま】終値3,318円・直近5日+4.70%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】⏸判定不能（—/7） — PER—倍・PEG—・52週10.4% ／ 💰単元33.2万円
  > 【戦略】当日終値3318円の指値で反転を取りにいく。SL2981.5円（直近5日安値）／⚠1単元リスク33,650円（枠超過）
- 3407 旭化成｜sr_momentum/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜1,533｜💰16.2万｜—｜⚠日程不明・📐進捗 上振れ 15.2%・🧭SR ⑦素材・エネルギー
- 4307 野村総合研究所｜sr_momentum/an_momentum/sr_universe｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜7,191｜💰73.3万｜—｜⚠日程不明・📐進捗 遅れ -31.2%・🧭SR ②ソフト・情報通信・🧬アンソロ
- 4502 武田薬品工業｜sr_momentum/sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜7,102｜💰72.5万｜—｜⚠日程不明・🧭SR ④内需ディフェンシブ
- 7832 バンダイナムコホールディングス｜sr_momentum/sr_universe｜⚡好調｜🔴過熱｜FAIL_INSEN｜7,088｜💰70.3万｜—｜⚠日程不明・🧭SR ⑤内需シクリカル
- 4452 花王｜sr_momentum/dm_momentum/sr_universe｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜4,151｜💰41.9万｜—｜⚠日程不明・📐進捗 上振れ 10.7%・🧭SR ④内需ディフェンシブ・🏠内需・⚡材料後出し
- 4684 オービック｜sr_momentum/sr_universe｜⚡好調｜🔴過熱｜FAIL_INSEN｜6,662｜💰67.5万｜—｜⚠日程不明・🧭SR ②ソフト・情報通信
- 4568 第一三共｜sr_momentum/granville_tenkan/sr_universe｜✅順調｜🟡やや割高｜FAIL_INSEN｜2,920｜💰30.2万｜—｜⚠日程不明・📐進捗 遅れ -18.0%・🧭SR ④内需ディフェンシブ
- 9983 ファーストリテイリング｜sr_momentum/sr_reversal/dm_momentum/dm_reversal/sr_universe｜✅順調｜🔴過熱｜FAIL_INSEN｜75,270｜💰783.0万｜—｜🧭SR ④内需ディフェンシブ・🏠内需・🏠内需
- 9201 日本航空｜sr_momentum/sr_universe｜🔻悪化｜🔴過熱｜PASS｜3,569｜💰35.7万｜逆指値3579(上限3614.8) SL3359.6・乖離0.3%｜⚠日程不明・⚠業績基調が下向き（🔻悪化）・🧭SR ⑧テーマ（空運・高配当・REIT・防衛）
  > 【業態】国際線、国内線2位。傘下にLCCジップエア、豪・中国系格安航空。マイレージ事業も。
  > 【いま】終値3,569円・直近5日+1.25%（材料未確認）
  > 【調子】🔻悪化（2/13） — 税引前代替
  > 【水準】🔴過熱（0.0/7） — PER13.95倍・PEG—・52週94.0% ／ 💰単元35.7万円
  > 【戦略】当日高値超えの逆指値3579円で順張り参戦を検討。上限3614.8円・SL3359.6円目安
- 9843 ニトリホールディングス｜sr_momentum/sr_reversal/dm_momentum/dm_reversal/sr_universe｜➖横ばい｜🔴過熱｜FAIL_INSEN｜3,502｜💰34.5万｜—｜⚠日程不明・🧭SR ④内需ディフェンシブ・🏠内需・🏠内需
- 8766 東京海上ホールディングス｜sr_momentum/sr_reversal/sr_universe｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜584｜💰5.9万｜—｜⚠日程不明・🧭SR ③金融
- 8309 三井住友トラストグループ｜sr_momentum/sr_universe｜取得不可｜🔴過熱｜FAIL_INSEN｜1,622｜💰16.8万｜—｜⚠日程不明・🧭SR ③金融
- 4716 日本オラクル｜sr_momentum/sr_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜10,070｜💰105.0万｜—｜⚠日程不明・🧭SR ②ソフト・情報通信
- 5401 日本製鉄｜sr_reversal/granville_tenkan/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜670｜💰7.0万｜—｜⚠日程不明・🧭SR ⑦素材・エネルギー
- 6963 ローム｜sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2,927｜💰30.3万｜—｜⚠日程不明・📐進捗 遅れ -54.3%・🧭SR ①AI・半導体ハード
- 7267 本田技研工業｜sr_reversal/sr_universe｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,800｜💰18.5万｜—｜⚠日程不明・🧭SR ⑥外需シクリカル
- 4005 住友化学｜sr_reversal/granville_tenkan/sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜448｜💰4.7万｜—｜⚠日程不明・🧭SR ⑦素材・エネルギー
- 5367 Nikkato Corporation｜sr_reversal/granville_rebound/sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜969｜💰10.0万｜—｜⚠日程不明・📐進捗 上振れ 52.0%・🧭SR ⑦素材・エネルギー
- 4661 オリエンタルランド｜sr_reversal/dm_reversal/sr_universe｜⚡好調｜🔴過熱｜FAIL_INSEN｜3,653｜💰35.6万｜—｜⚠日程不明・📐進捗 上振れ 18.5%・🧭SR ⑧テーマ（空運・高配当・REIT・防衛）・🏠内需
- 7203 トヨタ自動車｜sr_reversal/sr_universe｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3,365｜💰34.2万｜—｜⚠日程不明・📐進捗 上振れ 31.8%・🧭SR ⑥外需シクリカル
- 9020 東日本旅客鉄道｜sr_reversal/dm_reversal/sr_universe｜✅順調｜🔴過熱｜PASS｜4,026｜💰40.3万｜終値指値4026 SL3868｜⚠日程不明・🧭SR ④内需ディフェンシブ・🏠内需
  > 【業態】国内最大の鉄道会社。駅ナカ物販事業や不動産賃貸が成長。「Suica」注力。
  > 【いま】終値4,026円・直近5日+1.13%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（1.0/7） — PER17.15倍・PEG2.288・52週80.9% ／ 💰単元40.3万円
  > 【戦略】当日終値4026円の指値で反転を取りにいく。SL3868円（直近5日安値）
- 1605 INPEX｜sr_reversal/sr_universe｜⚠減速｜🟢値頃｜FAIL_INSEN｜3,364｜💰33.8万｜—｜⚠日程不明・🧭SR ⑦素材・エネルギー
- 8795 T&Dホールディングス｜sr_reversal/granville_tenkan/sr_universe｜⚠減速｜🔴過熱｜FAIL_INSEN｜4,648｜💰48.6万｜—｜⚠日程不明・📐進捗 上振れ 23.8%・🧭SR ③金融
- 9202 ANAホールディングス｜sr_reversal/sr_universe｜🔻悪化｜🔴過熱｜PASS｜3,399｜💰34.0万｜終値指値3399 SL3197｜⚠日程不明・⚠業績基調が下向き（🔻悪化）・📐進捗 上振れ 26.0%・🧭SR ⑧テーマ（空運・高配当・REIT・防衛）・ℹ相対強い RS20 6.4pt
  > 【業態】国内線、国際線で首位。アジア近距離路線に強み。傘下にピーチ、ウイングス。
  > 【いま】終値3,399円・直近5日+4.52%（材料未確認）
  > 【調子】🔻悪化（3/13）
  > 【水準】🔴過熱（0.0/7） — PER14.72倍・PEG—・52週94.1% ／ 💰単元34.0万円
  > 【戦略】当日終値3399円の指値で反転を取りにいく。SL3197円（直近5日安値）
- 2914 日本たばこ産業｜sr_reversal/dm_reversal/sr_universe｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜6,085｜💰60.5万｜—｜⚠日程不明・🧭SR ④内需ディフェンシブ・🏠内需
- 4478 freee K.K.｜sr_reversal/granville_rebound/changepoint/changepoint🔔/changepoint🔔🔔/sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜2,700｜💰28.4万｜—｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・🧭SR ②ソフト・情報通信
- 4689 LINEヤフー｜sr_reversal/sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜513｜💰5.1万｜—｜⚠日程不明・🧭SR ②ソフト・情報通信
- 4911 資生堂｜dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜4,223｜💰42.9万｜—｜⚠日程不明・🏠内需
- 4680 ラウンドワン｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜1,516｜💰15.1万｜—｜⚠日程不明・🏠内需
- 7550 ゼンショーホールディングス｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜12,370｜💰127.5万｜—｜⚠日程不明・🏠内需
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜3,617｜💰35.9万｜—｜⚠日程不明・🏠内需
- 9861 吉野家ホールディングス｜dm_momentum/granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜4,960｜💰49.4万｜—｜⚠日程不明・🏠内需
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜1,754｜💰17.8万｜—｜⚠日程不明・📐進捗 上振れ 60.4%・🏠内需
- 3028 アルペン｜dm_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜2,690｜💰26.4万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・🏠内需
- 9143 SG Holdings Co., Ltd.｜dm_momentum/granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1,654｜💰16.8万｜—｜⚠日程不明・🏠内需
- 2809 キユーピー｜dm_momentum/dm_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜4,830｜💰48.2万｜—｜🏠内需・🏠内需
- 1878 Daito Trust Construction Co., Ltd.｜dm_momentum/granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜3,322｜💰32.7万｜—｜⚠日程不明・🏠内需
- 3092 ZOZO｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜1,181｜💰11.4万｜—｜⚠日程不明・🏠内需・🏠内需
- 3087 ドトール・日レスホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜4,155｜💰42.2万｜—｜📐進捗 上振れ 20.6%・🏠内需
- 2801 キッコーマン｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜1,764｜💰17.0万｜—｜⚠日程不明・📐進捗 上振れ 14.0%・🏠内需・🏠内需
- 2229 カルビー｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜3,415｜💰33.8万｜—｜⚠日程不明・🏠内需
- 2269 明治ホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜4,803｜💰47.5万｜—｜⚠日程不明・🏠内需
- 2587 サントリー食品インターナショナル｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜5,233｜💰53.0万｜—｜⚠日程不明・🏠内需・🏠内需 🥫食品・日用品
- 2670 エービーシー・マート｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜3,301｜💰32.7万｜—｜📋カルテ窓 01/06(残16営業日)・🏠内需・🏠内需
- 2702 日本マクドナルドホールディングス｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜9,801｜💰100.2万｜—｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・🏠内需
- 9616 共立メンテナンス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜4,292｜💰41.1万｜—｜⚠日程不明・🏠内需
- 2875 東洋水産｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜11,685｜💰113.5万｜—｜⚠日程不明・📐進捗 上振れ 15.8%・🏠内需
- 9531 東京ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜7,068｜💰71.4万｜—｜⚠日程不明・🏠内需
- 9532 大阪ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜6,042｜💰61.4万｜—｜⚠日程不明・🏠内需
- 2810 ハウス食品グループ本社｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4,659｜💰48.9万｜—｜⚠日程不明・🏠内需
- 7630 壱番屋｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜1,239｜💰12.4万｜—｜📋カルテ窓 12/25(残10営業日)・🏠内需
- 4912 ライオン｜dm_momentum｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜2,398｜💰23.4万｜—｜⚠日程不明・🏠内需
- 8276 平和堂｜dm_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜2,616｜💰25.8万｜—｜📐進捗 遅れ -18.3%・🏠内需
- 9948 アークス｜dm_momentum/dm_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜3,650｜💰36.2万｜—｜📋カルテ窓 01/07(残17営業日)・🏠内需・🏠内需
- 9042 Hankyu Hanshin Holdings, Inc.｜dm_momentum/granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜5,016｜💰49.0万｜—｜⚠日程不明・🏠内需
- 9602 東宝｜dm_momentum｜⚠減速｜🔴過熱｜PASS｜1,885｜💰18.9万｜逆指値1896(上限1915) SL1781.3・乖離0.6%｜⚠業績基調が下向き（⚠減速）・📐進捗 遅れ -18.8%・🏠内需
  > 【業態】阪急系の邦画配給最大手。テレビ放送・動画配信に強み。不動産賃貸高収益。
  > 【いま】終値1,885円・直近5日-1.82%（材料未確認）
  > 【調子】⚠減速（0/13） — 減収・⚠減速・⚠進捗遅れ
  > 【水準】🔴過熱（0.0/7） — PER32.67倍・PEG—・52週92.1% ／ 💰単元18.9万円
  > 【戦略】当日高値超えの逆指値1896円で順張り参戦を検討。上限1915円・SL1781.3円目安
- 3391 Tsuruha Holdings Inc.｜dm_reversal/granville_tenkan｜🔥絶好調｜⚪妥当｜PASS｜2,520｜💰25.2万｜終値指値2520 SL2380｜📋カルテ窓 01/08(残18営業日)・🏠内需・ℹ相対強い RS20 5.1pt
  > 【業態】ドラッグストア大手。25年12月ウエルシアHDと経営統合。イオンが子会社化へ。
  > 【いま】終値2,520円・直近5日+0.96%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】⚪妥当（4.0/7） — PER27.54倍・PEG0.496・52週57.2% ／ 💰単元25.2万円
  > 【戦略】当日終値2520円の指値で反転を取りにいく。SL2380円（直近5日安値）
- 7419 Nojima Co.,Ltd.｜dm_reversal/granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,299｜💰13.2万｜—｜⚠日程不明・📐進捗 上振れ 31.8%・🏠内需
- 2730 Edion Corporation｜dm_reversal/granville_tenkan/granville_oshime｜⚡好調｜🟢値頃｜FAIL_INSEN｜2,537｜💰25.2万｜—｜⚠日程不明・📐進捗 上振れ 15.4%・🏠内需
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜2,341｜💰23.1万｜—｜⚠日程不明・🏠内需
- 3397 トリドールホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜4,992｜💰52.3万｜—｜⚠日程不明・📐進捗 遅れ -38.3%・🏠内需
- 7581 サイゼリヤ｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜8,090｜💰83.6万｜—｜📋カルテ窓 01/13(残20営業日)・🏠内需
- 3003 ヒューリック｜dm_reversal｜⚡好調｜⚪妥当｜PASS｜1,950｜💰19.5万｜終値指値1949.5 SL1905｜⚠日程不明・🏠内需
  > 【業態】不動産投資会社。都区内に好物件所有、物件多角化へ。私募ファンドも運用。
  > 【いま】終値1,950円・直近5日+0.54%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（4.0/7） — PER11.75倍・PEG1.190・52週69.5% ／ 💰単元19.5万円
  > 【戦略】当日終値1949.5円の指値で反転を取りにいく。SL1905円（直近5日安値）
- 4927 ポーラ・オルビスホールディングス｜dm_reversal/granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜1,442｜💰14.6万｜—｜⚠日程不明・📐進捗 上振れ 24.9%・🏠内需
- 8113 ユニ・チャーム｜dm_reversal｜✅順調｜🔴過熱｜PASS｜1,078｜💰10.8万｜終値指値1077.5 SL1058.5｜⚠日程不明・🏠内需
  > 【業態】衛生用品大手。生理用品、紙おむつで首位。ペットケア用品も。アジアに強み。
  > 【いま】終値1,078円・直近5日-1.10%（材料未確認）
  > 【調子】✅順調（4/13） — 税引前代替
  > 【水準】🔴過熱（1.0/7） — PER26.47倍・PEG3.439・52週68.4% ／ 💰単元10.8万円
  > 【戦略】当日終値1077.5円の指値で反転を取りにいく。SL1058.5円（直近5日安値）
- 9887 松屋フーズホールディングス｜dm_reversal｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜5,300｜💰53.0万｜—｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・🏠内需
- 3050 DCMホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜1,617｜💰16.3万｜—｜📋カルテ窓 01/08(残18営業日)・🏠内需
- 3099 三越伊勢丹ホールディングス｜dm_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜1,774｜💰18.1万｜—｜⚠日程不明・📐進捗 上振れ 12.6%・🏠内需
- 9021 西日本旅客鉄道｜dm_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜3,252｜💰31.5万｜—｜⚠日程不明・🏠内需
- 9022 東海旅客鉄道｜dm_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜4,380｜💰42.7万｜—｜⚠日程不明・📐進捗 上振れ 12.3%・🏠内需
- 3088 マツキヨココカラ＆カンパニー｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜2,874｜💰27.9万｜—｜⚠日程不明・🏠内需
- 7516 コーナン商事｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4,870｜💰49.0万｜—｜📋カルテ窓 01/12(残19営業日)・📐進捗 上振れ 18.4%・🏠内需
- 2002 日清製粉グループ本社｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜2,428｜💰24.0万｜—｜⚠日程不明・🏠内需
- 8218 コメリ｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4,045｜💰39.6万｜—｜⚠日程不明・🏠内需
- 3048 Bic Camera Inc.｜dm_reversal/granville_oshime｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜1,726｜💰17.7万｜—｜📋カルテ窓 01/13(残20営業日)・🏠内需
- 9936 Ohsho Food Service Corp.｜dm_reversal/granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜2,913｜💰29.3万｜—｜⚠日程不明・📐進捗 遅れ -29.0%・🏠内需・⚡材料後出し
- 2267 Yakult Honsha Co., Ltd.｜dm_reversal/granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜2,850｜💰27.9万｜—｜⚠日程不明・🏠内需
- 3086 J.フロント リテイリング｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜3,061｜💰30.4万｜—｜📋カルテ窓 12/25(残10営業日)・🏠内需
- 2695 くら寿司｜dm_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜1,596｜💰16.6万｜—｜📉決算反応日 12/11・📐進捗 遅れ -32.6%・🏠内需
- 8194 ライフコーポレーション｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜2,755｜💰27.2万｜—｜📋カルテ窓 01/12(残19営業日)・🏠内需
- 4704 トレンドマイクロ｜an_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜7,755｜💰85.3万｜—｜⚠日程不明・📐進捗 上振れ 12.0%・🧬アンソロ
- 408A iシェアーズ AI グローバル・イノベーション アクティブ ETF（ベストAI）｜an_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜219｜💰0.2万｜—｜⚠日程不明・🧬アンソロ
## 📡常駐観測（SR ユニバース）
- 5020 ENEOSホールディングス｜sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,163｜💰12.4万｜—｜⚠日程不明・📐進捗 上振れ 65.3%
- 5802 住友電気工業｜sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜1,423｜💰14.9万｜—｜⚠日程不明・📐進捗 上振れ 19.3%
- 6594 ニデック｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1,725｜💰15.8万｜—｜⚠日程不明・⚡材料後出し
- 7013 IHI｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2,668｜💰26.1万｜—｜⚠日程不明・📐進捗 上振れ 10.8%
- 7201 日産自動車｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜237｜💰2.3万｜—｜⚠日程不明
- 7011 三菱重工業｜sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3,017｜💰30.1万｜—｜⚠日程不明・📐進捗 上振れ 11.2%
- 8830 住友不動産｜sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3,537｜💰34.7万｜—｜⚠日程不明
- 1801 大成建設｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜11,435｜💰114.3万｜—｜⚠日程不明・📐進捗 上振れ 22.2%
- 8267 イオン｜sr_universe｜⚡好調｜⚪妥当｜PASS｜1,145｜💰11.4万｜発注対象外（📡常駐観測（提案なし））｜⚠日程不明・📐進捗 遅れ -10.8%
  > 【業態】総合小売大手。国内流通で首位。総合、食品スーパーが核、傘下に不動産・金融。
  > 【いま】終値1,145円・直近5日-2.14%（材料未確認）
  > 【調子】⚡好調（5/13） — ⚠進捗遅れ
  > 【水準】⚪妥当（3.0/7） — PER43.37倍・PEG2.244・52週3.1% ／ 💰単元11.4万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 5713 住友金属鉱山｜sr_universe｜⚡好調｜🟡やや割高｜FAIL_INSEN｜6,039｜💰64.6万｜—｜⚠日程不明
- 6301 小松製作所｜sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜5,848｜💰61.0万｜—｜⚠日程不明
- 7012 川崎重工業｜sr_universe｜✅順調｜💎割安｜FAIL_UWAHIGE｜1,804｜💰18.0万｜—｜⚠日程不明・📐進捗 上振れ 52.4%
- 6920 レーザーテック｜sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜36,360｜💰380.5万｜—｜⚠日程不明・📐進捗 遅れ -21.7%
- 8802 三菱地所｜sr_universe｜✅順調｜⚪妥当｜PASS｜4,017｜💰40.2万｜発注対象外（📡常駐観測（提案なし））｜⚠日程不明・📐進捗 上振れ 69.2%
  > 【業態】総合不動産の双璧で三菱グループ中核。丸の内・大手町で再開発やリノベ展開。
  > 【いま】終値4,017円・直近5日+0.85%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（3.0/7） — PER19.57倍・PEG1.674・52週30.8% ／ 💰単元40.2万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 3382 セブン&アイ・ホールディングス｜sr_universe｜⚠減速｜🔴過熱｜FAIL_INSEN｜2,202｜💰22.0万｜—｜📋カルテ窓 01/07(残17営業日)・📐進捗 上振れ 21.4%
- 3289 東急不動産ホールディングス｜sr_universe｜➖横ばい｜💎割安｜PASS｜1,185｜💰11.8万｜発注対象外（📡常駐観測（提案なし））｜⚠日程不明・📐進捗 遅れ -14.4%
  > 【業態】総合不動産大手。首都圏で住宅事業。商業ビルが収益源。リゾート開発、再エネ等。
  > 【いま】終値1,185円・直近5日+1.76%（材料未確認）
  > 【調子】➖横ばい（2/13） — ⚠減速・⚠進捗遅れ・⚠下期依存
  > 【水準】💎割安（6.0/7） — PER8.46倍・PEG0.948・52週6.6% ／ 💰単元11.8万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 1812 鹿島建設｜sr_universe｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜4,794｜💰46.8万｜—｜⚠日程不明・📐進捗 上振れ 25.0%
- 9603 エイチ・アイ・エス｜sr_universe｜⚠減速｜💎割安｜FAIL_INSEN｜997｜💰10.0万｜—｜🚨決算直前 12/11(残0営業日)・📐進捗 遅れ -22.2%・⚡材料後出し
- 8951 日本ビルファンド投資法人｜sr_universe｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜118,500｜💰11.4万｜—｜⚠日程不明
- 8952 ジャパンリアルエステイト投資法人｜sr_universe｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜106,000｜💰10.3万｜—｜⚠日程不明
- 8031 三井物産｜sr_universe｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜4,548｜💰46.3万｜—｜⚠日程不明
- 8316 三井住友フィナンシャルグループ｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜2,920｜💰31.1万｜—｜⚠日程不明
- 7182 ゆうちょ銀行｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜2,790｜💰30.0万｜—｜⚠日程不明
- 9433 KDDI｜sr_universe｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜2,862｜💰28.2万｜—｜⚠日程不明・⚡材料後出し
- 8306 三菱UFJフィナンシャル・グループ｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜3,059｜💰32.6万｜—｜⚠日程不明
- 8411 みずほフィナンシャルグループ｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜7,347｜💰79.5万｜—｜⚠日程不明
- 8591 オリックス｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜5,189｜💰54.6万｜—｜⚠日程不明
- 4519 中外製薬｜sr_universe｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜7,214｜💰73.3万｜—｜⚠日程不明
- 7741 HOYA｜sr_universe｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜PASS｜24,625｜💰246.2万｜発注対象外（📡常駐観測（提案なし））｜⚠日程不明
  > 【業態】眼鏡レンズと半導体用マスク基板が主力。HDD基板や医療関連、内視鏡に注力。
  > 【いま】終値24,625円・直近5日-3.49%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13） — 税引前代替
  > 【水準】⚪妥当（3.0/7） — PER—倍・PEG—・52週34.6% ／ 💰単元246.2万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8058 三菱商事｜sr_universe｜業績データ取得不可(売上予想非開示)｜🔴過熱｜FAIL_INSEN｜5,149｜💰52.9万｜—｜⚠日程不明
- 8601 大和証券グループ本社｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜1,630｜💰17.1万｜—｜⚠日程不明
- 8604 野村ホールディングス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜1,353｜💰14.1万｜—｜⚠日程不明
- 9501 東京電力ホールディングス｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜409｜💰4.1万｜—｜⚠日程不明
## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 9823 Mammy Mart Holdings Corporation｜12-11 18:00｜📌 「第１８回　惣菜・べんとうグランプリ２０２７」金賞を含め７品受賞！｜ゲート FAIL_INSEN
- 6264 Marumae Co., Ltd.｜12-11 17:59｜📌 コーポレート・ガバナンスに関する報告書 2026/12/11｜ゲート FAIL_UWAHIGE
- 3399 Maruchiyo Yamaokaya Corporation｜12-11 16:30｜📌 〔Summary〕Quarterly Non-consolidated Financial Statements｜ゲート FAIL_INSEN
- 3077 Horiifoodservice Co., Ltd.｜12-11 16:00｜📌 2026年11月期 月次売上速報（11月度）のお知らせ｜ゲート FAIL_INSEN
- 3399 Maruchiyo Yamaokaya Corporation｜12-11 16:00｜📌 [Summary] Financial Results for the Nine Months Ended October 31, 2026｜ゲート FAIL_INSEN
- 3399 Maruchiyo Yamaokaya Corporation｜12-11 16:00｜📊 2027年１月期　第３四半期決算短信〔日本基準〕（非連結）｜ゲート FAIL_INSEN
- 456A Human Made Inc.｜12-11 16:00｜📌 Summary of Consolidated Financial Results for the Nine Months Ended October 31, 2026 (Under Japanese GAAP)｜ゲート FAIL_UWAHIGE
- 456A Human Made Inc.｜12-11 16:00｜📌 Financial Results for 3Q FY27/1 (August to October 2026)｜ゲート FAIL_UWAHIGE
- 456A Human Made Inc.｜12-11 16:00｜📌 2027年1月期第3四半期決算説明資料｜ゲート FAIL_UWAHIGE
- 456A Human Made Inc.｜12-11 16:00｜📊 2027年１月期第３四半期決算短信〔日本基準〕(連結)｜ゲート FAIL_UWAHIGE
- 8410 Seven Bank, Ltd.｜12-11 16:00｜📌 Corporate Governance Report｜ゲート FAIL_INSEN
- 8934 Sun Frontier Fudousan Co., Ltd.｜12-11 16:00｜📌 日興アイ・アール「2026年度全上場企業ホームページ充実度ランキング」最優秀サイト（総合部門）選出のお知らせ｜ゲート FAIL_INSEN
- 9433 KDDI｜12-11 16:00｜📌 Notice Regarding Submission of “Improvement Status Report” to the Tokyo Stock Exchange｜ゲート FAIL_UWAHIGE
- 9433 KDDI｜12-11 16:00｜📌 東京証券取引所への「改善状況報告書」の提出に関するお知らせ｜ゲート FAIL_UWAHIGE
- 9603 エイチ・アイ・エス｜12-11 16:00｜📌 HISと大韓航空、グローバル路線拡大に向けた協業協定を締結｜ゲート FAIL_INSEN
- 9007 Odakyu Electric Railway Co., Ltd.｜12-11 15:56｜📌 コーポレート・ガバナンスに関する報告書 2026/12/11｜ゲート FAIL_UWAHIGE
- 6857 アドバンテスト｜12-11 15:31｜📌 Corporate Governance Report｜ゲート PASS_DOJI
- 3696 CERES INC.｜12-11 15:30｜📌 (Progress of Disclosure) Notice Regarding Achievement of Sustainability-Linked Loan Targets｜ゲート FAIL_INSEN
- 3696 CERES INC.｜12-11 15:30｜📌 （開示事項の経過）サステナビリティ・リンク・ローンの目標達成に関するお知らせ｜ゲート FAIL_INSEN
- 3696 CERES INC.｜12-11 15:30｜📌 Ceres Awarded Highest “A” Score in CDP 2026 Climate Change Assessment  Early Achievement of Sustainability-Linked Loan Target｜ゲート FAIL_INSEN
- 3696 CERES INC.｜12-11 15:30｜📌 CDP2026の気候変動分野で最高評価「Ａスコア」を獲得～サステナビリティ・リンク・ローンの目標を早期達成～｜ゲート FAIL_INSEN
- 3915 TerraSky Co., Ltd.｜12-11 15:30｜📌 Beyont Lists on the Tokyo Stock Exchange Growth Market｜ゲート FAIL_UWAHIGE
- 3915 TerraSky Co., Ltd.｜12-11 15:30｜📌 Beyont、東証グロース新規上場｜ゲート FAIL_UWAHIGE
- 4452 花王｜12-11 15:30｜📌 Transition to a Company with an Audit & Supervisory Committee｜ゲート FAIL_UWAHIGE
- 4452 花王｜12-11 15:30｜📌 監査等委員会設置会社への移行に関するお知らせ｜ゲート FAIL_UWAHIGE
- 446A Northsand, Inc.｜12-11 15:30｜📌 FY2027/1 Q3 Financial Results Presentation Material｜ゲート FAIL_INSEN
- 446A Northsand, Inc.｜12-11 15:30｜📌 2027年１月期第３四半期決算説明会資料｜ゲート FAIL_INSEN
- 446A Northsand, Inc.｜12-11 15:30｜📌 Non-consolidated Financial Results for the Third Quarter of the Fiscal Year Ending January 31, 2027 (Under Japanese GAAP)｜ゲート FAIL_INSEN
- 446A Northsand, Inc.｜12-11 15:30｜📊 2027年１月期 第３四半期決算短信〔日本基準〕(非連結)｜ゲート FAIL_INSEN
- 4755 Rakuten Group, Inc.｜12-11 15:30｜📌 法定事前開示書類(会社分割)（楽天トータルソリューションズ株式会社）｜ゲート PASS
- 4755 Rakuten Group, Inc.｜12-11 15:30｜📌 Notice Regarding the Shareholder Benefits Program for the 30th Fiscal Year｜ゲート PASS
- 4755 Rakuten Group, Inc.｜12-11 15:30｜📌 第30期 株主優待制度に関するお知らせ｜ゲート PASS
- 4755 Rakuten Group, Inc.｜12-11 15:30｜📌 Notice Regarding Business Succession Through Company Split (Simplified Absorption-Type Split)｜ゲート PASS
- 4755 Rakuten Group, Inc.｜12-11 15:30｜📌 会社分割（簡易吸収分割）による事業の承継に関するお知らせ｜ゲート PASS
- 593A Tier IV, Inc.｜12-11 15:30｜📌 農林水産省「令和８年度持続可能な食品等流通対策事業のうち物流生産性・食品アクセス向上推進事業」交付決定に関するお知らせ｜ゲート FAIL_INSEN
- 6080 M&A Capital Partners Co. Ltd.｜12-11 15:30｜📌 Notice Regarding the Finalization of Details of the Issuance of Share Acquisition Rights (Paid Stock Options)｜ゲート FAIL_INSEN
- 6080 M&A Capital Partners Co. Ltd.｜12-11 15:30｜📌 募集新株予約権（有償ストック・オプション）の発行内容確定に関するお知らせ｜ゲート FAIL_INSEN
- 6594 ニデック｜12-11 15:30｜📌 当社子会社の人事異動のお知らせ｜ゲート FAIL_UWAHIGE
- 6857 アドバンテスト｜12-11 15:30｜📌 コーポレート・ガバナンスに関する報告書 2026/12/11｜ゲート PASS_DOJI
- 8252 Marui Group Co., Ltd.｜12-11 15:30｜📌 CDP 最高評価『気候変動Aリスト』企業に5年連続、8度目の選定｜ゲート FAIL_UWAHIGE
- 9433 KDDI｜12-11 15:30｜📌 改善状況報告書｜ゲート FAIL_UWAHIGE
- 9603 エイチ・アイ・エス｜12-11 15:30｜📌 Notice Concerning Differences Between Consolidated Financial Forecasts and Actual Consolidated Financial Results for the Fiscal Year Ended Oct 31 2026｜ゲート FAIL_INSEN
- 9603 エイチ・アイ・エス｜12-11 15:30｜📌 Notice Concerning the Recording of Extraordinary Losses｜ゲート FAIL_INSEN
- 9603 エイチ・アイ・エス｜12-11 15:30｜📌 [Summary]Consolidated Financial Results for the Fiscal Year Ended October 31, 2026(Under Japanese GAAP)｜ゲート FAIL_INSEN
- 9603 エイチ・アイ・エス｜12-11 15:30｜📊 2026年10月期 決算短信〔日本基準〕（連結）｜ゲート FAIL_INSEN
- 9603 エイチ・アイ・エス｜12-11 15:30｜📌 特別損失の計上に関するお知らせ｜ゲート FAIL_INSEN
- 9603 エイチ・アイ・エス｜12-11 15:30｜📌 2026年10月期の連結業績予想と実績値との差異に関するお知らせ｜ゲート FAIL_INSEN
- 9603 エイチ・アイ・エス｜12-11 15:00｜📌 HIS、初夢フェア2027開催｜ゲート FAIL_INSEN
- 9936 Ohsho Food Service Corp.｜12-11 15:00｜📌 2026年冬休み「お子様弁当」を全国の子ども食堂等に無償提供（2021年夏休みから取り組みを開始し、今回で17回目の実施）｜ゲート FAIL_INSEN
## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&page=1〜40（12/10 20:00〜12/11 掲載分・base_day 以前）・フォールバックなし・①-9へ引き渡し 5件（recalc_queue 新規）
- 📊 3399 山岡家｜12-11 16:00｜2027年１月期　第３四半期決算短信〔日本基準〕（非連結）
- 📊 446A ノースサンド｜12-11 15:30｜2027年１月期 第３四半期決算短信〔日本基準〕(非連結)
- 📊 456A ヒュマメイド｜12-11 16:00｜2027年１月期第３四半期決算短信〔日本基準〕(連結)
- 📊 9556 イントループ｜12-11 11:30｜2027年７月期 第１四半期決算短信［日本基準］（連結）
- 📊 9603 ＨＩＳ｜12-11 15:30｜2026年10月期 決算短信〔日本基準〕（連結）
- 📌 147A ソラコム｜12-11 13:00｜Responses to Frequently Asked Questions Regarding IR (How to Read Recurring Revenue and KPIs - ARPA, Paying Accounts and NRR)
- 📌 147A ソラコム｜12-11 13:00｜IRに関するよくあるご質問とご回答 （リカーリング収益とKPI（ARPA、課金アカウント数、NRR）の見方について）
- 📌 147A ソラコム｜12-11 11:00｜AIボットサービス「Wisora」、管理コンソールへのログインが多要素認証（MFA）に対応
- 📌 3077 ホリイフード｜12-11 16:00｜2026年11月期 月次売上速報（11月度）のお知らせ
- 📌 3399 山岡家｜12-11 16:30｜〔Summary〕Quarterly Non-consolidated Financial Statements
- 📌 3399 山岡家｜12-11 16:00｜[Summary] Financial Results for the Nine Months Ended October 31, 2026
- 📌 3696 セレス｜12-11 15:30｜(Progress of Disclosure) Notice Regarding Achievement of Sustainability-Linked Loan Targets
- 📌 3696 セレス｜12-11 15:30｜（開示事項の経過）サステナビリティ・リンク・ローンの目標達成に関するお知らせ
- 📌 3696 セレス｜12-11 15:30｜Ceres Awarded Highest “A” Score in CDP 2026 Climate Change Assessment  Early Achievement of Sustainability-Linked Loan Target
- 📌 3696 セレス｜12-11 15:30｜CDP2026の気候変動分野で最高評価「Ａスコア」を獲得～サステナビリティ・リンク・ローンの目標を早期達成～
- 📌 3696 セレス｜12-11 11:00｜日経サステナブル総合調査「SDGs経営編」において3.5つ星に認定～事業を通じた社会課題解決とESG経営の取り組みが高く評価～
- 📌 3915 テラスカイ｜12-11 15:30｜Beyont Lists on the Tokyo Stock Exchange Growth Market
- 📌 3915 テラスカイ｜12-11 15:30｜Beyont、東証グロース新規上場
- 📌 436A サイバＳＯＬ｜12-11 10:00｜2027年4月期 第2四半期決算説明会 動画・書き起こし記事公開のお知らせ
- 📌 4452 花王｜12-11 15:30｜Transition to a Company with an Audit & Supervisory Committee
- 📌 4452 花王｜12-11 15:30｜監査等委員会設置会社への移行に関するお知らせ
- 📌 446A ノースサンド｜12-11 15:30｜FY2027/1 Q3 Financial Results Presentation Material
- 📌 446A ノースサンド｜12-11 15:30｜2027年１月期第３四半期決算説明会資料
- 📌 446A ノースサンド｜12-11 15:30｜Non-consolidated Financial Results for the Third Quarter of the Fiscal Year Ending January 31, 2027 (Under Japanese GAAP)
- 📌 4502 武田｜12-11 07:30｜Takeda Aims to Lead in Core Therapeutic Areas and Deliver Top-Tier Growth by 2032 (2/2)
- 📌 4502 武田｜12-11 07:30｜2032年までに重点疾患領域でリーダーシップを確立し業界トップクラスの成長を実現へ（２／２）
- 📌 4502 武田｜12-11 07:30｜Takeda Aims to Lead in Core Therapeutic Areas and Deliver Top-Tier Growth by 2032 (1/2)
- 📌 4502 武田｜12-11 07:30｜2032年までに重点疾患領域でリーダーシップを確立し業界トップクラスの成長を実現へ（１／２）
- 📌 456A ヒュマメイド｜12-11 16:00｜Summary of Consolidated Financial Results for the Nine Months Ended October 31, 2026 (Under Japanese GAAP)
- 📌 456A ヒュマメイド｜12-11 16:00｜Financial Results for 3Q FY27/1 (August to October 2026)
- 📌 456A ヒュマメイド｜12-11 16:00｜2027年1月期第3四半期決算説明資料
- 📌 4755 楽天グループ｜12-11 15:30｜法定事前開示書類(会社分割)（楽天トータルソリューションズ株式会社）
- 📌 4755 楽天グループ｜12-11 15:30｜Notice Regarding the Shareholder Benefits Program for the 30th Fiscal Year
- 📌 4755 楽天グループ｜12-11 15:30｜第30期 株主優待制度に関するお知らせ
- 📌 4755 楽天グループ｜12-11 15:30｜Notice Regarding Business Succession Through Company Split (Simplified Absorption-Type Split)
- 📌 4755 楽天グループ｜12-11 15:30｜会社分割（簡易吸収分割）による事業の承継に関するお知らせ
- 📌 593A ティアフォー｜12-11 15:30｜農林水産省「令和８年度持続可能な食品等流通対策事業のうち物流生産性・食品アクセス向上推進事業」交付決定に関するお知らせ
- 📌 6080 Ｍ＆Ａキャピ｜12-11 15:30｜Notice Regarding the Finalization of Details of the Issuance of Share Acquisition Rights (Paid Stock Options)
- 📌 6080 Ｍ＆Ａキャピ｜12-11 15:30｜募集新株予約権（有償ストック・オプション）の発行内容確定に関するお知らせ
- 📌 6264 マルマエ｜12-11 17:59｜コーポレート・ガバナンスに関する報告書 2026/12/11
- 📌 6594 ニデック｜12-11 15:30｜当社子会社の人事異動のお知らせ
- 📌 6613 ＱＤレーザ｜12-11 10:10｜Regarding Certain Media Reports in Taiwan
- 📌 6613 ＱＤレーザ｜12-11 10:10｜台湾における一部報道について
- 📌 6857 アドテスト｜12-11 15:31｜Corporate Governance Report
- 📌 6857 アドテスト｜12-11 15:30｜コーポレート・ガバナンスに関する報告書 2026/12/11
- 📌 7581 サイゼリヤ｜12-11 11:42｜コーポレート・ガバナンスに関する報告書 2026/12/04
- 📌 8159 立花エレ｜12-11 11:00｜Notice Concerning Publication of the FY2027 Second Quarter Financial Results Briefing Transcript and Archived Video
- 📌 8159 立花エレ｜12-11 11:00｜2027年３月期第２四半期決算説明会書き起こし記事並びに動画公開のお知らせ
- 📌 8252 丸井Ｇ｜12-11 15:30｜CDP 最高評価『気候変動Aリスト』企業に5年連続、8度目の選定
- 📌 8410 セブン銀｜12-11 16:00｜Corporate Governance Report
- 📌 8410 セブン銀｜12-11 12:52｜コーポレート・ガバナンスに関する報告書 2026/12/11
- 📌 8601 大和｜12-11 10:00｜宮崎県「新たな就農体制整備に関する調査・分析業務」の受託について
- 📌 8934 サンフロ不｜12-11 16:00｜日興アイ・アール「2026年度全上場企業ホームページ充実度ランキング」最優秀サイト（総合部門）選出のお知らせ
- 📌 9007 小田急｜12-11 15:56｜コーポレート・ガバナンスに関する報告書 2026/12/11
- 📌 9008 京王｜12-11 10:00｜Notice Concerning the Completion of Filing of the Semiannual Securities Report for the Fiscal Year Ending March 2027
- 📌 9008 京王｜12-11 10:00｜2027年３月期半期報告書の提出完了に関するお知らせ
- 📌 9433 ＫＤＤＩ｜12-11 16:00｜Notice Regarding Submission of “Improvement Status Report” to the Tokyo Stock Exchange
- 📌 9433 ＫＤＤＩ｜12-11 16:00｜東京証券取引所への「改善状況報告書」の提出に関するお知らせ
- 📌 9433 ＫＤＤＩ｜12-11 15:30｜改善状況報告書
- 📌 9556 イントループ｜12-11 11:30｜Financial Results for the First Quarter (Q1) of  the Fiscal Year Ending July 2027
- 📌 9556 イントループ｜12-11 11:30｜Summary of Financial Results  for the First Quarter of the Fiscal Year Ending July 31, 2027
- 📌 9556 イントループ｜12-11 11:30｜FY27/7 Q1 第１四半期決算説明資料
- 📌 9603 ＨＩＳ｜12-11 16:00｜HISと大韓航空、グローバル路線拡大に向けた協業協定を締結
- 📌 9603 ＨＩＳ｜12-11 15:30｜Notice Concerning Differences Between Consolidated Financial Forecasts and Actual Consolidated Financial Results for the Fiscal Year Ended Oct 31 2026
- 📌 9603 ＨＩＳ｜12-11 15:30｜Notice Concerning the Recording of Extraordinary Losses
- 📌 9603 ＨＩＳ｜12-11 15:30｜[Summary]Consolidated Financial Results for the Fiscal Year Ended October 31, 2026(Under Japanese GAAP)
- 📌 9603 ＨＩＳ｜12-11 15:30｜特別損失の計上に関するお知らせ
- 📌 9603 ＨＩＳ｜12-11 15:30｜2026年10月期の連結業績予想と実績値との差異に関するお知らせ
- 📌 9603 ＨＩＳ｜12-11 15:00｜HIS、初夢フェア2027開催
- 📌 9678 カナモト｜12-11 13:31｜Corporate Governance Reports 2026
- 📌 9678 カナモト｜12-11 13:31｜コーポレート・ガバナンスに関する報告書 2026/12/11
- 📌 9678 カナモト｜12-11 13:00｜[Updated] Fiscal Year Ended October 31, 2026 Financial Statements Bulletin (Japan GAAP)
- 📌 9823 マミーマート｜12-11 18:00｜「第１８回　惣菜・べんとうグランプリ２０２７」金賞を含め７品受賞！
- 📌 9936 王将フード｜12-11 15:00｜2026年冬休み「お子様弁当」を全国の子ども食堂等に無償提供（2021年夏休みから取り組みを開始し、今回で17回目の実施）
- 📌 9936 王将フード｜12-11 13:00｜[Delayed]Results of Operations for the Second Quarter of the Fiscal Year Ending March 31, 2027
## 総当りゲート
- 5手法・スキャン｜PASS 19: 7678 5741 9627 3349 7157 4755 3205 3932 6752 6971 6643 9984 9201 9020 9202 9602 3391 3003 8113
- 5手法・スキャン｜PASS_DOJI 4: 8386 2782 6969 6857
- 5手法・スキャン｜FAIL_UWAHIGE 76: 3374 5136 6862 7637 6264 421A 135A 3915 4286 4771 6387 3556 9554 7409 9560 4743 4238 1960 6238 6474 3186 6952 6914 7261 3116 7004 7545 1968 8233 8923 3279 9024 4095 5201 4043 8966 9008 6141 9962 1980 6016 9434 6834 4062 8035 6613 4182 6762 6981 7735 5208 1982 9432 6146 6723 4502 4452 8766 6963 5367 7203 2914 3028 2801 2269 2587 2670 4912 4927 3050 9021 9022 3088 2002 3048 8194
- 5手法・スキャン｜FAIL_INSEN 153: 4249 6167 6998 6570 7480 4434 8704 212A 5537 6418 147A 3675 6071 4377 9556 4053 146A 4058 558A 8151 4441 3798 6943 7685 8336 9107 3498 8346 4188 4061 8393 4887 8919 4633 9621 9037 4784 6432 1911 3769 3291 1663 4272 6080 4975 5021 3097 9301 9069 9336 6277 4768 1662 2726 6412 9065 9303 4776 6463 9468 2685 8508 3038 6460 7821 6379 4967 8399 9166 7389 8343 4324 8359 8600 7173 8304 319A 8032 8616 8698 3131 9308 4180 3994 2331 3091 6850 7747 9048 4063 6505 6367 7433 6779 6227 8159 6758 6501 2802 3407 4307 7832 4684 4568 9983 9843 8309 4716 5401 7267 4005 4661 1605 8795 4478 4689 4911 4680 7550 3197 9861 8282 9143 2809 1878 3092 3087 2229 2702 9616 2875 9531 9532 2810 7630 8276 9948 9042 7419 2730 9064 3397 7581 9887 3099 7516 8218 9936 2267 3086 2695 4704 408A
- グランビル｜PASS 8: 3231 8801 9404 7649 9605 4417 3377 5599
- グランビル｜PASS_DOJI 3: 436A 7083 3909
- グランビル｜FAIL_UWAHIGE 33: 6013 8012 1938 1941 2502 4091 1820 2264 1925 7988 4204 8252 9007 1969 2432 8425 5101 4543 3765 7970 456A 1762 7947 9678 9824 8255 2004 5027 7713 7609 5256 8070 4240
- グランビル｜FAIL_INSEN 99: 4587 5411 9279 3252 6482 141A 3402 8697 4023 2429 3569 7944 7716 8934 5930 9882 9513 9031 5423 7239 9045 9823 5461 9003 4528 1928 9025 6072 9869 2001 7181 3401 4041 4406 4888 4994 9344 4611 3053 446A 9551 3864 7846 8173 7537 153A 4919 4544 8410 3547 2602 2326 3479 4228 9470 4373 3661 6533 3399 9889 4343 7504 5133 6196 2664 3697 4933 4686 7976 8153 7360 4616 3753 3696 8050 150A 4431 5033 9104 4937 428A 6184 4040 3763 6638 7213 4667 6904 4052 4418 4396 4849 4884 3858 3845 3565 4192 3077 4840
- 変化点｜PASS 1: 4368
- 変化点｜FAIL_UWAHIGE 4: 5803 6866 6136 9218
- 変化点｜FAIL_INSEN 12: 265A 7695 7318 8084 5590 593A 6597 6284 4071 4493 4375 3993
- 常駐観測・不明｜PASS 4: 8267 8802 3289 7741
- 常駐観測・不明｜FAIL_UWAHIGE 15: 6594 7013 7201 7011 8830 1801 6301 7012 6920 1812 8951 8952 9433 4519 9501
- 常駐観測・不明｜FAIL_INSEN 14: 5020 5802 5713 3382 9603 8031 8316 7182 8306 8411 8591 8058 8601 8604
- 除籍（first_seen から30暦日超・SBIグループ登録解除候補）19件: 8804 東京建物、4286 CL Holdings Inc.、5821 Hirakawa Hewtech Corp.、9006 Keikyu Corporation、4554 Fuji Pharma Co., Ltd.、8803 Heiwa Real Estate Co., Ltd.、9956 Valor Holdings Co., Ltd.、4540 Tsumura & Co.、4258 AMIYA Corporation、4498 Cybertrust Japan Co.Ltd.、6317 Kitagawa Corporation、3850 INTRAMART CORPORATION、6676 BUFFALO INC.、6918 アバールデータ、2760 東京エレクトロンデバイス、4165 PLAID Inc.、4011 Headwaters Co.,Ltd、4488 AI inside Inc.、4475 Hennge K.K.
- 再登録（30暦日超だが当夜再指名のため first_seen を当夜に更新）: 153A、3131、593A
## 機械詳細
- 検知内訳: 候補 59銘柄（新規 17・再登録 3）・プール 444（前夜 446）・評価 445（プール 444＋前夜提案の除籍銘柄 1）・SKIP 0・除籍 19・未マージPR由来 0（直近24hのリモートブランチは main と本作業ブランチのみ）
- log 追記 1件（2026-12-11）・gate_history: gate_history/2026-12-11.json 新規作成（verdicts 445／nominations 59）
- ヘッドライン: PASS 39件すべてに付与（抜粋なし）・群別 method11/scan12/granville11/changepoint1/universe4
- grades.json 1271銘柄/755KB・業種PER中央値 29業種
- method_score 保持 35件／null 410件
- kabutan 新規取得: 決算ページ 41件（発表日履歴・次回決算日）・トップページ 1/50件（打ち切り0）・profile_cache 本夜追加 0・業種埋め戻し 0（残り 1）・業態「未取得」で出た件数 0
- earnings_log 本夜追記 5／リターン補完 20／日足なし未補完 326・gyoseki history 退避 0（再計算なし）
- pool_bars.json 447銘柄/385KB（1306 を含む）
- 鮮度ゲート: 鮮度切れ除外 7件・nom_age分布 0-2:144/3-10:193/11+:108・last_seen欠損 0件
- 業種 付与済み 430／未付与 15
- トレンド文脈: ctx {'レンジ': 231, '合致': 56, '不一致': 95, '不一致（長期下向き）': 62, '判定不能': 1}・PASS のうち合致 5件・形態付き 222件
- 3日ルール: 判定2銘柄・streak≥3 0・streak=2 0・判定不可0
- 業種別PER中央値: 算出 29業種・sec_per_med を写せた銘柄 416件
- 開示の分類別件数（プール照合）: 📌70・📊5
- 熟成由来の候補 0件（watchlist triggered なし）
- 権利情報: rights_cache 総数 506・本夜 配当更新 0件／優待取得 0件（T+1/T+2 は権利日に当たらず・保有分は 90 日以内に取得済み）
- 次回決算日: 付与 279件（一覧 161／kabutan 0／cache 114／前夜値 4）・前年同期発表日 付与 831件・earnings_calendar.json 1278銘柄/201KB
- STEP 4.8 週末ブリーフ: 実行（week_open=true）
- 提案の位置判定: ⏸位置不適 4件・⏸トラップ疑い 1・RS 劣後 1／相対強い 2
- スキャン由来: 収集 ai1/sr0/dm1/an0・常駐観測 82銘柄（除籍適用なし）
- master.json の変更行数: +9327/-9872（W=2）
