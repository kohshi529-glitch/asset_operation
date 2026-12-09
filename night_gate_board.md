# 夜間ゲート 2026-12-09
## サマリー
- 評価 463 / PASS 126（PASS_DOJI 4）/ 発注可能提案 72件 / 市場: 軟調
- 実行モード: 通常（2026-12-09 水 営業日・翌 2026-12-10 木 営業日）/ base_day 2026-12-09 / week_open false
- 📆 翌営業日 12/10: FOMC明け（T+2 12/11: メジャーSQ）
- 📑指数: 低減対象 提案10件／PASS15件／プール60件・新規採用 9件（index_flags 2026-10-07 公表分）・次の低減日 01/29 第2回/8（10営業日超先のため予告なし）
- 業績グレードはキャッシュ値（当夜の 📢📉📊 は recalc_queue で ①-9 へ引き渡し・本夜は再計算なし）。値頃感は PASS/PASS_DOJI を当日終値で再計算
## 検証結果
- V1: ✅ proposals 72＝results entry_price 72＝模擬行 72＝通知母数 72
- V2: ✅ PASS+DOJI 130＝提案 72＋除外 47＋常駐観測 11・order_status null 0件
- V3: ✅ code重複 0件
- V4: ✅ 既存 static 変更 0件（valuation_cache 不変）
- V5: ✅ 変更キー ['earnings_log', 'gyoseki_cache', 'night_gate', 'pipeline', 'profile_cache', 'rights_cache']・night_gate 内 ['log', 'pool', 'recalc_queue', 'results']・pipeline.runs ['night_gate']・profile_cache 既存書換 0・gyoseki_cache 変更 11件（next_earnings のみ）
- V6: ✅ 絵文字不整合 0件
- V7: ✅ 必須セクション存在・week_open=false
- V8: ✅ 模擬行 72行: ｜後ろ空・単元記載・カンマなし
- V9: ✅ gate_history/2026-12-09.json 新規作成・一致 True
- V10: ✅ base_day 4箇所 ['2026-12-09']
- V11: ✅ master.json +16268/-16545（W=2 往復一致・.new 経由で差し替え） — 5,000行超。results（評価463件）の全置換を除いた変更は 479行で全体再フォーマットではない（W 往復一致・V5 で他キー不変を確認）
- V12: ✅ (a)True (b)True (c)True
- V13: ✅ grades 1269銘柄（和集合 1269）/753KB・20キー True・nx一致 True・業種中央値再計算一致 True・gyf/trp型 True・pg範囲内 True
- V14: ✅ 出所不明 0・写し違い 0・保持 71件 {'kenmo_momentum': 17, 'stf_kakuhen': 5, 'choruko_reversal': 22, 'sr_reversal': 5, 'dm_reversal': 13, 'dm_momentum': 3, 'granville_tenkan': 1, 'granville_oshime': 5}／null 392件
- V15: ✅ PASS 130件中 130件付与・5キー True・4項目に未取得/取得不可 0件（業績キャッシュのグレード値そのものが「取得不可」の 11件はグレード欠損の表示であり組み立て不具合ではない）
- V16: ✅ 📊 当夜 1件（追記 1）・grade_before は再計算前（再計算なし）・history最大 3・earnings_log 514件
- V17: ✅ pool_bars 465銘柄・先読みゼロ True・保有2銘柄すべて収録 True・3日ルール判定 2/判定不可 0
- V18: ✅ 鮮度切れ 37件すべて nom_age>10・誤除外0・全件 nom_age 保持
- V19: ✅ verdicts 463＝評価 463・ctx {'不一致': 109, 'レンジ': 228, '不一致（長期下向き）': 62, '合致': 63, '判定不能': 1}・nominations 87＝last_seen当夜 87（新規 15）
- V20: ✅ 1272銘柄・nx非null 281・hist有 1205・pxd 816・199KB・(c)True (d)True (e)True
- V21: ✅ recent_pass 572銘柄・出所あり True・保有情報不使用（保有のみ銘柄の混入 0件）
- V22: ✅ PASS_DOJI 4件 規則どおり True・⏸位置不適の条件成立/✅誤通過0 True・トラップ True・RS20 付与 463/463・RSタグ整合 True
## 保有アラート
- 保有2銘柄・アラート7件（詳細は通知）
## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 572・日程不明（❓）497・🚨5／📉2／⏰14／📋14（保有情報は使っていない）
- 🚨決算直前 12/10(残1営業日) 1928 積水ハウス｜最後の提案 12/04（momentum 3389・⏸位置不適(25MA下 -3.52%／52週 30.0%)）｜当夜 FAIL_UWAHIGE
- 🚨決算直前 12/10(残1営業日) 2695 くら寿司｜最後の提案 12/04（reversal 1697・✅即時可）｜当夜 PASS
- 🚨決算直前 12/10(残1営業日) 9627 Ain Holdings Inc.｜最後の提案 12/04（reversal 5190・✅即時可）｜当夜 FAIL_UWAHIGE
- 🚨決算直前 12/09(残0営業日) 7678 ASAKUMA CO.,LTD.｜最後の提案 12/01（momentum 4360・✅即時可）｜当夜 FAIL_INSEN
- 🚨決算直前 12/10(残1営業日) 3491 ＧＡ　ｔｅｃｈｎｏｌｏｇｉｅｓ（ＧＡテクノ）｜最後の提案 11/27（momentum 1471・⏸位置不適(52週 27.4%)）｜当夜 評価外
- 📉決算反応日 12/09 6387 SAMCO, Inc.｜最後の提案 12/03（momentum 6730・⏸位置不適(52週 22.1%)）｜当夜 FAIL_INSEN
- 📉決算反応日 12/09 9824 泉州電業｜最後の提案 11/11（momentum 7880・⏸位置不適(25MA下 -2.36%)）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/15(残4営業日) 4431 Smaregi, Inc.｜最後の提案 12/09（reversal 3165・✅即時可）｜当夜 PASS
- ⏰決算 12/15(残4営業日) 9279 GIFT HOLDINGS INC.｜最後の提案 12/09（momentum 2430・⏸位置不適(25MA下 -3.53%)）｜当夜 PASS
- ⏰決算 12/15(残4営業日) 212A FIT EASY Inc.｜最後の提案 12/08（momentum 2868・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/15(残4営業日) 5136 tripla Co.,Ltd.｜最後の提案 12/08（momentum 2702・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/14(残3営業日) 9166 GENDA Inc.｜最後の提案 12/08（reversal 589・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/11(残2営業日) 9556 INTLOOP, Inc.｜最後の提案 12/08（momentum 1741・⏸位置不適(25MA下 -0.76%／52週 11.6%)）｜当夜 FAIL_INSEN
- ⏰決算 12/14(残3営業日) 3038 Kobe Bussan Co., Ltd.｜最後の提案 12/07（reversal 2773.5・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/11(残2営業日) 446A ノースサンド｜最後の提案 12/03（oshime 2550.5・⏳待機: 到達まで乖離-9.9%）｜当夜 FAIL_INSEN
- ⏰決算 12/11(残2営業日) 456A Human Made Inc.｜最後の提案 12/02（oshime 1969・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/15(残4営業日) 3565 Ascentech KK｜最後の提案 11/24（reversal 425・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/11(残2営業日) 6336 石井表記｜最後の提案 11/17（reversal 1164・✅即時可）｜当夜 評価外
- ⏰決算 12/16(残5営業日) 8975 Ichigo Office REIT Investment Corporation｜最後の提案 11/16（reversal 88800・✅即時可）｜当夜 評価外
- ⏰決算 12/11(残2営業日) 218A Liberaware｜最後の提案 11/11（changepoint 830・✅即時可）｜当夜 評価外
- ⏰決算 12/14(残3営業日) 460A ＢＲＡＮＵ｜最後の提案 11/11（reversal 1098・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/05(残17営業日) 3186 Nextage Co., Ltd.｜最後の提案 12/09（reversal 2399・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/07(残19営業日) 428A Cypress Holdings Co., Ltd.｜最後の提案 12/08（reversal 1418・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/25(残12営業日) 6264 Marumae Co., Ltd.｜最後の提案 12/08（momentum 1463・⏸位置不適(52週 23.5%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 12/25(残12営業日) 8233 Takashimaya Company, Limited｜最後の提案 12/08（reversal 2064.5・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/06(残18営業日) 2670 エービーシー・マート｜最後の提案 12/07（momentum 3274・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/28(残13営業日) 2685 AND ST HD Co.Ltd.｜最後の提案 12/07（momentum 2918・⏳確認足待ち）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 12/25(残12営業日) 7630 壱番屋｜最後の提案 12/07（momentum 1242・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/08(残20営業日) 3391 Tsuruha Holdings Inc.｜最後の提案 12/04（momentum 2515・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/07(残19営業日) 7649 Sugi Holdings Co.,Ltd.｜最後の提案 12/04（momentum 1364・⏸位置不適(25MA下 -0.9%／52週 20.5%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/07(残19営業日) 9948 アークス｜最後の提案 12/04（momentum 3705・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 12/24(残11営業日) 8276 平和堂｜最後の提案 12/02（momentum 2670・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/07(残19営業日) 8016 オンワード HD｜最後の提案 11/19（momentum 792・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/06(残18営業日) 3612 WORLD CO.,LTD.｜最後の提案 11/16（reversal 1522・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/07(残19営業日) 6323 ローツェ｜最後の提案 11/11（reversal 3365・✅即時可）｜当夜 評価外
## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-12-08 の提案 141件 → 約定 108・不約定 33・判定不能 0（判定日 12/09）
- 3374 momentum 注文1820 → 約定 1820・終値 1820（+0.00%）
- 6570 momentum 注文3420 → 約定 3420・終値 3545（+3.65%）
- 6862 momentum 注文3035 → 約定 3035・終値 2928（-3.53%）
- 7685 reversal 注文2088 → 約定 2062・終値 2070（+0.39%）
- 8336 reversal 注文2337 → 約定 2312・終値 2288（-1.04%）
- 3915 momentum 注文2054 → 約定 2054・終値 2085（+1.51%）
- 8346 reversal 注文798 → 約定 783・終値 777（-0.77%）
- 9962 momentum 注文3795 → 約定 3795・終値 3837（+1.11%）
- 147A momentum 注文1072 → 約定 1072・終値 1070（-0.19%）
- 3675 momentum 注文539 → 約定 539・終値 538（-0.19%）
- 6474 reversal 注文984 → 約定 961・終値 977（+1.66%）
- 3186 reversal 注文2412 → 約定 2374・終値 2399（+1.05%）
- 6914 reversal 注文2948 → 約定 2898・終値 2913（+0.52%）
- 6071 momentum 注文851 → 約定 851・終値 846（-0.59%）
- 5741 reversal 注文1605 → 約定 1605・終値 1626（+1.31%）
- 146A momentum 注文3070 → 約定 3070・終値 3055（-0.49%）
- 8386 reversal 注文2462 → 約定 2412・終値 2404（-0.33%）
- 8388 reversal 注文1654 → 約定 1636・終値 1607（-1.77%）
- 4771 momentum 注文3035 → 約定 3035・終値 3055（+0.66%）
- 4258 momentum 注文7900 → 約定 7900・終値 8050（+1.90%）
- 8393 reversal 注文2131 → 約定 2091・終値 2069（-1.05%）
- 5821 momentum 注文3555 → 約定 3555・終値 3540（-0.42%）
- 7004 reversal 注文987 → 約定 974・終値 979（+0.51%）
- 9554 momentum 注文1604 → 約定 1604・終値 1585（-1.18%）
- 8919 reversal 注文2861 → 約定 2830・終値 2848（+0.64%）
- 4633 reversal 注文2512 → 約定 2500・終値 2500（+0.00%）
- 8151 momentum 注文1875 → 約定 1875・終値 1879（+0.21%）
- 9621 reversal 注文3145 → 約定 3115・終値 3175（+1.93%）
- 1980 momentum 注文3460 → 約定 3460・終値 3475（+0.43%）
- 1968 reversal 注文2305 → 約定 2273・終値 2309（+1.58%）
- 6016 momentum 注文10300 → 約定 10300・終値 10350（+0.49%）
- 6432 reversal 注文7040 → 約定 6920・終値 7000（+1.16%）
- 8233 reversal 注文2064.5 → 約定 2055・終値 2070（+0.73%）
- 3291 reversal 注文1930 → 約定 1930・終値 1945（+0.78%）
- 1663 reversal 注文1886 → 約定 1877・終値 1874（-0.16%）
- 4272 reversal 注文1870 → 約定 1852.5・終値 1863（+0.57%）
- 6080 reversal 注文4080 → 約定 4045・終値 4155（+2.72%）
- 4975 reversal 注文5310 → 約定 5220・終値 5230（+0.19%）
- 6167 momentum 注文1155 → 約定 1155・終値 1153（-0.17%）
- 1662 reversal 注文1531 → 約定 1529・終値 1528（-0.07%）
- 4095 reversal 注文1720 → 約定 1704・終値 1715（+0.65%）
- 4043 reversal 注文3649 → 約定 3579・終値 3632（+1.48%）
- 7821 reversal 注文1896 → 約定 1896・終値 1912（+0.84%）
- 9166 reversal 注文589 → 約定 581・終値 590（+1.55%）
- 7389 reversal 注文1468 → 約定 1440・終値 1418（-1.53%）
- 8343 reversal 注文1259 → 約定 1236・終値 1218（-1.46%）
- 8399 reversal 注文2378 → 約定 2348・終値 2323（-1.06%）
- 8359 reversal 注文2173 → 約定 2151・終値 2134（-0.79%）
- 8600 reversal 注文887 → 約定 877・終値 869（-0.91%）
- 3932 momentum 注文1528 → 約定 1543・終値 1607（+4.15%）
- 7173 reversal 注文1264 → 約定 1252・終値 1246（-0.48%）
- 7157 reversal 注文1162 → 約定 1153・終値 1140（-1.13%）
- 7184 reversal 注文2704 → 約定 2673・終値 2656（-0.64%）
- 4755 reversal 注文528.9 → 約定 526.6・終値 541.6（+2.85%）
- 8616 reversal 注文705 → 約定 699・終値 690（-1.29%）
- 8698 reversal 注文539 → 約定 537・終値 537（+0.00%）
- 6834 reversal 注文4250 → 約定 4135・終値 4275（+3.39%）
- 4062 reversal 注文5917 → 約定 5717・終値 5728（+0.19%）
- 8035 reversal 注文8783 → 約定 8344・終値 8078（-3.19%）
- 7433 reversal 注文1552 → 約定 1541・終値 1543（+0.13%）
- 5401 reversal 注文695.2 → 約定 692・終値 688.2（-0.55%）
- 6779 reversal 注文1861 → 約定 1781・終値 1824（+2.41%）
- 6762 reversal 注文2465.5 → 約定 2419.5・終値 2464（+1.84%）
- 6963 reversal 注文3033 → 約定 2963・終値 2993.5（+1.03%）
- 6981 reversal 注文5489 → 約定 5290・終値 5392（+1.93%）
- 7735 reversal 注文7936 → 約定 7621・終値 7533（-1.15%）
- 6752 reversal 注文3049 → 約定 2964・終値 2975.5（+0.39%）
- 5367 reversal 注文1000 → 約定 984・終値 977（-0.71%）
- 8159 reversal 注文4660 → 約定 4600・終値 4550（-1.09%）
- 4005 reversal 注文472.4 → 約定 470.4・終値 474.3（+0.83%）
- 9616 momentum 注文4115 → 約定 4118・終値 4198（+1.94%）
- 2802 reversal 注文4337 → 約定 4280・終値 4336（+1.31%）
- 3099 momentum 注文1820 → 約定 1820・終値 1807（-0.71%）
- 1982 reversal 注文3250 → 約定 3235・終値 3235（+0.00%）
- 2810 momentum 注文4910 → 約定 4910・終値 4904（-0.12%）
- 6146 reversal 注文47660 → 約定 45760・終値 44910（-1.86%）
- 6723 reversal 注文2788.5 → 約定 2688.5・終値 2691.5（+0.11%）
- 9984 reversal 注文3362 → 約定 3252・終値 3300（+1.48%）
- 5027 reversal 注文585 → 約定 585・終値 582（-0.51%）
- 3753 reversal 注文223 → 約定 220・終値 219（-0.45%）
- 7713 reversal 注文2763 → 約定 2680・終値 2762（+3.06%）
- 153A oshime 注文2237 → 約定 2237・終値 2194（-1.92%）
- 4431 reversal 注文3170 → 約定 3105・終値 3165（+1.93%）
- 8697 momentum 注文2230 → 約定 2230・終値 2238.5（+0.38%）
- 3377 reversal 注文433 → 約定 433・終値 433（+0.00%）
- 6638 reversal 注文2076 → 約定 2037・終値 2073（+1.77%）
- 4052 reversal 注文566 → 約定 558・終値 555（-0.54%）
- 1820 momentum 注文5680 → 約定 5680・終値 5661（-0.33%）
- 428A reversal 注文1418 → 約定 1416・終値 1408（-0.56%）
- 7988 momentum 注文2546 → 約定 2546・終値 2545（-0.04%）
- 4204 momentum 注文2665 → 約定 2665・終値 2667.5（+0.09%）
- 5599 reversal 注文1485 → 約定 1485・終値 1494（+0.61%）
- 8070 reversal 注文1122 → 約定 1122・終値 1175（+4.72%）
- 5133 oshime 注文384 → 約定 384・終値 387（+0.78%）
- 3858 reversal 注文719 → 約定 719・終値 700（-2.64%）
- 3845 reversal 注文300 → 約定 284・終値 284（+0.00%）
- 4240 reversal 注文457 → 約定 455・終値 456（+0.22%）
- 4192 reversal 注文289 → 約定 283・終値 286（+1.06%）
- 8425 momentum 注文1399 → 約定 1399・終値 1394（-0.36%）
- 5101 momentum 注文7420 → 約定 7420・終値 7369（-0.69%）
- 265A changepoint 注文591 → 約定 591・終値 570（-3.55%）
- 6866 changepoint 注文8860 → 約定 8770・終値 8660（-1.25%）
- 4368 changepoint 注文2855 → 約定 2769・終値 2802（+1.19%）
- 6136 changepoint 注文3241 → 約定 3180・終値 3262（+2.58%）
- 593A changepoint 注文1715 → 約定 1715・終値 1695（-1.17%）
- 6597 changepoint 注文2734 → 約定 2684・終値 2681（-0.11%）
- 6284 changepoint 注文8620 → 約定 8600・終値 8530（-0.81%）
- 3993 changepoint 注文2954 → 約定 2944・終値 2918（-0.88%）
- 不約定: 3131、6998、5136、6264、8704、135A、212A、5537、9556、6850、558A、9065、4061、4784、3407、4063、8309、4994、4611、6482、8173、7537、3402、6947、4498、4228、3661、6533、5461、6196、3401、3864、4071
## 模擬テンプレ
```
# base_day 2026-12-09 ／ 提案72件
# 使い方: 参戦する0〜3銘柄の行だけをコピーし、｜の後ろに参戦理由を書いてポジション株PJへ送る。
# 選ばなかった行は送らなくてよい（全行に理由を書く必要はない）。見送りは末尾の1行で足りる。
# 特定銘柄を理由つきで見送る場合のみ『模擬 見送り {code} ｜{理由}』を送る。
模擬 4249 kenmo_momentum 逆指値2696 SL2533.3 単元100 ｜
模擬 6998 kenmo_momentum 逆指値2888 SL2713.8 単元100 ｜
模擬 6570 kenmo_momentum 逆指値3585 SL3365.2 単元100 ｜
模擬 4434 kenmo_momentum 逆指値3115 SL2923.4 単元100 ｜
模擬 3915 kenmo_momentum 逆指値2101 SL1974 単元100 ｜
模擬 4058 kenmo_momentum 逆指値2060 SL1935.5 単元100 ｜
模擬 5821 kenmo_momentum 逆指値3560 SL3341.7 単元100 ｜
模擬 9560 kenmo_momentum 逆指値977 SL917.4 単元100 ｜
模擬 3798 kenmo_momentum 逆指値527 SL494.4 単元100 ｜
模擬 4743 kenmo_momentum 逆指値1575 SL1479.6 単元100 ｜
模擬 3186 choruko_reversal 指値2399 SL2285 単元100 ｜
模擬 1911 choruko_reversal 指値1097 SL1069.5 単元100 ｜
模擬 3291 choruko_reversal 指値1945 SL1880.5 単元100 ｜
模擬 3279 choruko_reversal 指値118900 SL116800 単元1 ｜
模擬 6080 choruko_reversal 指値4155 SL4010 単元100 ｜
模擬 9024 choruko_reversal 指値3540 SL3385 単元100 ｜
模擬 9956 choruko_reversal 指値1525 SL1491 単元100 ｜
模擬 3349 choruko_reversal 指値5727 SL5649 単元100 ｜
模擬 9065 choruko_reversal 指値1640.5 SL1550.5 単元100 ｜
模擬 8966 choruko_reversal 指値115400 SL113600 単元1 ｜
模擬 6460 choruko_reversal 指値3325 SL3151 単元100 ｜
模擬 7821 choruko_reversal 指値1912 SL1820 単元100 ｜
模擬 4324 choruko_reversal 指値3652 SL3472 単元100 ｜
模擬 9962 stf_kakuhen 逆指値3862 SL3625.6 単元100 ｜
模擬 3994 stf_kakuhen 逆指値6273 SL6012 単元100 ｜
模擬 1980 stf_kakuhen 逆指値3515 SL3299.4 単元100 ｜
模擬 6016 stf_kakuhen 逆指値10450 SL9813.6 単元100 ｜
模擬 7366 stf_kakuhen 逆指値1978 SL1858.4 単元100 ｜
模擬 4062 ai_reversal 逆指値5843 SL5516 単元100 ｜
模擬 6758 ai_reversal 指値4200 SL4120 単元100 ｜
模擬 4005 sr_reversal 指値474.3 SL461.8 単元100 ｜
模擬 1605 sr_reversal 指値3407 SL3356 単元100 ｜
模擬 2914 sr_reversal 指値6127 SL5985 単元100 ｜
模擬 4689 sr_reversal 指値516.4 SL505.2 単元100 ｜
模擬 7550 dm_momentum 逆指値13005 SL12215.3 単元100 ｜
模擬 9861 dm_momentum 逆指値5051 SL4738.5 単元100 ｜
模擬 8282 dm_momentum 逆指値1797.5 SL1688.7 単元100 ｜
模擬 2809 dm_momentum 逆指値4930 SL4629.5 単元100 ｜
模擬 1878 dm_momentum 逆指値3344 SL3138.7 単元100 ｜
模擬 2801 dm_momentum 逆指値1775 SL1667.6 単元100 ｜
模擬 2229 dm_momentum 逆指値3436 SL3225.1 単元100 ｜
模擬 9616 dm_momentum 逆指値4208 SL3950.8 単元100 ｜
模擬 2875 dm_momentum 逆指値12130 SL11392.8 単元100 ｜
模擬 4912 dm_momentum 逆指値2437.5 SL2290.3 単元100 ｜
模擬 7581 dm_reversal 指値8430 SL8270 単元100 ｜
模擬 5411 granville_tenkan 逆指値1862.5 SL1749.8 単元100 ｜
模擬 9279 granville_tenkan 逆指値2430 SL2283.3 単元100 ｜
模擬 3252 granville_tenkan 逆指値2867 SL2694 単元100 ｜
模擬 4023 granville_tenkan 逆指値4280 SL4018.5 単元100 ｜
模擬 9006 granville_tenkan 逆指値1566.5 SL1471.6 単元100 ｜
模擬 8803 granville_tenkan 逆指値2351 SL2209 単元100 ｜
模擬 3569 granville_tenkan 逆指値3505 SL3290 単元100 ｜
模擬 4091 granville_tenkan 逆指値6374 SL5982.2 単元100 ｜
模擬 8804 granville_tenkan 逆指値3370 SL3163.1 単元100 ｜
模擬 1925 granville_tenkan 逆指値2319 SL2178.9 単元100 ｜
模擬 3231 granville_tenkan 逆指値893 SL838.5 単元100 ｜
模擬 9003 granville_tenkan 逆指値2557 SL2402.6 単元100 ｜
模擬 4204 granville_tenkan 逆指値2673.5 SL2512.1 単元100 ｜
模擬 8801 granville_tenkan 逆指値1533.5 SL1440.5 単元100 ｜
模擬 2432 granville_tenkan 逆指値2758 SL2591.6 単元100 ｜
模擬 3401 granville_tenkan 逆指値1773 SL1665.7 単元100 ｜
模擬 4919 granville_oshime 指値3698.4 SL3642.2 単元100 ｜
模擬 9470 granville_oshime 指値1069.9 SL1064.6 単元100 ｜
模擬 4616 granville_rebound 指値996 SL970 単元100 ｜
模擬 7713 granville_rebound 指値2762 SL2505 単元100 ｜
模擬 4431 granville_rebound 指値3165 SL2920 単元100 ｜
模擬 8070 granville_rebound 指値1175 SL1023 単元100 ｜
模擬 3845 granville_rebound 逆指値294 SL272 単元100 ｜
模擬 4192 granville_rebound 指値286 SL275 単元100 ｜
模擬 7695 変化点🔔 指値858 SL826 単元100 🔒 ｜
模擬 6136 変化点🔔 指値3262 SL3077 単元100 🔒 ｜
模擬 9218 変化点🔔 指値763 SL739 単元100 🔒 ｜
模擬 見送り ｜
```
## PASS内訳
- PASS 130件 = 提案 72件（✅即時可53／⏳待機・確認足待ち3／⏸位置不適16／⏸トラップ疑い0） + 常駐観測（提案なし）11件 + 除外 47件（型不一致8（うち十字線0）/材料後出し2/鮮度切れ37/その他0）
- 除外 9602 東宝: ⛔提案なし(材料後出し)
- 除外 2730 Edion Corporation: ⛔型不一致(既に支持帯以下)
- 除外 3397 トリドールホールディングス: ⛔型不一致(既に支持帯以下)
- 除外 3003 ヒューリック: ⛔型不一致(既に支持帯以下)
- 除外 3092 ZOZO: ⛔型不一致(既に支持帯以下)
- 除外 8113 ユニ・チャーム: ⛔型不一致(既に支持帯以下)
- 除外 9021 西日本旅客鉄道: ⛔型不一致(既に支持帯以下)
- 除外 3765 Gungho Online Entertainment, Inc.: ⛔提案なし(材料後出し)
- 除外 7846 PILOT Corporation: ⛔型不一致(既に支持帯以下)
- 除外 436A CyberSolutions, Inc.: ⛔型不一致(既に支持帯以下)
- 鮮度切れ: 7637(nom_age 16)、9107(nom_age 13)、4206(nom_age 13)、6432(nom_age 11)、5021(nom_age 17)、9301(nom_age 17)、6277(nom_age 13)、6804(nom_age 18)、5201(nom_age 13)、9468(nom_age 17)、6379(nom_age 17)、6141(nom_age 11)、6834(nom_age 11)、6918(nom_age 15)、4182(nom_age 13)、1961(nom_age 21)、6643(nom_age 14)、2695(nom_age 12)、4523(nom_age 19)、3402(nom_age 11)、9075(nom_age 18)、9513(nom_age 15)、2264(nom_age 11)、9045(nom_age 19)、9404(nom_age 17)、9007(nom_age 12)、6072(nom_age 14)、4686(nom_age 16)、6317(nom_age 20)、7609(nom_age 15)、5256(nom_age 18)、9104(nom_age 13)、4040(nom_age 15)、6638(nom_age 11)、3371(nom_age 21)、4396(nom_age 15)、4488(nom_age 20)
- 常駐観測（提案なし）: 6594、7011、7201、8830、3382、3289、1812、9603、8951、8952、4519
## 5手法銘柄
- 4249 MORIROKU COMPANY LTD.｜kenmo_momentum｜🚀確変｜💎割安｜PASS｜2690｜💰26.9万｜逆指値2696(上限2723) SL2533.3・乖離0.2%・⏸位置不適(25MA下 -2.56%)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆FOMC明け
  > 【業態】化学製品、樹脂加工品の製造販売。ホンダ車の内・外装向け大。点滴バッグも。
  > 【いま】終値2,690円・直近5日+0.41%（材料未確認）
  > 【調子】🚀確変（13/13）
  > 【水準】💎割安（6.0/7）— PER6.90倍・PEG0.083・52週56.3% ／ 💰単元26.9万円
  > 【戦略】当日高値超えの逆指値2696円で順張り参戦を検討。上限2723円・SL2533.3円目安
- 3374 Naigai Tec Corporation｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜1820｜💰18.2万｜—｜
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜1153｜💰11.5万｜—｜
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜PASS｜2878｜💰28.8万｜逆指値2888(上限2916.9) SL2713.8・乖離0.3%｜⚠日程不明・📐進捗 上振れ 67.5%・📆FOMC明け
  > 【業態】タングステンとモリブデン加工業。粉末冶金で超硬合金、電極、ファインセラミック等製造。
  > 【いま】終値2,878円・直近5日+3.97%（材料未確認）
  > 【調子】🚀確変（13/13）
  > 【水準】🟢値頃（5.6/7）— PER8.30倍・PEG0.071・52週50.9% ／ 💰単元28.8万円
  > 【戦略】当日高値超えの逆指値2888円で順張り参戦を検討。上限2916.9円・SL2713.8円目安
- 6570 Kyowa Corporation Co. Ltd.｜granville_rebound/kenmo_momentum｜🚀確変｜🟢値頃｜PASS｜3545｜💰35.5万｜逆指値3585(上限3620.8) SL3365.2・乖離1.1%｜⚠日程不明・📐進捗 上振れ 28.1%・⚠市場に劣後 RS20 -19.5pt・📆FOMC明け
  > 【業態】アミューズメント施設運営やゲーム機器の販売。業界、高シェア。長野から全国展開。
  > 【いま】終値3,545円・直近5日+20.54%（材料未確認）
  > 【調子】🚀確変（13/13）
  > 【水準】🟢値頃（5.0/7）— PER10.80倍・PEG0.120・52週63.3% ／ 💰単元35.5万円
  > 【戦略】当日高値超えの逆指値3585円で順張り参戦を検討。上限3620.8円・SL3365.2円目安
- 7480 Suzuden Corporation｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜3665｜💰36.5万｜—｜
- 5136 tripla Co.,Ltd.｜changepoint🔔/kenmo_momentum/granville_oshime/changepoint🔔🔔｜🚀確変｜⚪妥当｜FAIL_INSEN｜2598｜💰26.9万｜—｜
- 6862 Minato Holdings Inc.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_UWAHIGE｜2928｜💰29.9万｜—｜
- 7637 Hakudo Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜PASS｜3340｜💰33.4万｜⛔提案なし(指名鮮度切れ 16営業日)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 23.6%
  > 【業態】非鉄金属商社。加工、小口、短納期に強み。主顧客は半導体、FPD製造装置。
  > 【いま】終値3,340円・直近5日+2.14%（材料未確認）
  > 【調子】🚀確変（12/13）
  > 【水準】🟢値頃（5.0/7）— PER9.95倍・PEG0.128・52週60.7% ／ 💰単元33.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 4434 Serverworks Co., Ltd.｜kenmo_momentum/granville_oshime｜🚀確変｜⚪妥当｜PASS｜3085｜💰30.9万｜逆指値3115(上限3146.2) SL2923.4・乖離1.0%｜📑TOPIX低減対象（次 01/29 第2回/8）・📆FOMC明け
  > 【業態】アマゾンのクラウド「AWS」に特化。インフラ基盤構築、リセール、保守・運用代行。
  > 【いま】終値3,085円・直近5日+3.73%・📌その他重要開示2027年２月期第３四半期 決算説明会オンライン開催のお知らせ
  > 【調子】🚀確変（11/13）
  > 【水準】⚪妥当（3.0/7）— PER14.93倍・PEG0.105・52週86.7% ／ 💰単元30.9万円
  > 【戦略】当日高値超えの逆指値3115円で順張り参戦を検討。上限3146.2円・SL2923.4円目安
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1427｜💰14.5万｜—｜
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜1177｜💰12.0万｜—｜
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3245｜💰32.9万｜—｜
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3150｜💰32.0万｜—｜
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜PASS｜2085｜💰20.9万｜逆指値2101(上限2122) SL1974・乖離0.8%・⏸位置不適(52週 26.6%)｜📑TOPIX低減対象（次 01/29 第2回/8）・📐進捗 上振れ 34.3%・📆FOMC明け
  > 【業態】クラウドシステムの導入支援や開発。セールスフォースと提携。大企業、AWS向け拡大。
  > 【いま】終値2,085円・直近5日+8.65%・📌その他重要開示TerraSky and Cuon Launch AI Agent for SFA, a Custom Enterprise AI Solution Delivering Next Best Actions for Sales
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.0/7）— PER17.64倍・PEG0.338・52週26.6% ／ 💰単元20.9万円
  > 【戦略】当日高値超えの逆指値2101円で順張り参戦を検討。上限2122円・SL1974円目安
- 212A FIT EASY Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2818｜💰28.6万｜—｜
- 4286 CL Holdings Inc.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜1809｜💰17.5万｜—｜
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3105｜💰31.6万｜—｜
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜1563｜💰15.7万｜—｜
- 147A SORACOM,INC.｜kenmo_momentum｜🔥絶好調｜🟡やや割高｜FAIL_UWAHIGE｜1070｜💰10.6万｜—｜
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜538｜💰5.4万｜—｜
- 6071 IBJ, Inc.｜kenmo_momentum/kenmo_newhigh/stf_kakuhen/granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜846｜💰8.5万｜—｜
- 4377 Ｇ－ワンキャリア｜stf_kakuhen/granville_oshime/kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2579｜💰25.6万｜—｜
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜1709｜💰17.4万｜—｜
- 4771 F&M Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3055｜💰30.3万｜—｜
- 6387 SAMCO, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜6130｜💰64.7万｜—｜
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜608｜💰6.0万｜—｜
- 4258 AMIYA Corporation｜granville_oshime/granville_rebound/kenmo_momentum｜🔥絶好調｜🔴過熱｜FAIL_UWAHIGE｜8050｜💰78.5万｜—｜
- 146A Columbia Works Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜3055｜💰30.5万｜—｜
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜844｜💰8.5万｜—｜
- 4058 Toyokumo, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜PASS｜2053｜💰20.5万｜逆指値2060(上限2080.6) SL1935.5・乖離0.3%｜⚠日程不明・📐進捗 上振れ 16.9%・⚠市場に劣後 RS20 -6.4pt・📆FOMC明け
  > 【業態】安否確認サービスや法人向けクラウド事業。サイボウズ「キントーン」連携アプリ構築も展開。
  > 【いま】終値2,053円・直近5日+5.34%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.0/7）— PER15.89倍・PEG0.519・52週34.4% ／ 💰単元20.5万円
  > 【戦略】当日高値超えの逆指値2060円で順張り参戦を検討。上限2080.6円・SL1935.5円目安
- 5821 Hirakawa Hewtech Corp.｜kenmo_momentum｜⚡好調｜🟢値頃｜PASS｜3540｜💰35.4万｜逆指値3560(上限3595.6) SL3341.7・乖離0.6%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 11.8%・📆FOMC明け
  > 【業態】電線・放送機器メーカー。光中継システム等。医療用チューブも展開。海外でも生産。
  > 【いま】終値3,540円・直近5日+1.29%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.0/7）— PER13.43倍・PEG0.587・52週42.4% ／ 💰単元35.4万円
  > 【戦略】当日高値超えの逆指値3560円で順張り参戦を検討。上限3595.6円・SL3341.7円目安
- 558A SQUEEZE Inc.｜kenmo_momentum/kenmo_newhigh｜⚡好調｜🟡やや割高｜FAIL_INSEN｜6520｜💰65.6万｜—｜
- 7678 ASAKUMA CO.,LTD.｜granville_oshime/kenmo_momentum/kenmo_newhigh｜⚡好調｜🔴過熱｜FAIL_INSEN｜4275｜💰43.5万｜—｜
- 9554 AViC Co. Ltd.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜1585｜💰16.0万｜—｜
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜1083｜💰11.0万｜—｜
- 8151 TOYO Corporation｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1879｜💰18.7万｜—｜
- 9560 PROGRIT, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜PASS｜973｜💰9.7万｜逆指値977(上限986.8) SL917.4・乖離0.4%・⏸位置不適(25MA下 -0.0%)｜📆FOMC明け
  > 【業態】英語コーチングサービス、サブスクリプション型英語学習サービスの提供を手掛ける。
  > 【いま】終値973円・直近5日+3.07%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🟢値頃（5.0/7）— PER9.25倍・PEG0.579・52週65.0% ／ 💰単元9.7万円
  > 【戦略】当日高値超えの逆指値977円で順張り参戦を検討。上限986.8円・SL917.4円目安
- 3798 ULS Group Incorporated｜kenmo_momentum｜✅順調｜💎割安｜PASS｜522｜💰5.2万｜逆指値527(上限532.3) SL494.4・乖離1.0%・⏸位置不適(52週 27.7%)｜⚠日程不明・📐進捗 遅れ -12.6%・📆FOMC明け
  > 【業態】ITシステムの設計・構築・コンサルを展開。流通・製造・情報サービス業向けが中心。
  > 【いま】終値522円・直近5日+12.26%（材料未確認）
  > 【調子】✅順調（4/13） — ⚠減速・⚠進捗遅れ・⚠下期依存
  > 【水準】💎割安（6.0/7）— PER13.28倍・PEG0.639・52週27.7% ／ 💰単元5.2万円
  > 【戦略】当日高値超えの逆指値527円で順張り参戦を検討。上限532.3円・SL494.4円目安
- 4743 ITFOR Inc.｜kenmo_momentum/changepoint🔔｜✅順調｜💎割安｜PASS｜1570｜💰15.7万｜逆指値1575(上限1590.8) SL1479.6・乖離0.3%・⏸位置不適(52週 19.1%)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 遅れ -23.4%・📆FOMC明け
  > 【業態】未取得（次回以降に取得）
  > 【いま】終値1,570円・直近5日+1.29%（材料未確認）
  > 【調子】✅順調（4/13） — ⚠進捗遅れ・⚠下期依存
  > 【水準】💎割安（6.0/7）— PER12.25倍・PEG0.587・52週19.1% ／ 💰単元15.7万円
  > 【戦略】当日高値超えの逆指値1575円で順張り参戦を検討。上限1590.8円・SL1479.6円目安
- 4238 Miraial Co., Ltd.｜kenmo_momentum｜未評価｜—｜FAIL_INSEN｜1822｜💰—｜—｜
- 6943 ＮＫＫスイッチズ｜kenmo_newhigh｜🚀確変｜🟢値頃｜FAIL_INSEN｜6700｜💰67.7万｜—｜
- 1960 サンテック｜kenmo_newhigh｜⚡好調｜🟢値頃｜FAIL_INSEN｜1748｜💰17.6万｜—｜
- 6238 フリュー｜kenmo_newhigh｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜1741｜💰17.4万｜—｜
- 7685 BuySell Technologies Co., Ltd.｜choruko_reversal｜🚀確変｜💎割安｜FAIL_UWAHIGE｜2070｜💰20.9万｜—｜
- 8336 Musashino Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜2288｜💰23.4万｜—｜
- 9107 Kawasaki Kisen Kaisha, Ltd.｜choruko_reversal｜🔥絶好調｜⚪妥当｜PASS｜3248｜💰32.5万｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明
  > 【業態】海運大手3社の一角。バラ積み船強化。鉄鋼原料、自動車船、LNG輸送が中心。
  > 【いま】終値3,248円・直近5日+0.25%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】⚪妥当（4.0/7）— PER10.04倍・PEG0.135・52週76.3% ／ 💰単元32.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜6040｜💰60.9万｜—｜
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1626｜💰16.1万｜—｜
- 6474 Nachi-Fujikoshi Corp.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜977｜💰9.8万｜—｜
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜2399｜💰24.0万｜終値指値2399 SL2285｜📋カルテ窓 01/05(残17営業日)・📆FOMC明け
  > 【業態】中古車販売大手。東海から全国展開。車種別専門店や輸入新車販売店も。
  > 【いま】終値2,399円・直近5日+0.21%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER11.00倍・PEG0.290・52週5.6% ／ 💰単元24.0万円
  > 【戦略】当日終値2399円の指値で反転を取りにいく。SL2285円（直近5日安値）
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜777｜💰8.0万｜—｜
- 4188 三菱ケミカルグループ｜sr_universe/choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜1090｜💰11.1万｜—｜
- 6952 カシオ｜choruko_reversal｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2142｜💰21.7万｜—｜
- 6914 OPTEX GROUP Company Limited｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜2913｜💰29.5万｜—｜
- 7261 Mazda Motor Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1037｜💰10.4万｜—｜
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜2404｜💰24.6万｜—｜
- 8388 阿波銀行｜granville_rebound/granville_oshime/choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1607｜💰16.5万｜—｜
- 3964 オークネット｜granville_tenkan/choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜1195｜💰12.2万｜—｜
- 4061 Denka Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜2897｜💰28.6万｜—｜
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜2069｜💰21.3万｜—｜
- 3116 Toyota Boshoku Corp.｜choruko_reversal/sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜2042｜💰20.5万｜—｜
- 4887 SAWAI GROUP HOLDINGS Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜1501.5｜💰15.3万｜—｜
- 7004 Kanadevia Corporation｜choruko_reversal｜⚠減速｜💎割安｜FAIL_UWAHIGE｜979｜💰9.9万｜—｜
- 7545 Nishimatsuya Chain Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜1771｜💰17.7万｜—｜
- 1968 Taihei Dengyo Kaisha, Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2309｜💰23.1万｜—｜
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2848｜💰28.6万｜—｜
- 2782 Seria Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜3605｜💰36.4万｜—｜
- 4206 アイカ工業｜granville_oshime/choruko_reversal｜⚡好調｜🟢値頃｜PASS｜4090｜💰40.9万｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明
  > 【業態】メラミン化粧板で国内トップ。接着剤製造や樹脂事業も。アジアなど海外強化。
  > 【いま】終値4,090円・直近5日-0.85%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟢値頃（5.0/7）— PER13.66倍・PEG0.727・52週67.0% ／ 💰単元40.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 4633 Sakata Inx Corp.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2500｜💰25.1万｜—｜
- 9621 CTI Engineering Co., Ltd.｜granville_oshime/choruko_reversal/granville_rebound｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3175｜💰31.4万｜—｜
- 9037 Hamakyorex Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1645｜💰16.4万｜—｜
- 4784 GMO internet,Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜327｜💰3.4万｜—｜
- 6432 Takeuchi Mfg.Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜PASS｜7000｜💰70.0万｜⛔提案なし(指名鮮度切れ 11営業日)｜
  > 【業態】建機中堅。ミニショベルなど小型が主力。クローラーローダーを開発。欧米で高シェア。
  > 【いま】終値7,000円・直近5日-1.55%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（4.0/7）— PER10.27倍・PEG0.803・52週44.6% ／ 💰単元70.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 1911 Sumitomo Forestry Co., Ltd.｜granville_tenkan/choruko_reversal｜🔻悪化｜⚪妥当｜PASS｜1097｜💰11.0万｜終値指値1097 SL1069.5｜⚠日程不明・📐進捗 上振れ 16.2%・⚠業績基調が下向き（🔻悪化）・📆FOMC明け
  > 【業態】木造軸組工法に定評、住宅大手。住宅建材、リフォーム、都市開発も。海外堅調。
  > 【いま】終値1,097円・直近5日-2.49%（材料未確認）
  > 【調子】🔻悪化（5/13）
  > 【水準】⚪妥当（3.0/7）— PER11.21倍・PEG—・52週3.4% ／ 💰単元11.0万円
  > 【戦略】当日終値1097円の指値で反転を取りにいく。SL1069.5円（直近5日安値）
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜7780｜💰78.5万｜—｜
- 8233 Takashimaya Company, Limited｜choruko_reversal｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜2070｜💰20.6万｜—｜
- 3291 Iida Group Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜PASS｜1945｜💰19.4万｜終値指値1945 SL1880.5｜⚠日程不明・📐進捗 上振れ 15.2%・📆FOMC明け
  > 【業態】低価格の戸建分譲住宅など手掛ける6社が経営統合。全国シェア3割。マンションも。
  > 【いま】終値1,945円・直近5日+1.35%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🟢値頃（5.6/7）— PER8.21倍・PEG1.328・52週7.1% ／ 💰単元19.4万円
  > 【戦略】当日終値1945円の指値で反転を取りにいく。SL1880.5円（直近5日安値）
- 8923 Tosei Corporation｜granville_oshime/choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜1734｜💰17.4万｜—｜
- 3279 Activia Properties, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜PASS｜118900｜💰11.9万｜終値指値118900 SL116800｜📆FOMC明け
  > 【業態】東急不動産系の複合型リート。都市型商業施設、東京オフィスを重点的に投資。
  > 【いま】終値118,900円・直近5日+0.34%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】⚪妥当（4.2/7）— PER32.73倍・PEG1.955・52週6.1% ／ 💰単元11.9万円
  > 【戦略】当日終値118900円の指値で反転を取りにいく。SL116800円（直近5日安値）
- 9627 Ain Holdings Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜5260｜💰52.2万｜—｜
- 1663 K&O Energy Group, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1874｜💰18.9万｜—｜
- 4272 Nippon Kayaku Co., Ltd.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜1863｜💰18.7万｜—｜
- 6080 M&A Capital Partners Co. Ltd.｜granville_oshime/choruko_reversal｜✅順調｜⚪妥当｜PASS｜4155｜💰41.5万｜終値指値4155 SL4010｜⚠日程不明・📆FOMC明け
  > 【業態】独立系の中小向けM&A仲介サービス会社。事業売却・買収、事業承継に強み。
  > 【いま】終値4,155円・直近5日-0.12%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】⚪妥当（4.0/7）— PER15.38倍・PEG1.082・52週68.9% ／ 💰単元41.5万円
  > 【戦略】当日終値4155円の指値で反転を取りにいく。SL4010円（直近5日安値）
- 4975 JCU Corporation｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜5230｜💰53.1万｜—｜
- 5021 コスモＨＤ｜choruko_reversal｜🔻悪化｜⚪妥当｜PASS｜3436｜💰34.4万｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明・📐進捗 上振れ 12.4%・⚠業績基調が下向き（🔻悪化）
  > 【業態】石油元売り大手。石油化学、石油開発、再生エネルギーなど多角。岩谷産業系。
  > 【いま】終値3,436円・直近5日+0.35%（材料未確認）
  > 【調子】🔻悪化（4/13）
  > 【水準】⚪妥当（3.0/7）— PER12.40倍・PEG—・52週12.1% ／ 💰単元34.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 3097 The Monogatari Corporation｜granville_oshime/choruko_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜5480｜💰54.7万｜—｜
- 9301 三菱倉｜choruko_reversal｜✅順調｜🟡やや割高｜PASS｜1314｜💰13.1万｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 【業態】倉庫業大手。施設の高度化に注力。陸上・港湾・国際一貫輸送に強み。
  > 【いま】終値1,314円・直近5日-0.94%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🟡やや割高（2.8/7）— PER20.53倍・PEG—・52週30.6% ／ 💰単元13.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3700｜💰36.5万｜—｜
- 9024 Seibu Holdings, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜PASS｜3540｜💰35.4万｜終値指値3540 SL3385｜⚠日程不明・📐進捗 上振れ 36.3%・📆FOMC明け
  > 【業態】東京・埼玉地盤の鉄道とプリンスホテルが主軸。都内の大型開発で不動産活発。
  > 【いま】終値3,540円・直近5日+1.64%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（1.4/7）— PER34.64倍・PEG7.284・52週40.7% ／ 💰単元35.4万円
  > 【戦略】当日終値3540円の指値で反転を取りにいく。SL3385円（直近5日安値）
- 6277 Hosokawa Micron Corporation｜choruko_reversal｜✅順調｜🔴過熱｜PASS｜6130｜💰61.3万｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明
  > 【業態】粉体関連装置の最大手。プラスチック薄膜関連事業も。日清エンジと提携。
  > 【いま】終値6,130円・直近5日-5.11%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（1.0/7）— PER20.90倍・PEG9.809・52週63.5% ／ 💰単元61.3万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 4768 OTSUKA CORPORATION｜granville_rebound/choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜4285｜💰42.3万｜—｜
- 1662 Japan Petroleum Exploration Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜1528｜💰15.3万｜—｜
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1370｜💰13.8万｜—｜
- 6412 Heiwa Holdings Inc.｜granville_tenkan/choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜1983｜💰19.8万｜—｜
- 9956 Valor Holdings Co., Ltd.｜granville_tenkan/choruko_reversal｜✅順調｜⚪妥当｜PASS｜1525｜💰15.2万｜終値指値1525 SL1491｜⚠日程不明・📆FOMC明け
  > 【業態】中部地盤の食品スーパー中堅。ドラッグストアやホームセンター、スポーツクラブも展開。
  > 【いま】終値1,525円・直近5日-0.59%（材料未確認）
  > 【調子】✅順調（3/13） — ⚠減速
  > 【水準】⚪妥当（4.0/7）— PER10.73倍・PEG6.698・52週9.0% ／ 💰単元15.2万円
  > 【戦略】当日終値1525円の指値で反転を取りにいく。SL1491円（直近5日安値）
- 6804 ホシデン｜choruko_reversal｜🔻悪化｜⚪妥当｜PASS｜2194｜💰21.9万｜⛔提案なし(指名鮮度切れ 18営業日)｜⚠日程不明・📐進捗 上振れ 31.8%・⚠業績基調が下向き（🔻悪化）
  > 【業態】電気機器（電子部品・コネクター・自動車部材・部品関連）
  > 【いま】終値2,194円・直近5日-0.59%（材料未確認）
  > 【調子】🔻悪化（3/13） — ⚠減速
  > 【水準】⚪妥当（3.0/7）— PER8.64倍・PEG—・52週14.7% ／ 💰単元21.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 18営業日)）
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜PASS｜5727｜💰57.3万｜終値指値5727 SL5649｜📆FOMC明け
  > 【業態】九州地盤にドラッグストアを展開。郊外型大型店、食品や低価格戦略が強み。
  > 【いま】終値5,727円・直近5日-2.15%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🟡やや割高（2.8/7）— PER14.78倍・PEG6.073・52週4.8% ／ 💰単元57.3万円
  > 【戦略】当日終値5727円の指値で反転を取りにいく。SL5649円（直近5日安値）
- 9065 Sankyu Inc.｜granville_tenkan/choruko_reversal｜✅順調｜🟡やや割高｜PASS｜1640.5｜💰16.4万｜終値指値1640.5 SL1550.5｜⚠日程不明・📆FOMC明け
  > 【業態】日本製鉄系。物流とプラント事業が柱。高炉改修に強み。中東、アジアで物流。
  > 【いま】終値1,640円・直近5日+2.63%（材料未確認）
  > 【調子】✅順調（3/13） — ⚠減速
  > 【水準】🟡やや割高（2.8/7）— PER12.47倍・PEG2.557・52週22.8% ／ 💰単元16.4万円
  > 【戦略】当日終値1640.5円の指値で反転を取りにいく。SL1550.5円（直近5日安値）
- 4095 Nihon Parkerizing Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜1715｜💰17.2万｜—｜
- 5201 AGC Inc.｜choruko_reversal｜🔻悪化｜🟡やや割高｜PASS｜4906｜💰49.1万｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明・📐進捗 上振れ 46.2%・⚠業績基調が下向き（🔻悪化）
  > 【業態】ガラスで世界トップ級。電子部材、化学品も。ディスプレーや自動車向け強み。
  > 【いま】終値4,906円・直近5日-1.03%（材料未確認）
  > 【調子】🔻悪化（3/13）
  > 【水準】🟡やや割高（2.0/7）— PER26.05倍・PEG—・52週10.5% ／ 💰単元49.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 9303 Sumitomo Warehouse Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3795｜💰37.9万｜—｜
- 4776 Cybozu, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜2638｜💰26.1万｜—｜
- 4043 Tokuyama Corporation｜choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜3632｜💰36.5万｜—｜
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜PASS｜115400｜💰11.5万｜終値指値115400 SL113600｜📆FOMC明け
  > 【業態】東京都区内の中規模オフィスビルや住宅などに投資。運用:平和不動産系。
  > 【いま】終値115,400円・直近5日+1.14%（材料未確認）
  > 【調子】➖横ばい（2/13）
  > 【水準】🟡やや割高（2.8/7）— PER26.61倍・PEG10.210・52週3.6% ／ 💰単元11.5万円
  > 【戦略】当日終値115400円の指値で反転を取りにいく。SL113600円（直近5日安値）
- 6463 TPR Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜1395｜💰13.9万｜—｜
- 9468 カドカワ｜choruko_reversal｜➖横ばい｜🔴過熱｜PASS｜3677｜💰36.8万｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明・📐進捗 遅れ -27.0%
  > 【業態】出版・動画配信大手。カドカワとドワンゴが経営統合。アニメ・電子書籍に強み。
  > 【いま】終値3,677円・直近5日+7.11%（材料未確認）
  > 【調子】➖横ばい（2/13） — ⚠進捗遅れ
  > 【水準】🔴過熱（0.0/7）— PER540.74倍・PEG211.610・52週77.1% ／ 💰単元36.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜2902｜💰28.9万｜—｜
- 8508 J Trust Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜611｜💰6.3万｜—｜
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜2745｜💰27.4万｜—｜
- 6460 Sega Sammy Holdings Inc.｜choruko_reversal｜⚠減速｜🔴過熱｜PASS｜3325｜💰33.2万｜終値指値3325 SL3151｜⚠日程不明・📐進捗 上振れ 12.6%・⚠業績基調が下向き（⚠減速）・📆FOMC明け
  > 【業態】セガとサミーが統合。ゲーム、アミューズメント機・運営。コンテンツ事業に強み。リゾート運営も。
  > 【いま】終値3,325円・直近5日-1.66%（材料未確認）
  > 【調子】⚠減速（1/13） — ⚠減速
  > 【水準】🔴過熱（0.0/7）— PER20.77倍・PEG—・52週86.5% ／ 💰単元33.2万円
  > 【戦略】当日終値3325円の指値で反転を取りにいく。SL3151円（直近5日安値）
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜PASS｜1912｜💰19.1万｜終値指値1912 SL1820｜⚠日程不明・📐進捗 遅れ -18.2%・⚠業績基調が下向き（⚠減速）・📆FOMC明け
  > 【業態】土木・産業資材大手。地盤補強材主力。高性能樹脂シート、自動車ホイールなども。
  > 【いま】終値1,912円・直近5日+1.65%（材料未確認）
  > 【調子】⚠減速（0/13） — ⚠減速・⚠進捗遅れ
  > 【水準】🟡やや割高（2.8/7）— PER13.02倍・PEG209.890・52週30.6% ／ 💰単元19.1万円
  > 【戦略】当日終値1912円の指値で反転を取りにいく。SL1820円（直近5日安値）
- 9008 Keio Corporation｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜732.3｜💰7.2万｜—｜
- 6379 レイズネク｜choruko_reversal｜⚠減速｜🔴過熱｜PASS｜1005｜💰10.1万｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明・📐進捗 上振れ 21.9%・⚠業績基調が下向き（⚠減速）
  > 【業態】ENEOS系、石油精製プラント補修首位。プラント保守、建設に強み。産業領域拡大。
  > 【いま】終値1,005円・直近5日+3.72%（材料未確認）
  > 【調子】⚠減速（0/13） — ⚠減速
  > 【水準】🔴過熱（2.0/7）— PER18.04倍・PEG—・52週81.9% ／ 💰単元10.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal/granville_rebound｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜6242｜💰62.0万｜—｜
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜2323｜💰23.8万｜—｜
- 9166 GENDA Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_UWAHIGE｜590｜💰5.9万｜—｜
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜1418｜💰14.7万｜—｜
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜1218｜💰12.6万｜—｜
- 7157 Lifenet Insurance Company｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜1140｜💰11.6万｜—｜
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜🟢値頃｜FAIL_INSEN｜2134｜💰21.7万｜—｜
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜869｜💰8.9万｜—｜
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜1246｜💰12.6万｜—｜
- 4324 Dentsu Group Inc.｜choruko_reversal｜取得不可｜⚪妥当｜PASS｜3652｜💰36.5万｜終値指値3652 SL3472｜⚠日程不明・📆FOMC明け
  > 【業態】広告代理店、国内で圧倒的。事業多角化。英社買収で海外比率5割超。
  > 【いま】終値3,652円・直近5日+1.44%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⚪妥当（3.5/7）— PER13.60倍・PEG—・52週68.8% ／ 💰単元36.5万円
  > 【戦略】当日終値3652円の指値で反転を取りにいく。SL3472円（直近5日安値）
- 6141 DMG MORI CO., LTD.｜choruko_reversal｜取得不可｜⚪妥当｜PASS｜2614｜💰26.1万｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 【業態】機械（工作機械・機械・FA関連関連）
  > 【いま】終値2,614円・直近5日-1.66%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⚪妥当（3.5/7）— PER26.32倍・PEG—・52週18.3% ／ 💰単元26.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 319A Next Generation Technology Group, Inc.｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜16570｜💰175.0万｜—｜
- 7184 富山第一銀行｜granville_rebound/choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜2656｜💰27.0万｜—｜
- 8032 紙パル商｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜1142｜💰11.6万｜—｜
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜541.6｜💰5.3万｜—｜
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可｜⏸判定不能｜FAIL_INSEN｜690｜💰7.0万｜—｜
- 8698 Monex Group, Inc.｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜537｜💰5.4万｜—｜
- 3131 Shinden Hightex Corp.｜granville_rebound/ai_reversal/stf_kakuhen/granville_oshime｜🚀確変｜💎割安｜FAIL_UWAHIGE｜7080｜💰72.0万｜—｜
- 9308 乾汽船｜stf_kakuhen/granville_oshime/changepoint🔔/changepoint｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜2185｜💰21.8万｜—｜
- 6969 松尾電機｜stf_kakuhen｜🔥絶好調｜💎割安｜FAIL_INSEN｜990｜💰10.2万｜—｜
- 3205 ダイドー｜stf_kakuhen｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜726｜💰7.3万｜—｜
- 4180 Appier Group, Inc.｜granville_oshime/stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1352｜💰13.5万｜—｜
- 9962 ミスミグループ本社（ミスミＧ）｜stf_kakuhen/changepoint🔔🔔/granville_tenkan｜🔥絶好調｜⚪妥当｜PASS｜3837｜💰38.4万｜逆指値3862(上限3900.6) SL3625.6・乖離0.7%｜⚠日程不明・⚠市場に劣後 RS20 -7.6pt・📆FOMC明け
  > 【業態】金型用部品の専門商社・ミスミが中核。ネット・カタログ販売。半製品で納期短縮。
  > 【いま】終値3,837円・直近5日+1.45%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】⚪妥当（4.0/7）— PER19.10倍・PEG0.327・52週74.8% ／ 💰単元38.4万円
  > 【戦略】当日高値超えの逆指値3862円で順張り参戦を検討。上限3900.6円・SL3625.6円目安
- 3994 マネーフォワード｜stf_kakuhen/changepoint🔔🔔/changepoint🔔/changepoint/sr_reversal/sr_universe/granville_rebound｜🔥絶好調｜🟡やや割高｜PASS_DOJI｜6160｜💰61.6万｜逆指値6273(上限6335.7) SL6012・乖離1.8%・⏳確認足待ち｜⚠市場に劣後 RS20 -21.4pt・📆FOMC明け
  > 【業態】クラウド会計中心の法人向けバックオフィスSaaS事業が柱。個人向け家計簿アプリも。
  > 【いま】終値6,160円・直近5日-6.17%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】🟡やや割高（2.8/7）— PER—倍・PEG—・52週64.4% ／ 💰単元61.6万円
  > 【戦略】当日高値超えの逆指値6273円で順張り参戦を検討。上限6335.7円・SL6012円目安
- 2331 ＡＬＳＯＫ｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1496.5｜💰14.7万｜—｜
- 3091 ブロンコビリー｜stf_kakuhen/dm_reversal/changepoint🔔/granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜2927｜💰29.1万｜—｜
- 6850 チノー｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜1985｜💰20.4万｜—｜
- 4503 アステラス製薬（アステラス）｜stf_kakuhen｜⚡好調｜🟡やや割高｜FAIL_INSEN｜2895.5｜💰29.4万｜—｜
- 1980 ダイダン｜stf_kakuhen/ai_momentum｜⚡好調｜⚪妥当｜PASS｜3475｜💰34.8万｜逆指値3515(上限3550.2) SL3299.4・乖離1.2%｜⚠日程不明・📐進捗 上振れ 52.8%・📆FOMC明け
  > 【業態】総合設備老舗。空調・電気・水道衛生工事に強み。関西地盤から首都圏に。
  > 【いま】終値3,475円・直近5日-1.14%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（3.0/7）— PER15.00倍・PEG0.797・52週83.5% ／ 💰単元34.8万円
  > 【戦略】当日高値超えの逆指値3515円で順張り参戦を検討。上限3550.2円・SL3299.4円目安
- 6016 ジャパンエンジン｜stf_kakuhen｜⚡好調｜⚪妥当｜PASS｜10350｜💰103.5万｜逆指値10450(上限10554.5) SL9813.6・乖離1.0%｜⚠日程不明・⚠1単元でリスク枠超過（63640円）・⚠市場に劣後 RS20 -7.9pt・📆FOMC明け
  > 【業態】船舶用ディーゼル機関専業。三菱重と資本関係。アンモニア燃料、水素エンジンに注力。
  > 【いま】終値10,350円・直近5日-0.58%（材料未確認）
  > 【調子】⚡好調（5/13） — ⚠減速・⚠下期依存
  > 【水準】⚪妥当（4.0/7）— PER15.75倍・PEG0.883・52週33.8% ／ 💰単元103.5万円
  > 【戦略】当日高値超えの逆指値10450円で順張り参戦を検討。上限10554.5円・SL9813.6円目安／⚠1単元リスク63640円（枠超過）
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜FAIL_INSEN｜4150｜💰41.9万｜—｜
- 3932 アカツキ｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_UWAHIGE｜1607｜💰15.2万｜—｜
- 9434 ソフトバンク｜ai_reversal/stf_kakuhen/sr_universe/granville_tenkan｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜244.1｜💰2.4万｜—｜
- 7366 ＬＩＴＡＬＩＣＯ（りたりこ）｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜🔴過熱｜PASS｜1976｜💰19.8万｜逆指値1978(上限1997.8) SL1858.4・乖離0.1%・⏸位置不適(25MA下 -2.09%)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・⚠市場に劣後 RS20 -5.2pt・📆FOMC明け
  > 【業態】障害者向けの支援事業を展開。就労支援、発達障害児支援、家族向けなど。
  > 【いま】終値1,976円・直近5日-1.50%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】🔴過熱（0.0/7）— PER18.23倍・PEG—・52週81.8% ／ 💰単元19.8万円
  > 【戦略】当日高値超えの逆指値1978円で順張り参戦を検討。上限1997.8円・SL1858.4円目安
- 9048 名古屋鉄道｜value_gap｜⚡好調｜⚪妥当｜FAIL_INSEN｜1974｜💰19.8万｜—｜
## グランビル銘柄
- 4587 Peptidream Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜847｜💰10.4万｜—｜
- 5411 JFEホールディングス｜sr_universe/granville_tenkan｜🔥絶好調｜💎割安｜PASS｜1858｜💰18.6万｜逆指値1862.5(上限1881.1) SL1749.8・乖離0.2%｜⚠日程不明・📆FOMC明け
  > 【業態】川崎製鉄とNKKが統合。粗鋼生産国内シェア高。商社、エンジニアリング事業なども。
  > 【いま】終値1,858円・直近5日-0.16%・📌その他重要開示JFE GROUP REPORT 2025　- Integrated Report -
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER9.09倍・PEG0.102・52週39.2% ／ 💰単元18.6万円
  > 【戦略】当日高値超えの逆指値1862.5円で順張り参戦を検討。上限1881.1円・SL1749.8円目安
- 9279 GIFT HOLDINGS INC.｜granville_tenkan/granville_oshime｜🔥絶好調｜🟢値頃｜PASS｜2413｜💰24.1万｜逆指値2430(上限2454.3) SL2283.3・乖離0.7%・⏸位置不適(25MA下 -3.53%)｜📑TOPIX低減対象（次 01/29 第2回/8）・⏰決算 12/15(残4営業日)・⚠市場に劣後 RS20 -6.7pt・📆FOMC明け
  > 【業態】「横浜家系」などのラーメン店を運営。食材や開業のプロデュース事業に注力。
  > 【いま】終値2,413円・直近5日-2.58%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】🟢値頃（5.6/7）— PER32.05倍・PEG0.677・52週73.0% ／ 💰単元24.1万円
  > 【戦略】当日高値超えの逆指値2430円で順張り参戦を検討。上限2454.3円・SL2283.3円目安
- 6013 Takuma Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3245｜💰31.4万｜—｜
- 3252 JINUSHI Co.,Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜PASS｜2866｜💰28.7万｜逆指値2867(上限2895.7) SL2694・乖離0.0%・⏸位置不適(52週 23.7%)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆FOMC明け
  > 【業態】商業施設を開発、投資家向けに売却。テナント募集に強み。私募リート運用も。
  > 【いま】終値2,866円・直近5日+0.74%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】💎割安（7.0/7）— PER6.98倍・PEG0.217・52週23.7% ／ 💰単元28.7万円
  > 【戦略】当日高値超えの逆指値2867円で順張り参戦を検討。上限2895.7円・SL2694円目安
- 8012 Nagase & Co., Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1203.5｜💰12.1万｜—｜
- 6482 Yushin Company｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜708｜💰7.1万｜—｜
- 141A TRIAL Holdings.Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜4030｜💰40.8万｜—｜
- 4523 エーザイ｜granville_tenkan｜🔥絶好調｜⚪妥当｜PASS｜5526｜💰55.3万｜⛔提案なし(指名鮮度切れ 19営業日)｜⚠日程不明
  > 【業態】製薬大手。神経系と消化器系がん関連に強み。認知症薬分野に進出。
  > 【いま】終値5,526円・直近5日-0.75%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】⚪妥当（3.0/7）— PER29.84倍・PEG0.662・52週90.2% ／ 💰単元55.3万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 19営業日)）
- 8697 Japan Exchange Group, Inc.｜changepoint🔔/changepoint/granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2238.5｜💰22.2万｜—｜
- 3402 Toray Industries, Inc.｜granville_tenkan｜🔥絶好調｜🔴過熱｜PASS｜1445｜💰14.4万｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明・織り込み済みの可能性（押し目待ち推奨圏）
  > 【業態】合繊最大手。炭素繊維は世界トップ。医薬、電子材料、水処理用逆浸透膜も。
  > 【いま】終値1,445円・直近5日-2.23%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】🔴過熱（0.0/7）— PER19.14倍・PEG—・52週84.6% ／ 💰単元14.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 4023 Kureha Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜PASS｜4270｜💰42.7万｜逆指値4280(上限4322.8) SL4018.5・乖離0.2%｜⚠日程不明・📆FOMC明け
  > 【業態】化学中堅。樹脂品、高機能材、医・農薬、脱プラスチック材注力。フッ素樹脂に強み。
  > 【いま】終値4,270円・直近5日+1.55%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.6/7）— PER18.14倍・PEG0.106・52週54.5% ／ 💰単元42.7万円
  > 【戦略】当日高値超えの逆指値4280円で順張り参戦を検討。上限4322.8円・SL4018.5円目安
- 9006 Keikyu Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜PASS｜1564｜💰15.6万｜逆指値1566.5(上限1582.2) SL1471.6・乖離0.2%・⏸位置不適(25MA下 -1.0%)｜⚠日程不明・📐進捗 遅れ -20.6%・📆FOMC明け
  > 【業態】京浜・三浦半島が地盤。品川・羽田・横浜を核に沿線再開発を推進。
  > 【いま】終値1,564円・直近5日+0.74%（材料未確認）
  > 【調子】⚡好調（7/13） — ⚠進捗遅れ・⚠下期依存
  > 【水準】🟢値頃（5.0/7）— PER13.48倍・PEG0.257・52週57.7% ／ 💰単元15.6万円
  > 【戦略】当日高値超えの逆指値1566.5円で順張り参戦を検討。上限1582.2円・SL1471.6円目安
- 9075 福山通運｜granville_oshime/granville_tenkan｜⚡好調｜⚪妥当｜PASS｜6550｜💰65.5万｜⛔提案なし(指名鮮度切れ 18営業日)｜⚠日程不明・📐進捗 上振れ 10.4%
  > 【業態】西日本地盤の路線トラック大手。小口雑貨に強み。セイノーHDと共同運送を推進。
  > 【いま】終値6,550円・直近5日+1.08%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（4.0/7）— PER13.03倍・PEG0.402・52週82.0% ／ 💰単元65.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 18営業日)）
- 8803 Heiwa Real Estate Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜PASS｜2349｜💰23.5万｜逆指値2351(上限2374.5) SL2209・乖離0.1%｜⚠日程不明・📐進捗 上振れ 24.6%・📆FOMC明け
  > 【業態】各地の証券取引所賃貸が収益源。一般賃貸、マンション分譲なども。REIT強化。
  > 【いま】終値2,349円・直近5日+2.40%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟡やや割高（2.0/7）— PER13.49倍・PEG87.565・52週48.6% ／ 💰単元23.5万円
  > 【戦略】当日高値超えの逆指値2351円で順張り参戦を検討。上限2374.5円・SL2209円目安
- 1938 NIPPON RIETEC CO., LTD.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2804｜💰28.0万｜—｜
- 1941 CHUDENKO CORPORATION｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜5260｜💰52.6万｜—｜
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜2979｜💰30.0万｜—｜
- 2502 Asahi Group Holdings, Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1825.5｜💰17.9万｜—｜
- 3569 Seiren Co.,Ltd.｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜PASS｜3495｜💰35.0万｜逆指値3505(上限3540.1) SL3290・乖離0.3%｜⚠日程不明・📆FOMC明け
  > 【業態】総合繊維会社。染色技術に強み。車用シート・エアバッグ材が主力。化粧品育成。
  > 【いま】終値3,495円・直近5日-1.41%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（4.0/7）— PER11.58倍・PEG0.851・52週70.7% ／ 💰単元35.0万円
  > 【戦略】当日高値超えの逆指値3505円で順張り参戦を検討。上限3540.1円・SL3290円目安
- 4091 Nippon Sanso Holdings Corporation｜granville_tenkan｜⚡好調｜🔴過熱｜PASS｜6364｜💰63.6万｜逆指値6374(上限6437.7) SL5982.2・乖離0.2%｜⚠日程不明・📐進捗 上振れ 16.9%・⚠1単元でリスク枠超過（39180円）・📆FOMC明け
  > 【業態】三菱ケミカルグループ傘下で工業用ガスはトップ。電子向け世界3強。魔法瓶サーモスも。
  > 【いま】終値6,364円・直近5日-0.55%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🔴過熱（0.0/7）— PER21.03倍・PEG2.616・52週92.5% ／ 💰単元63.6万円
  > 【戦略】当日高値超えの逆指値6374円で順張り参戦を検討。上限6437.7円・SL5982.2円目安／⚠1単元リスク39180円（枠超過）
- 8934 Sun Frontier Fudousan Co., Ltd.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_UWAHIGE｜2324｜💰23.2万｜—｜
- 4554 Fuji Pharma Co., Ltd.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜1702｜💰17.2万｜—｜
- 5930 Bunka Shutter Co., Ltd.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1869｜💰18.7万｜—｜
- 8804 東京建物｜granville_tenkan｜⚡好調｜⚪妥当｜PASS｜3362｜💰33.6万｜逆指値3370(上限3403.7) SL3163.1・乖離0.2%・⏸位置不適(52週 21.6%)｜⚠日程不明・📆FOMC明け
  > 【業態】総合不動産。ビル賃貸が主力。マンション分譲やシニア向け住宅、駐車場なども。
  > 【いま】終値3,362円・直近5日+1.45%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（4.0/7）— PER10.71倍・PEG1.577・52週21.6% ／ 💰単元33.6万円
  > 【戦略】当日高値超えの逆指値3370円で順張り参戦を検討。上限3403.7円・SL3163.1円目安
- 2206 江崎グリコ｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜5221｜💰51.7万｜—｜
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1761｜💰17.5万｜—｜
- 9513 Electric Power Development Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜PASS｜4019｜💰40.2万｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明・📐進捗 上振れ 18.7%・⚠業績基調が下向き（🔻悪化）
  > 【業態】電力各社への電力卸。石炭火力と水力が電源。大間原発の建設停滞。
  > 【いま】終値4,019円・直近5日-1.62%（材料未確認）
  > 【調子】🔻悪化（5/13）
  > 【水準】🟡やや割高（2.0/7）— PER8.74倍・PEG—・52週66.9% ／ 💰単元40.2万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 1820 Nishimatsu Construction Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜5661｜💰56.6万｜—｜
- 5423 Tokyo Steel Manufacturing Co., Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜1677｜💰16.8万｜—｜
- 2264 Morinaga Milk Industry Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜PASS｜1276.5｜💰12.8万｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 【業態】乳業大手。乳飲料、アイス、チーズなど好採算、高シェア製品強み。乳酸菌の販売も。
  > 【いま】終値1,276円・直近5日+3.57%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（0.0/7）— PER17.93倍・PEG3.054・52週80.1% ／ 💰単元12.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜✅順調｜🟢値頃｜FAIL_UWAHIGE｜2332｜💰23.4万｜—｜
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan/sr_universe｜🔻悪化｜⚪妥当｜PASS｜2317.5｜💰23.2万｜逆指値2319(上限2342.2) SL2178.9・乖離0.1%・⏸位置不適(25MA下 -0.52%)｜⚠日程不明・📐進捗 上振れ 33.0%・⚠業績基調が下向き（🔻悪化）・📆FOMC明け
  > 【業態】住宅大手。戸建て、マンション、都市開発など。賃貸住宅・商業・物流施設を展開。
  > 【いま】終値2,318円・直近5日+0.00%（材料未確認）
  > 【調子】🔻悪化（3/13）
  > 【水準】⚪妥当（4.0/7）— PER10.01倍・PEG—・52週32.1% ／ 💰単元23.2万円
  > 【戦略】当日高値超えの逆指値2319円で順張り参戦を検討。上限2342.2円・SL2178.9円目安
- 7988 Nifco Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜2545｜💰25.5万｜—｜
- 9045 Keihan Holdings Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜PASS｜3196｜💰32.0万｜⛔提案なし(指名鮮度切れ 19営業日)｜⚠日程不明・📐進捗 上振れ 18.8%・⚠業績基調が下向き（⚠減速）
  > 【業態】大阪京都間が主力の私鉄。京都観光に強み。中之島線沿線の開発に力。
  > 【いま】終値3,196円・直近5日-0.41%（材料未確認）
  > 【調子】⚠減速（3/13） — 減収
  > 【水準】⚪妥当（3.0/7）— PER10.75倍・PEG—・52週29.5% ／ 💰単元32.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 19営業日)）
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜1021｜💰10.2万｜—｜
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜PASS｜891.2｜💰8.9万｜逆指値893(上限901.9) SL838.5・乖離0.2%・⏸位置不適(25MA下 -1.16%／52週 16.8%)｜⚠日程不明・📐進捗 遅れ -34.8%・📆FOMC明け
  > 【業態】総合不動産大手。「プラウド」ブランドの分譲マンションと不動産投信に強み。
  > 【いま】終値891円・直近5日+0.47%（材料未確認）
  > 【調子】✅順調（3/13） — ⚠減速・⚠進捗遅れ・⚠下期依存
  > 【水準】🟡やや割高（2.8/7）— PER8.89倍・PEG5.062・52週16.8% ／ 💰単元8.9万円
  > 【戦略】当日高値超えの逆指値893円で順張り参戦を検討。上限901.9円・SL838.5円目安
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜2106｜💰21.5万｜—｜
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜PASS｜2554｜💰25.5万｜逆指値2557(上限2582.6) SL2402.6・乖離0.1%・⏸位置不適(25MA下 -1.82%／52週 27.4%)｜⚠日程不明・📐進捗 上振れ 18.6%・📆FOMC明け
  > 【業態】神奈川、私鉄大手。横浜駅前を再開発。都心へ直通乗入で沿線価値が向上。
  > 【いま】終値2,554円・直近5日+0.31%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🟡やや割高（2.8/7）— PER11.46倍・PEG—・52週27.4% ／ 💰単元25.5万円
  > 【戦略】当日高値超えの逆指値2557円で順張り参戦を検討。上限2582.6円・SL2402.6円目安
- 4204 Sekisui Chemical Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜PASS｜2667.5｜💰26.7万｜逆指値2673.5(上限2700.2) SL2512.1・乖離0.2%｜⚠日程不明・📐進捗 上振れ 18.3%・📆FOMC明け
  > 【業態】ユニット型住宅で先駆。高機能樹脂、環境・ライフラインが主軸。医療関連も注力。
  > 【いま】終値2,668円・直近5日-1.98%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🟡やや割高（2.0/7）— PER14.17倍・PEG3.472・52週51.3% ／ 💰単元26.7万円
  > 【戦略】当日高値超えの逆指値2673.5円で順張り参戦を検討。上限2700.2円・SL2512.1円目安
- 4540 Tsumura & Co.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜3956｜💰39.4万｜—｜
- 8801 三井不動産｜granville_tenkan/sr_universe｜➖横ばい｜⚪妥当｜PASS｜1532.5｜💰15.3万｜逆指値1533.5(上限1548.8) SL1440.5・乖離0.1%・⏸位置不適(25MA下 -2.1%／52週 17.5%)｜⚠日程不明・📐進捗 遅れ -16.9%・📆FOMC明け
  > 【業態】総合不動産、最大手。ビル賃貸が主力。街づくり主体に分譲、ホテル、商施設。
  > 【いま】終値1,532円・直近5日+1.26%（材料未確認）
  > 【調子】➖横ばい（2/13） — ⚠進捗遅れ
  > 【水準】⚪妥当（3.0/7）— PER14.47倍・PEG26.973・52週17.5% ／ 💰単元15.3万円
  > 【戦略】当日高値超えの逆指値1533.5円で順張り参戦を検討。上限1548.8円・SL1440.5円目安
- 9404 Nippon Television Holdings, Inc.｜granville_tenkan｜🔻悪化｜⚪妥当｜PASS｜2863.5｜💰28.6万｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明・⚠業績基調が下向き（🔻悪化）
  > 【業態】読売グループの民放大手。視聴率でトップ争い。動画配信「Hulu」、フィットネスも。
  > 【いま】終値2,864円・直近5日-0.35%（材料未確認）
  > 【調子】🔻悪化（2/13）
  > 【水準】⚪妥当（3.0/7）— PER13.54倍・PEG—・52週16.3% ／ 💰単元28.6万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 9007 Odakyu Electric Railway Co., Ltd.｜granville_tenkan｜➖横ばい｜🔴過熱｜PASS｜1774.5｜💰17.7万｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明
  > 【業態】新宿拠点で箱根、江ノ島など観光も強み。複々線で沿線強化。新宿再開発。
  > 【いま】終値1,774円・直近5日+0.71%（材料未確認）
  > 【調子】➖横ばい（2/13）
  > 【水準】🔴過熱（1.4/7）— PER15.51倍・PEG—・52週70.8% ／ 💰単元17.7万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 4528 ONO Pharmaceutical Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜2513｜💰25.4万｜—｜
- 1928 積水ハウス｜granville_tenkan/sr_universe｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜3348｜💰33.4万｜—｜
- 7649 Sugi Holdings Co.,Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜1336.5｜💰13.2万｜—｜
- 9025 Konoike Transport Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜2813｜💰28.1万｜—｜
- 6072 ERTH Group Co.,Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜PASS｜939｜💰9.4万｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明・⚠業績基調が下向き（🔻悪化）
  > 【業態】地盤解析や品質証明の請負。工事は担わない。FC展開。個人住宅に進出。
  > 【いま】終値939円・直近5日+22.91%（材料未確認）
  > 【調子】🔻悪化（1/13） — 赤字・上限適用・⚠減速
  > 【水準】🟡やや割高（2.8/7）— PER—倍・PEG—・52週43.0% ／ 💰単元9.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 9869 Kato Sangyo Co., Ltd.｜granville_tenkan/granville_oshime｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜6630｜💰66.3万｜—｜
- 9605 Toei Company, Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜6160｜💰61.7万｜—｜
- 9936 Ohsho Food Service Corp.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜2939｜💰29.3万｜—｜
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜3045｜💰29.9万｜—｜
- 9401 東京放送ホールディングス｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜6455｜💰64.6万｜—｜
- 1969 Takasago Thermal Engineering Co., Ltd.｜granville_tenkan｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜4391｜💰44.0万｜—｜
- 7181 JAPAN POST INSURANCE Co., Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_INSEN｜1778｜💰18.1万｜—｜
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜1394｜💰13.9万｜—｜
- 5101 Yokohama Rubber Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜7369｜💰73.9万｜—｜
- 2432 DeNA Co., Ltd.｜granville_tenkan｜取得不可｜⚪妥当｜PASS｜2756｜💰27.6万｜逆指値2758(上限2785.6) SL2591.6・乖離0.1%｜⚠日程不明・📆FOMC明け
  > 【業態】交流サイト「モバゲー」運営。ゲーム課金が収益の柱。AI、医療関連など多角化展開。
  > 【いま】終値2,756円・直近5日+5.27%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⚪妥当（4.2/7）— PER—倍・PEG—・52週82.0% ／ 💰単元27.6万円
  > 【戦略】当日高値超えの逆指値2758円で順張り参戦を検討。上限2785.6円・SL2591.6円目安
- 4543 Terumo Corporation｜granville_tenkan｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜2498｜💰25.0万｜—｜
- 3401 Teijin Limited｜granville_tenkan/granville_oshime｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜PASS｜1768｜💰17.7万｜逆指値1773(上限1790.7) SL1665.7・乖離0.3%｜⚠日程不明・📆FOMC明け
  > 【業態】合繊大手。炭素繊維で世界2位。化成品と医薬医療の3本柱。ヘルスケア事業も。
  > 【いま】終値1,768円・直近5日-0.42%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】⚪妥当（3.5/7）— PER6.83倍・PEG—・52週81.3% ／ 💰単元17.7万円
  > 【戦略】当日高値超えの逆指値1773円で順張り参戦を検討。上限1790.7円・SL1665.7円目安
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜PASS｜2715｜💰27.1万｜⛔提案なし(材料後出し)｜⚠日程不明・⚡材料後出し
  > 【業態】スマホゲーム大手。「パズル&ドラゴンズ」が収益の柱。PCオンライン・家庭用ゲームも。
  > 【いま】終値2,715円・直近5日+5.15%・📌その他重要開示Simple Auto-Battle RPG for Smartphones 'Ragnarok: Adventures' Official Service Launches on December 9, 2026 (Wed)!
  > 【調子】業績データ取得不可(売上予想非開示)（—/13）
  > 【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週97.7% ／ 💰単元27.1万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 4765 ＳＢＩグローバルアセットマネジメント｜granville_tenkan/granville_oshime｜取得不可｜⏸判定不能｜FAIL_INSEN｜578｜💰5.8万｜—｜
- 4888 STELLA PHARMA CORPORATION｜granville_tenkan｜未評価｜—｜FAIL_INSEN｜419｜💰—｜—｜
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3210｜💰31.6万｜—｜
- 9344 Axis Consulting Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1465｜💰14.7万｜—｜
- 4611 Dai Nippon Toryo Company, Limited｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1879｜💰19.3万｜—｜
- 3053 Pepper Food Service Co., Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜221｜💰2.3万｜—｜
- 446A Northsand, Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2981｜💰29.3万｜—｜
- 9551 METAWATER Co.Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3790｜💰38.0万｜—｜
- 3864 Mitsubishi Paper Mills, Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1248｜💰12.6万｜—｜
- 7846 PILOT Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜PASS｜2114｜💰21.1万｜⛔型不一致(既に支持帯以下)｜⚠日程不明・📐進捗 上振れ 16.6%
  > 【業態】筆記具最大手。ボールペンが主力。インク吸引式万年筆で首位。海外比率高い。
  > 【いま】終値2,114円・直近5日-1.56%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】⚪妥当（4.2/7）— PER14.51倍・PEG0.711・52週83.2% ／ 💰単元21.1万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜4520｜💰45.0万｜—｜
- 4443 Ｓａｎｓａｎ｜changepoint🔔/granville_oshime/granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜1891｜💰18.8万｜—｜
- 7537 Marubun Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2132｜💰21.2万｜—｜
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2194｜💰23.0万｜—｜
- 4919 Milbon Co., Ltd.｜granville_oshime｜🔥絶好調｜🟡やや割高｜PASS｜3745｜💰37.5万｜指値3698.4 SL3642.2・乖離-1.2%｜⚠日程不明・📐進捗 上振れ 35.7%・📆FOMC明け
  > 【業態】美容院向けヘア化粧品専業で首位。ヘアケア製品や染毛剤など。ECで個人取込。
  > 【いま】終値3,745円・直近5日-1.96%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】🟡やや割高（2.8/7）— PER25.48倍・PEG1.081・52週88.5% ／ 💰単元37.5万円
  > 【戦略】3698.4円までの押し目を指値で待つ。SL3642.2円（25日線基準）
- 7970 Shin-Etsu Polymer Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜2317｜💰23.3万｜—｜
- 456A Human Made Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1680｜💰16.9万｜—｜
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜342.7｜💰3.4万｜—｜
- 3547 UNISIA HOLDINGS CO.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜2069｜💰20.7万｜—｜
- 1762 Takamatsu Construction Group Co., Ltd.｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜4230｜💰42.1万｜—｜
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜2183｜💰21.8万｜—｜
- 2384 ＳＢＳホールディングス｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜5860｜💰59.1万｜—｜
- 6947 図研｜granville_rebound/granville_oshime｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜5930｜💰58.6万｜—｜
- 2326 Digital Arts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜6860｜💰67.9万｜—｜
- 3479 TKP Corporation｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜2010｜💰19.2万｜—｜
- 4498 Cybertrust Japan Co.Ltd.｜granville_oshime/changepoint🔔🔔/changepoint｜⚡好調｜🔴過熱｜FAIL_INSEN｜2346｜💰25.5万｜—｜
- 4475 Hennge K.K.｜changepoint🔔🔔/granville_oshime/changepoint｜⚡好調｜🔴過熱｜FAIL_INSEN｜3220｜💰32.2万｜—｜
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜725｜💰7.3万｜—｜
- 7947 FP Corporation｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜3255｜💰32.9万｜—｜
- 9470 Gakken Holdings Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜PASS｜1096｜💰11.0万｜指値1069.9 SL1064.6・乖離-2.4%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆FOMC明け
  > 【業態】教育関連出版大手。学習参考書や図鑑で首位。高齢者施設、保育園も。
  > 【いま】終値1,096円・直近5日+1.67%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（3.0/7）— PER12.26倍・PEG1.954・52週72.4% ／ 💰単元11.0万円
  > 【戦略】1069.9円までの押し目を指値で待つ。SL1064.6円（25日線基準）
- 4373 Simplex Holdings,Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜1354｜💰13.1万｜—｜
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜956｜💰9.4万｜—｜
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜2192｜💰22.1万｜—｜
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜5420｜💰53.9万｜—｜
- 436A CyberSolutions, Inc.｜granville_oshime｜✅順調｜⚪妥当｜PASS｜1585｜💰15.8万｜⛔型不一致(既に支持帯以下)｜
  > 【業態】法人向けクラウドメールサービス等コミュニケーションツールやサイバーセキュリティ事業を展開。
  > 【いま】終値1,585円・直近5日+0.25%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】⚪妥当（4.2/7）— PER21.02倍・PEG1.043・52週48.9% ／ 💰単元15.8万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 9889 JBCC Holdings Inc.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜2126｜💰21.1万｜—｜
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜6060｜💰59.7万｜—｜
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜3185｜💰31.4万｜—｜
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜5770｜💰59.5万｜—｜
- 5133 Terilogy Holdings Corporation｜granville_rebound/granville_oshime｜➖横ばい｜⚪妥当｜FAIL_INSEN｜387｜💰3.9万｜—｜
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜1849｜💰18.2万｜—｜
- 9824 Senshu Electric Co., Ltd.｜granville_oshime/granville_rebound｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜7130｜💰66.6万｜—｜
- 2664 Cawachi Limited｜granville_oshime｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜4210｜💰41.6万｜—｜
- 3697 SHIFT, Inc.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜1248｜💰12.3万｜—｜
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜2242｜💰22.4万｜—｜
- 4686 JUSTSYSTEMS CORPORATION｜granville_oshime｜取得不可｜⏸判定不能｜PASS｜4825｜💰48.2万｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明
  > 【業態】日本語変換、法人向けソフト等を展開。通信教育が拡大。キーエンスの持分法適用。
  > 【いま】終値4,825円・直近5日+2.33%（材料未確認）
  > 【調子】取得不可（—/13） — ⚠減速
  > 【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週76.4% ／ 💰単元48.2万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 5027 AnyMind Group Inc.｜granville_rebound｜🚀確変｜🟢値頃｜FAIL_INSEN｜582｜💰5.8万｜—｜
- 7360 ONDECK Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜865｜💰8.6万｜—｜
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜PASS｜996｜💰10.0万｜終値指値996 SL970｜📆FOMC明け
  > 【業態】三井物産系。塗料中堅。二輪車用で最大手。住宅、機械用も。粉体塗料に力。
  > 【いま】終値996円・直近5日-0.99%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.6/7）— PER6.01倍・PEG0.011・52週42.4% ／ 💰単元10.0万円
  > 【戦略】当日終値996円の指値で反転を取りにいく。SL970円（直近5日安値）
- 6317 Kitagawa Corporation｜granville_rebound｜🔥絶好調｜🟢値頃｜PASS｜3005｜💰30.1万｜⛔提案なし(指名鮮度切れ 20営業日)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 78.2%
  > 【業態】コンクリートプラント、鋳造部品、工作機械・器具、産業機械等を展開。海外にも拠点。
  > 【いま】終値3,005円・直近5日+5.40%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.0/7）— PER7.89倍・PEG0.085・52週99.7% ／ 💰単元30.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 7713 Sigma Koki Co., Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜PASS｜2762｜💰27.6万｜終値指値2762 SL2505｜📆FOMC明け
  > 【業態】レーザー関連部品やユニット・システムの総合力に強み。半導体、液晶製造装置向け。
  > 【いま】終値2,762円・直近5日+4.58%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.0/7）— PER13.22倍・PEG0.209・52週52.1% ／ 💰単元27.6万円
  > 【戦略】当日終値2762円の指値で反転を取りにいく。SL2505円（直近5日安値）
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜219｜💰2.2万｜—｜
- 3696 CERES INC.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1885｜💰18.7万｜—｜
- 7609 Daitron Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜PASS｜3825｜💰38.2万｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明・📐進捗 上振れ 26.2%
  > 【業態】電子部品卸中堅。製造装置にも強み。スイッチ電源など自社製造製品に注力。
  > 【いま】終値3,825円・直近5日+1.86%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER11.45倍・PEG0.342・52週57.4% ／ 💰単元38.2万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 8050 SEIKO GROUP CORPORATION｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜8200｜💰83.5万｜—｜
- 5256 Fusic Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜PASS｜2643｜💰26.4万｜⛔提案なし(指名鮮度切れ 18営業日)｜⚠日程不明・📐進捗 遅れ -66.0%
  > 【業態】研究機関向けシステム開発やIoT・クラウド・AI活用したデジタルトランスフォーメーション事業。
  > 【いま】終値2,643円・直近5日-5.27%（材料未確認）
  > 【調子】🔥絶好調（9/13） — ⚠進捗遅れ・⚠下期依存
  > 【水準】🟢値頃（5.0/7）— PER18.64倍・PEG0.101・52週29.7% ／ 💰単元26.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 18営業日)）
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜PASS｜3165｜💰31.6万｜終値指値3165 SL2920｜⏰決算 12/15(残4営業日)・📆FOMC明け
  > 【業態】小売店クラウド型POSレジ・スマホアプリ「スマレジ」開発販売。中小事業社需要に注力。
  > 【いま】終値3,165円・直近5日+6.78%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】⚪妥当（3.0/7）— PER21.93倍・PEG0.854・52週55.1% ／ 💰単元31.6万円
  > 【戦略】当日終値3165円の指値で反転を取りにいく。SL2920円（直近5日安値）
- 5033 Nulab Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜1217｜💰12.1万｜—｜
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜433｜💰4.3万｜—｜
- 4937 Waqoo Inc.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜1985｜💰20.2万｜—｜
- 9104 Mitsui O.S.K.Lines,Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜PASS｜6899｜💰69.0万｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明・📐進捗 遅れ -11.1%
  > 【業態】海運大手。鉄鉱石、タンカー、LNG船、不定期便強み。コンテナ船は統合。環境に注力。
  > 【いま】終値6,899円・直近5日+0.09%（材料未確認）
  > 【調子】⚡好調（7/13） — ⚠進捗遅れ
  > 【水準】🟢値頃（5.0/7）— PER7.91倍・PEG0.117・52週75.5% ／ 💰単元69.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 428A Cypress Holdings Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜1408｜💰14.2万｜—｜
- 4040 NANKAI CHEMICAL COMPANY LIMITED｜granville_rebound｜⚡好調｜💎割安｜PASS｜3655｜💰36.5万｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明・📐進捗 上振れ 20.1%
  > 【業態】化学工業薬品、農薬、医薬部外品など基礎化学品製造。カセイソーダ、塩加工も。
  > 【いま】終値3,655円・直近5日-1.75%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】💎割安（6.0/7）— PER5.81倍・PEG0.176・52週44.3% ／ 💰単元36.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 7083 AHC Group Inc｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜1002｜💰10.3万｜—｜
- 3850 INTRAMART CORPORATION｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜3200｜💰32.0万｜—｜
- 3763 Pro-Ship Incorporated｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1758｜💰17.6万｜—｜
- 6638 Mimaki Engineering Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜2073｜💰20.7万｜⛔提案なし(指名鮮度切れ 11営業日)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 上振れ 20.3%
  > 【業態】広告・看板向け大型プリンター製造。世界首位級。産業、衣料向け強み。FA参入。
  > 【いま】終値2,073円・直近5日+3.86%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（4.0/7）— PER8.97倍・PEG0.894・52週61.1% ／ 💰単元20.7万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 7826 フルヤ金属｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜8430｜💰86.3万｜—｜
- 7213 LECIP Holdings Corporation｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜596｜💰5.9万｜—｜
- 4667 Aisan Technology Co.,Ltd.｜granville_rebound/changepoint/changepoint🔔｜⚡好調｜🟢値頃｜FAIL_INSEN｜671｜💰7.0万｜—｜
- 6904 Harada Industry Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜609｜💰6.2万｜—｜
- 4052 Ficha Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_INSEN｜555｜💰5.7万｜—｜
- 3371 ソフトクリエイトホールディングス｜granville_rebound｜✅順調｜🔴過熱｜PASS｜2252｜💰22.5万｜⛔提案なし(指名鮮度切れ 21営業日)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
  > 【業態】ITソリューション、ECサイト構築パッケージが主力。IT、EC関連のクラウド、ソリューション事業注力。
  > 【いま】終値2,252円・直近5日+9.96%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（1.0/7）— PER13.55倍・PEG147.785・52週88.9% ／ 💰単元22.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 21営業日)）
- 4025 多木化学｜granville_rebound｜✅順調｜🔴過熱｜FAIL_INSEN｜5870｜💰60.6万｜—｜
- 4396 System Support Holdings Inc.｜granville_rebound｜✅順調｜⚪妥当｜PASS｜1372｜💰13.7万｜⛔提案なし(指名鮮度切れ 15営業日)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📐進捗 遅れ -47.2%
  > 【業態】ITシステム開発。データベースやクラウドの移行・基盤構築を展開。作業管理に強み。
  > 【いま】終値1,372円・直近5日+8.03%（材料未確認）
  > 【調子】✅順調（3/13） — ⚠減速・⚠進捗遅れ
  > 【水準】⚪妥当（4.0/7）— PER13.10倍・PEG0.871・52週65.8% ／ 💰単元13.7万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 5599 S&J Corporation｜granville_rebound｜✅順調｜🟡やや割高｜FAIL_INSEN｜1494｜💰14.8万｜—｜
- 6676 BUFFALO INC.｜granville_rebound｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜3415｜💰34.4万｜—｜
- 4849 en Inc.｜granville_rebound｜⚠減速｜⏸判定不能（時価総額不整合）｜FAIL_UWAHIGE｜1625｜💰—｜—｜
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化｜⚪妥当｜PASS｜1175｜💰11.8万｜終値指値1175 SL1023｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・⚠業績基調が下向き（🔻悪化）・ℹ相対強い RS20 11.2pt・📆FOMC明け
  > 【業態】三菱系の機械専門商社。環境・化学・機械が主。生活関連も。プラントに強み。
  > 【いま】終値1,175円・直近5日+15.08%（材料未確認）
  > 【調子】🔻悪化（2/13） — ⚠進捗遅れ
  > 【水準】⚪妥当（4.2/7）— PER—倍・PEG—・52週87.8% ／ 💰単元11.8万円
  > 【戦略】当日終値1175円の指値で反転を取りにいく。SL1023円（直近5日安値）
- 3909 Showcase, Inc. (Japan)｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜434｜💰4.7万｜—｜
- 4884 Kringle Pharma, Inc.｜granville_rebound｜⚠減速｜🔴過熱｜FAIL_INSEN｜613｜💰6.5万｜—｜
- 3858 Ubiquitous AI Corporation｜granville_rebound｜⚠減速｜⚪妥当｜FAIL_INSEN｜700｜💰7.2万｜—｜
- 3845 I-Freek Mobile Inc.｜granville_rebound｜🔻悪化｜⚪妥当｜PASS_DOJI｜284｜💰2.8万｜逆指値294(上限296.9) SL272・乖離3.5%・⏳確認足待ち｜⚠日程不明・📐進捗 遅れ -10.6%・⚠業績基調が下向き（🔻悪化）・⚠市場に劣後 RS20 -19.5pt・📆FOMC明け
  > 【業態】スマホ向け情報配信からコンテンツ制作にシフト。クリエイター支援。アプリやLINEスタンプも。
  > 【いま】終値284円・直近5日-11.53%（材料未確認）
  > 【調子】🔻悪化（1/13） — 赤字・上限適用
  > 【水準】⚪妥当（3.0/7）— PER—倍・PEG—・52週53.2% ／ 💰単元2.8万円
  > 【戦略】当日高値超えの逆指値294円で順張り参戦を検討。上限296.9円・SL272円目安
- 3565 Ascentech KK｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜439｜💰4.4万｜—｜
- 4240 Cluster Technology Co., Ltd.｜granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜456｜💰4.6万｜—｜
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可｜💎割安｜PASS｜286｜💰2.9万｜終値指値286 SL275｜⚠日程不明・📆FOMC明け
  > 【業態】建設業者向け建築図面・現場管理アプリ「SPIDERPLUS」の開発・販売。
  > 【いま】終値286円・直近5日-4.67%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】💎割安（7.0/7）— PER—倍・PEG—・52週32.9% ／ 💰単元2.9万円
  > 【戦略】当日終値286円の指値で反転を取りにいく。SL275円（直近5日安値）
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算)｜🟢値頃｜FAIL_UWAHIGE｜1030｜💰10.3万｜—｜
- 8551 北日本銀行｜granville_rebound｜取得不可｜⚪妥当｜FAIL_INSEN｜1890｜💰19.4万｜—｜
## 変化点銘柄
- 5803 Fujikura Ltd.｜changepoint🔔/changepoint｜🚀確変｜💎割安｜FAIL_UWAHIGE｜2386｜💰24.3万｜—｜
- 265A Hmcomm Inc.｜changepoint🔔🔔｜🚀確変｜🟢値頃｜FAIL_INSEN｜570｜💰5.9万｜—｜
- 4011 Headwaters Co.,Ltd｜changepoint🔔｜🚀確変｜🟢値頃｜FAIL_INSEN｜1478｜💰15.2万｜—｜
- 7695 Reform Technology, Inc.｜changepoint🔔｜🚀確変｜⚪妥当｜PASS｜858｜💰8.6万｜終値指値858 SL826｜⚠日程不明・📐進捗 上振れ 11.2%・ℹ相対強い RS20 6.1pt・📆FOMC明け・🔒実弾封印中(PL3紙ログ収集中)
  > 【業態】住宅設備機器と工事をセットでネット販売。見積もり、注文をネットで低価格化。
  > 【いま】終値858円・直近5日+1.66%（材料未確認）
  > 【調子】🚀確変（11/13）
  > 【水準】⚪妥当（4.0/7）— PER19.41倍・PEG0.085・52週65.4% ／ 💰単元8.6万円
  > 【戦略】発火日終値858円の指値。追撃禁止・SL826円。🔒実弾封印中（PL3紙ログ収集中）
- 6866 Hioki E.E. Corporation｜changepoint/changepoint🔔/changepoint🔔🔔｜🔥絶好調｜💎割安｜FAIL_INSEN｜8660｜💰88.6万｜—｜
- 7318 Serendip Holdings Co.,Ltd.｜changepoint/changepoint🔔🔔｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜901｜💰8.9万｜—｜
- 4368 Fuso Chemical Co.,Ltd.｜changepoint🔔/changepoint｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜2802｜💰28.6万｜—｜
- 6136 OSG CORP｜changepoint🔔｜🔥絶好調｜🟢値頃｜PASS｜3262｜💰32.6万｜終値指値3262 SL3077｜📆FOMC明け・🔒実弾封印中(PL3紙ログ収集中)
  > 【業態】タップ・エンドミルなど高シェアの精密切削工具大手。製販一貫体制。海外に注力。
  > 【いま】終値3,262円・直近5日-1.09%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】🟢値頃（5.0/7）— PER11.16倍・PEG0.159・52週51.2% ／ 💰単元32.6万円
  > 【戦略】発火日終値3262円の指値。追撃禁止・SL3077円。🔒実弾封印中（PL3紙ログ収集中）
- 9218 メンタルヘルステクノロジーズ｜changepoint🔔｜⚡好調｜⚪妥当｜PASS｜763｜💰7.6万｜終値指値763 SL739｜⚠日程不明・📆FOMC明け・🔒実弾封印中(PL3紙ログ収集中)
  > 【業態】企業の産業医を支援「社員の健康管理サービス」クラウド提供。医師人材紹介も。
  > 【いま】終値763円・直近5日+3.81%（材料未確認）
  > 【調子】⚡好調（7/13） — ⚠下期依存
  > 【水準】⚪妥当（4.2/7）— PER28.05倍・PEG1.365・52週44.4% ／ 💰単元7.6万円
  > 【戦略】発火日終値763円の指値。追撃禁止・SL739円。🔒実弾封印中（PL3紙ログ収集中）
- 5590 NETSTARS Co.,Ltd.｜changepoint🔔｜⚡好調｜💎割安｜FAIL_INSEN｜628｜💰6.3万｜—｜
- 4488 AI inside Inc.｜changepoint🔔｜⚡好調｜🟢値頃｜PASS｜1704｜💰17.0万｜⛔提案なし(指名鮮度切れ 20営業日)｜⚠日程不明・📐進捗 上振れ 38.5%
  > 【業態】AI技術を用いた光学式文字読み取り装置(OCR)サービス提供。手書きに強み。
  > 【いま】終値1,704円・直近5日+3.59%・🔁自己株式取得自己株式立会外買付取引（ToSTNeT-3）による自己株式の取得結果及び取得終了に関するお知らせ
  > 【調子】⚡好調（6/13） — ⚠減速
  > 【水準】🟢値頃（5.0/7）— PER17.88倍・PEG0.738・52週7.6% ／ 💰単元17.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 593A Tier IV, Inc.｜changepoint🔔🔔/changepoint/changepoint🔔｜⚡好調｜⚪妥当｜FAIL_INSEN｜1695｜💰17.1万｜—｜
- 6597 HPC SYSTEMS Inc.｜changepoint/changepoint🔔｜⚡好調｜🟢値頃｜FAIL_INSEN｜2681｜💰27.3万｜—｜
- 4165 PLAID Inc.｜changepoint🔔🔔｜🔻悪化｜💎割安｜FAIL_UWAHIGE｜219｜💰2.2万｜—｜
- 6284 日精エー・エス・ビー機械｜changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜8530｜💰86.2万｜—｜
- 4071 Plus Alpha Consulting Co.,Ltd.｜changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜1899｜💰18.9万｜—｜
- 4493 Cyber Security Cloud, Inc.｜changepoint｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜2091｜💰20.9万｜—｜
- 3993 PKSHA Technology Inc.｜changepoint🔔/changepoint｜取得不可｜⚪妥当｜FAIL_INSEN｜2918｜💰29.5万｜—｜
## 🤖AI特需銘柄（スキャン由来 ai/sr/dm/an）
- ①-S3 ai_scan base_day 2026-12-09（当夜の ai 候補 0件・波の詳細は ai_scan_today.json）
- 4063 信越化学工業｜ai_momentum/ai_reversal/sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜5749｜💰57.8万｜—｜
- 6505 東洋電機製造｜ai_reversal/ai_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜3210｜💰32.1万｜—｜
- 6367 ダイキン工業｜ai_momentum/sr_universe/sr_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜23655｜💰238.3万｜—｜
- 6834 精工技研｜ai_reversal｜🚀確変｜💎割安｜PASS｜4275｜💰42.8万｜⛔提案なし(指名鮮度切れ 11営業日)｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・📐進捗 上振れ 24.0%
  > 【業態】光関連部品、金型技術に強み。携帯電話向けレンズ、自動車用センサーも展開。
  > 【いま】終値4,275円・直近5日-1.27%（材料未確認）
  > 【調子】🚀確変（13/13）
  > 【水準】💎割安（7.0/7）— PER19.11倍・PEG0.265・52週38.7% ／ 💰単元42.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 4062 イビデン｜ai_reversal/sr_reversal/an_reversal/sr_universe｜🚀確変｜🟢値頃｜PASS_DOJI｜5728｜💰57.3万｜逆指値5843(上限5901.4) SL5516・乖離2.0%・⏳確認足待ち｜⚠日程不明・📐進捗 遅れ -20.5%・⚠1単元でリスク枠超過（32700円）・⚠市場に劣後 RS20 -9.8pt・📆FOMC明け・🤖AI特需 ①AI・半導体ハード
  > 【業態】ICパッケージ、プリント配線板で首位級。スマホ用が拡大。自動車排ガス除去も大手。
  > 【いま】終値5,728円・直近5日-5.90%（材料未確認）
  > 【調子】🚀確変（12/13） — ⚠進捗遅れ
  > 【水準】🟢値頃（5.0/7）— PER36.39倍・PEG0.300・52週27.0% ／ 💰単元57.3万円
  > 【戦略】当日高値超えの逆指値5843円で順張り参戦を検討。上限5901.4円・SL5516円目安／⚠1単元リスク32700円（枠超過）
- 6857 アドバンテスト｜ai_reversal/sr_universe/sr_reversal/an_reversal｜🚀確変｜⚪妥当｜FAIL_INSEN｜26760｜💰280.4万｜—｜
- 8035 東京エレクトロン｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜8078｜💰87.8万｜—｜
- 6918 アバールデータ｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜2931｜💰29.3万｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明・📐進捗 遅れ -17.0%
  > 【業態】半導体製造装置の制御組込を受託。自社製品も。画像・計測・通信が主力。
  > 【いま】終値2,931円・直近5日+2.23%（材料未確認）
  > 【調子】🔥絶好調（10/13） — ⚠進捗遅れ・⚠下期依存
  > 【水準】💎割安（6.0/7）— PER9.00倍・PEG0.068・52週19.9% ／ 💰単元29.3万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 7433 伯東｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1543｜💰15.5万｜—｜
- 6613 QDレーザ｜ai_reversal｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜1525｜💰15.8万｜—｜
- 4182 三菱ガス化学｜ai_reversal｜🔥絶好調｜💎割安｜PASS_DOJI｜3074｜💰30.7万｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明
  > 【業態】海外でメタノールを合弁生産。世界トップ級。基礎化学品、ファインケミカル、機能材料。
  > 【いま】終値3,074円・直近5日-5.01%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER9.22倍・PEG0.109・52週11.8% ／ 💰単元30.7万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 6779 日本電波工業｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1824｜💰18.6万｜—｜
- 2760 東京エレクトロンデバイス｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜4135｜💰41.9万｜—｜
- 6762 TDK｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2464｜💰24.7万｜—｜
- 6981 村田製作所｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜5392｜💰54.9万｜—｜
- 7735 SCREENホールディングス｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜7533｜💰79.4万｜—｜
- 1961 三機工業｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜2551｜💰25.5万｜⛔提案なし(指名鮮度切れ 21営業日)｜⚠日程不明・📐進捗 上振れ 39.8%
  > 【業態】三井系。設備工事大手。プラントなど総合エンジニアリング。搬送、環境関連に強み。
  > 【いま】終値2,551円・直近5日-3.81%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】💎割安（6.0/7）— PER12.00倍・PEG0.456・52週51.7% ／ 💰単元25.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 21営業日)）
- 6227 AIメカテック｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜4025｜💰41.0万｜—｜
- 6752 パナソニックHD｜ai_reversal/an_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜2975.5｜💰30.5万｜—｜
- 8159 Tachibana Eletech Co., Ltd.｜granville_oshime/ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜4550｜💰46.6万｜—｜
- 6758 ソニーグループ｜ai_reversal｜⚡好調｜⚪妥当｜PASS｜4200｜💰42.0万｜終値指値4200 SL4120｜⚠日程不明・📆FOMC明け・🤖AI特需
  > 【業態】AV機器世界大手。映画、ゲーム、音楽を展開。画像センサー等デバイス事業拡大。
  > 【いま】終値4,200円・直近5日-2.53%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（3.0/7）— PER18.40倍・PEG0.598・52週76.1% ／ 💰単元42.0万円
  > 【戦略】当日終値4200円の指値で反転を取りにいく。SL4120円（直近5日安値）
- 6971 京セラ｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜2873｜💰28.8万｜—｜
- 5208 有沢製作所｜ai_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜2194｜💰22.2万｜—｜
- 6643 戸上電機製作所｜ai_reversal｜✅順調｜⚪妥当｜PASS｜4860｜💰48.6万｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明・📐進捗 上振れ 23.6%
  > 【業態】高圧電力配電制御システム。電力向け依存度大。中国生産拡大。
  > 【いま】終値4,860円・直近5日+1.78%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（4.0/7）— PER7.91倍・PEG26.275・52週29.7% ／ 💰単元48.6万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 6501 日立製作所｜ai_reversal/sr_universe｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜5562｜💰55.6万｜—｜
- 2802 味の素｜ai_reversal/sr_reversal/dm_reversal/sr_universe｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜4336｜💰43.4万｜—｜
- 9503 関西電力｜ai_reversal/dm_reversal｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜2664.5｜💰26.8万｜—｜
- 1982 日比谷総合設備｜ai_reversal/granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_INSEN｜3235｜💰32.5万｜—｜
- 9432 NTT｜ai_reversal/sr_universe｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜175.7｜💰1.7万｜—｜
- 6146 ディスコ｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜44910｜💰476.6万｜—｜
- 6723 ルネサスエレクトロニクス｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜2691.5｜💰27.9万｜—｜
- 9984 ソフトバンクグループ｜ai_reversal/sr_universe｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜3300｜💰33.6万｜—｜
- 3407 旭化成｜sr_universe/sr_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜1608｜💰16.2万｜—｜
- 4307 野村総合研究所｜sr_universe/an_momentum/sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜7484｜💰73.3万｜—｜
- 4502 武田薬品工業｜sr_universe/sr_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜7224｜💰72.5万｜—｜
- 7832 バンダイナムコホールディングス｜sr_momentum/sr_universe｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜7196｜💰70.3万｜—｜
- 4452 花王｜sr_universe/dm_momentum/sr_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜4216｜💰41.9万｜—｜
- 4684 オービック｜sr_universe/sr_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜6855｜💰67.5万｜—｜
- 4568 第一三共｜granville_tenkan/sr_universe/sr_momentum｜✅順調｜🟡やや割高｜FAIL_INSEN｜3030｜💰30.2万｜—｜
- 9983 ファーストリテイリング｜sr_universe/dm_momentum/sr_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜78810｜💰783.0万｜—｜
- 9201 日本航空｜sr_universe/sr_momentum｜🔻悪化｜⚪妥当｜FAIL_INSEN｜3473｜💰35.2万｜—｜
- 9843 ニトリホールディングス｜sr_momentum/dm_momentum/sr_universe/dm_reversal/sr_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜3491｜💰34.5万｜—｜
- 8766 東京海上ホールディングス｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⚪妥当｜FAIL_INSEN｜589.3｜💰5.9万｜—｜
- 8309 三井住友トラストグループ｜sr_universe/sr_momentum｜取得不可｜🔴過熱｜FAIL_INSEN｜1654.5｜💰16.8万｜—｜
- 4716 日本オラクル｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜10560｜💰105.0万｜—｜
- 5401 日本製鉄｜sr_universe/granville_tenkan/sr_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜688.2｜💰7.0万｜—｜
- 6963 ローム｜sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2993.5｜💰30.3万｜—｜
- 7267 本田技研工業｜sr_universe/sr_reversal｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1843｜💰18.5万｜—｜
- 4005 住友化学｜granville_tenkan/sr_reversal/sr_universe｜⚡好調｜🟢値頃｜PASS｜474.3｜💰4.7万｜終値指値474.3 SL461.8｜⚠日程不明・📆FOMC明け・🧭SR ⑦素材・エネルギー
  > 【業態】総合化学大手。医農薬、電子材料にも。石化はシンガポール、サウジへも展開。
  > 【いま】終値474円・直近5日-1.96%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.2/7）— PER8.77倍・PEG—・52週19.9% ／ 💰単元4.7万円
  > 【戦略】当日終値474.3円の指値で反転を取りにいく。SL461.8円（直近5日安値）
- 5367 Nikkato Corporation｜granville_rebound/sr_reversal/sr_universe｜⚡好調｜🟢値頃｜FAIL_INSEN｜977｜💰10.0万｜—｜
- 4661 オリエンタルランド｜sr_universe/dm_reversal/sr_reversal｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜3632｜💰35.6万｜—｜
- 7203 トヨタ自動車｜sr_universe/sr_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜3368｜💰34.2万｜—｜
- 9020 東日本旅客鉄道｜sr_universe/dm_reversal/sr_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3926｜💰38.9万｜—｜
- 1605 INPEX｜sr_reversal/sr_universe｜⚠減速｜🟢値頃｜PASS｜3407｜💰34.1万｜終値指値3407 SL3356｜⚠日程不明・⚠業績基調が下向き（⚠減速）・⚠バリュートラップ疑い・📆FOMC明け・🧭SR ⑦素材・エネルギー
  > 【業態】資源開発最大手。原油・ガス開発生産。政府が黄金株保有。豪でLNG。
  > 【いま】終値3,407円・直近5日-2.38%（材料未確認）
  > 【調子】⚠減速（3/13） — 減収
  > 【水準】🟢値頃（5.6/7）— PER6.97倍・PEG0.979・52週20.0% ／ 💰単元34.1万円
  > 【戦略】当日終値3407円の指値で反転を取りにいく。SL3356円（直近5日安値）
- 9202 ANAホールディングス｜sr_universe/sr_reversal｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜3223｜💰32.4万｜—｜
- 8795 T&Dホールディングス｜sr_universe/granville_tenkan/sr_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜4787｜💰48.6万｜—｜
- 2914 日本たばこ産業｜sr_reversal/dm_reversal/sr_universe｜取得不可｜🟢値頃｜PASS｜6127｜💰61.3万｜終値指値6127 SL5985｜⚠日程不明・ℹ相対強い RS20 12.4pt・📆FOMC明け・🧭SR ④内需ディフェンシブ
  > 【業態】たばこ製造を独占。M&Aで海外たばこ。加熱式も注力。医薬・食品なども。
  > 【いま】終値6,127円・直近5日+2.20%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】🟢値頃（5.6/7）— PER—倍・PEG—・52週36.1% ／ 💰単元61.3万円
  > 【戦略】当日終値6127円の指値で反転を取りにいく。SL5985円（直近5日安値）
- 4478 freee K.K.｜changepoint/changepoint🔔/changepoint🔔🔔/sr_reversal/sr_universe/granville_rebound｜取得不可｜⚪妥当｜FAIL_INSEN｜2879｜💰28.4万｜—｜
- 4689 LINEヤフー｜sr_universe/sr_reversal｜取得不可｜⚪妥当｜PASS｜516.4｜💰5.2万｜終値指値516.4 SL505.2｜⚠日程不明・📆FOMC明け・🧭SR ②ソフト・情報通信
  > 【業態】ソフトバンク系ネットサービス。EC、広告が主体。傘下にヤフー、LINE、PayPay、ZOZOなど。
  > 【いま】終値516円・直近5日-2.14%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⚪妥当（4.0/7）— PER—倍・PEG—・52週73.5% ／ 💰単元5.2万円
  > 【戦略】当日終値516.4円の指値で反転を取りにいく。SL505.2円（直近5日安値）
- 4911 資生堂｜dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜4402｜💰42.9万｜—｜
- 4680 ラウンドワン｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_UWAHIGE｜1521｜💰15.1万｜—｜
- 7550 ゼンショーホールディングス｜dm_momentum｜🔥絶好調｜🟡やや割高｜PASS｜12940｜💰129.4万｜逆指値13005(上限13135) SL12215.3・乖離0.5%・⏸位置不適(25MA下 -1.93%)｜⚠日程不明・⚠1単元でリスク枠超過（78970円）・📆FOMC明け・🏠内需
  > 【業態】未取得（次回以降に取得）
  > 【いま】終値12,940円・直近5日-4.04%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】🟡やや割高（2.0/7）— PER36.83倍・PEG1.460・52週82.7% ／ 💰単元129.4万円
  > 【戦略】当日高値超えの逆指値13005円で順張り参戦を検討。上限13135円・SL12215.3円目安／⚠1単元リスク78970円（枠超過）
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜3591｜💰35.9万｜—｜
- 9861 吉野家ホールディングス｜dm_momentum/granville_oshime｜⚡好調｜🔴過熱｜PASS｜5036｜💰50.4万｜逆指値5051(上限5101.5) SL4738.5・乖離0.3%｜⚠日程不明・⚠1単元でリスク枠超過（31250円）・📆FOMC明け・🏠内需
  > 【業態】牛丼屋老舗。収益柱「吉野家」と「はなまるうどん」を全国展開。ラーメン店も。
  > 【いま】終値5,036円・直近5日-1.95%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🔴過熱（0.0/7）— PER54.09倍・PEG2.982・52週91.4% ／ 💰単元50.4万円
  > 【戦略】当日高値超えの逆指値5051円で順張り参戦を検討。上限5101.5円・SL4738.5円目安／⚠1単元リスク31250円（枠超過）
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調｜🟢値頃｜PASS｜1791.5｜💰17.9万｜逆指値1797.5(上限1815.5) SL1688.7・乖離0.3%｜⚠日程不明・📐進捗 上振れ 60.4%・📆FOMC明け・🏠内需
  > 【業態】北関東地盤の家電量販大手。デンコードーなど買収で全国。現金値引きに特徴。
  > 【いま】終値1,792円・直近5日+0.25%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🟢値頃（5.0/7）— PER13.84倍・PEG1.449・52週36.4% ／ 💰単元17.9万円
  > 【戦略】当日高値超えの逆指値1797.5円で順張り参戦を検討。上限1815.5円・SL1688.7円目安
- 3028 アルペン｜dm_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜2643｜💰26.4万｜—｜
- 9143 SG Holdings Co., Ltd.｜granville_tenkan/dm_momentum｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1676.5｜💰16.8万｜—｜
- 2809 キユーピー｜dm_momentum/dm_reversal｜⚡好調｜🔴過熱｜PASS｜4917｜💰49.2万｜逆指値4930(上限4979.3) SL4629.5・乖離0.3%｜⚠1単元でリスク枠超過（30050円）・📆FOMC明け・🏠内需
  > 【業態】マヨネーズ・ドレッシング最大手。サラダ・惣菜も。医・介護食やファインケミカルにも展開。
  > 【いま】終値4,917円・直近5日+0.49%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🔴過熱（0.0/7）— PER26.03倍・PEG3.727・52週92.5% ／ 💰単元49.2万円
  > 【戦略】当日高値超えの逆指値4930円で順張り参戦を検討。上限4979.3円・SL4629.5円目安／⚠1単元リスク30050円（枠超過）
- 1878 Daito Trust Construction Co., Ltd.｜granville_tenkan/dm_momentum｜✅順調｜⚪妥当｜PASS｜3339｜💰33.4万｜逆指値3344(上限3377.4) SL3138.7・乖離0.1%｜⚠日程不明・📆FOMC明け・🏠内需
  > 【業態】地主に建物賃貸事業を提案。建設・賃貸仲介・管理・家賃保証など一貫。
  > 【いま】終値3,339円・直近5日-0.33%（材料未確認）
  > 【調子】✅順調（4/13） — ⚠減速
  > 【水準】⚪妥当（3.0/7）— PER10.00倍・PEG1.576・52週47.2% ／ 💰単元33.4万円
  > 【戦略】当日高値超えの逆指値3344円で順張り参戦を検討。上限3377.4円・SL3138.7円目安
- 3087 ドトール・日レスホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜4275｜💰42.2万｜—｜
- 2801 キッコーマン｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜PASS｜1771.5｜💰17.7万｜逆指値1775(上限1792.8) SL1667.6・乖離0.2%・⏸位置不適(25MA下 -0.83%)｜⚠日程不明・📐進捗 上振れ 14.0%・📆FOMC明け・🏠内需
  > 【業態】醤油で首位。酒類や食品も展開。北米事業が収益。アジアでデルモンテ商標権。
  > 【いま】終値1,772円・直近5日-1.75%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🔴過熱（1.4/7）— PER26.36倍・PEG19.595・52週72.5% ／ 💰単元17.7万円
  > 【戦略】当日高値超えの逆指値1775円で順張り参戦を検討。上限1792.8円・SL1667.6円目安
- 2229 カルビー｜dm_momentum｜✅順調｜🔴過熱｜PASS｜3425｜💰34.2万｜逆指値3436(上限3470.4) SL3225.1・乖離0.3%｜⚠日程不明・📆FOMC明け・🏠内需
  > 【業態】スナック菓子首位。ポテトチップス主力、えびせん、シリアル製品も。海外でEコマース拡大。
  > 【いま】終値3,425円・直近5日+0.68%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🔴過熱（0.0/7）— PER23.82倍・PEG—・52週93.0% ／ 💰単元34.2万円
  > 【戦略】当日高値超えの逆指値3436円で順張り参戦を検討。上限3470.4円・SL3225.1円目安
- 2269 明治ホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜4837｜💰47.5万｜—｜
- 2587 サントリー食品インターナショナル｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜5324｜💰53.0万｜—｜
- 2670 エービーシー・マート｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜3287｜💰32.7万｜—｜
- 2702 日本マクドナルドホールディングス｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜10050｜💰100.2万｜—｜
- 9616 共立メンテナンス｜dm_momentum｜✅順調｜🔴過熱｜PASS｜4198｜💰42.0万｜逆指値4208(上限4250.1) SL3950.8・乖離0.2%｜⚠日程不明・📆FOMC明け・🏠内需 🎢レジャー・サービス
  > 【業態】サービス業
  > 【いま】終値4,198円・直近5日+2.52%（材料未確認）
  > 【調子】✅順調（3/13） — ⚠減速
  > 【水準】🔴過熱（0.0/7）— PER21.21倍・PEG—・52週99.7% ／ 💰単元42.0万円
  > 【戦略】当日高値超えの逆指値4208円で順張り参戦を検討。上限4250.1円・SL3950.8円目安
- 9531 東京ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜7095｜💰71.4万｜—｜
- 9532 大阪ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜6149｜💰61.4万｜—｜
- 2810 ハウス食品グループ本社｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4904｜💰48.9万｜—｜
- 2875 東洋水産｜dm_momentum｜➖横ばい｜🔴過熱｜PASS｜12120｜💰121.2万｜逆指値12130(上限12251.3) SL11392.8・乖離0.1%｜⚠日程不明・📐進捗 上振れ 15.8%・⚠1単元でリスク枠超過（73720円）・📆FOMC明け・🏠内需 🥫食品・日用品
  > 【業態】即席麺国内大手。マルちゃんブランドの即席麺・水産・低温食品を展開。
  > 【いま】終値12,120円・直近5日+6.08%（材料未確認）
  > 【調子】➖横ばい（2/13）
  > 【水準】🔴過熱（0.0/7）— PER17.50倍・PEG—・52週90.5% ／ 💰単元121.2万円
  > 【戦略】当日高値超えの逆指値12130円で順張り参戦を検討。上限12251.3円・SL11392.8円目安／⚠1単元リスク73720円（枠超過）
- 7630 壱番屋｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜1239｜💰12.4万｜—｜
- 8276 平和堂｜dm_momentum｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜2592｜💰25.8万｜—｜
- 9948 アークス｜dm_momentum｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜3635｜💰36.2万｜—｜
- 9042 Hankyu Hanshin Holdings, Inc.｜granville_tenkan/dm_momentum｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜4982｜💰49.0万｜—｜
- 4912 ライオン｜dm_momentum｜⚠減速｜🔴過熱｜PASS｜2436.5｜💰24.4万｜逆指値2437.5(上限2461.9) SL2290.3・乖離0.0%｜⚠日程不明・⚠業績基調が下向き（⚠減速）・📆FOMC明け・🏠内需 🥫食品・日用品
  > 【業態】家庭用品大手。歯磨きで国内首位級。薬品「バファリン」に強み。機能性食品も。
  > 【いま】終値2,436円・直近5日+3.59%（材料未確認）
  > 【調子】⚠減速（1/13）
  > 【水準】🔴過熱（0.0/7）— PER26.43倍・PEG—・52週100.0% ／ 💰単元24.4万円
  > 【戦略】当日高値超えの逆指値2437.5円で順張り参戦を検討。上限2461.9円・SL2290.3円目安
- 9602 東宝｜dm_momentum｜⚠減速｜🔴過熱｜PASS｜1867｜💰18.7万｜⛔提案なし(材料後出し)｜📐進捗 遅れ -18.8%・⚠業績基調が下向き（⚠減速）・⚡材料後出し
  > 【業態】阪急系の邦画配給最大手。テレビ放送・動画配信に強み。不動産賃貸高収益。
  > 【いま】終値1,867円・直近5日-0.08%・📌その他重要開示THE MOVIE THEATER BUSINESS DIVISION PRELIMINARY BOX OFFICE REPORT: NOVEMBER 2026
  > 【調子】⚠減速（0/13） — 減収・⚠減速・⚠進捗遅れ
  > 【水準】🔴過熱（0.0/7）— PER32.36倍・PEG—・52週89.7% ／ 💰単元18.7万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 3391 Tsuruha Holdings Inc.｜granville_tenkan/dm_reversal｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2417.5｜💰23.9万｜—｜
- 7419 Nojima Co.,Ltd.｜granville_tenkan/dm_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1304｜💰13.2万｜—｜
- 2730 Edion Corporation｜granville_tenkan/granville_oshime/dm_reversal｜⚡好調｜⚪妥当｜PASS｜2558｜💰25.6万｜⛔型不一致(既に支持帯以下)｜⚠日程不明・📐進捗 上振れ 15.4%
  > 【業態】西日本地盤の家電量販大手。リフォーム事業にも注力。ニトリHDと資本業務提携。
  > 【いま】終値2,558円・直近5日+0.16%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（4.0/7）— PER11.80倍・PEG0.314・52週79.1% ／ 💰単元25.6万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜2328｜💰23.1万｜—｜
- 3397 トリドールホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜PASS｜5272｜💰52.7万｜⛔型不一致(既に支持帯以下)｜⚠日程不明・📐進捗 遅れ -38.3%
  > 【業態】低価格うどん店「丸亀製麺」全国展開。海外は多業態でグローバルに出店拡大。
  > 【いま】終値5,272円・直近5日-0.28%（材料未確認）
  > 【調子】⚡好調（7/13） — ⚠進捗遅れ
  > 【水準】🟡やや割高（2.0/7）— PER66.23倍・PEG0.906・52週79.6% ／ 💰単元52.7万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 7581 サイゼリヤ｜dm_reversal｜⚡好調｜🟡やや割高｜PASS｜8430｜💰84.3万｜終値指値8430 SL8270｜📆FOMC明け・🏠内需
  > 【業態】イタリアンレストラン「サイゼリヤ」を直営展開。低価格メニューに特色。中国展開に注力。
  > 【いま】終値8,430円・直近5日-5.28%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟡やや割高（2.0/7）— PER30.98倍・PEG1.313・52週83.2% ／ 💰単元84.3万円
  > 【戦略】当日終値8430円の指値で反転を取りにいく。SL8270円（直近5日安値）
- 3003 ヒューリック｜dm_reversal｜⚡好調｜⚪妥当｜PASS｜1929.5｜💰19.3万｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】不動産投資会社。都区内に好物件所有、物件多角化へ。私募ファンドも運用。
  > 【いま】終値1,930円・直近5日-1.61%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（4.0/7）— PER11.63倍・PEG1.178・52週65.2% ／ 💰単元19.3万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4927 ポーラ・オルビスホールディングス｜dm_reversal/granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜1469｜💰14.6万｜—｜
- 417A ブルーゾーンホールディングス｜granville_tenkan/dm_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜1984｜💰19.7万｜—｜
- 3092 ZOZO｜dm_reversal｜✅順調｜🔴過熱｜PASS｜1173｜💰11.7万｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】LINEヤフー傘下。衣料品通販サイト「ZOZOTOWN」を運営。ブランド品を受託販売。
  > 【いま】終値1,173円・直近5日-0.55%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（1.0/7）— PER20.47倍・PEG2.759・52週50.7% ／ 💰単元11.7万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8113 ユニ・チャーム｜dm_reversal｜✅順調｜🔴過熱｜PASS｜1086｜💰10.9万｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】衛生用品大手。生理用品、紙おむつで首位。ペットケア用品も。アジアに強み。
  > 【いま】終値1,086円・直近5日-0.78%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（1.0/7）— PER26.68倍・PEG3.466・52週71.3% ／ 💰単元10.9万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 9887 松屋フーズホールディングス｜dm_reversal｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜5340｜💰53.0万｜—｜
- 3050 DCMホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜1652｜💰16.3万｜—｜
- 3099 三越伊勢丹ホールディングス｜dm_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜1807｜💰18.1万｜—｜
- 9021 西日本旅客鉄道｜dm_reversal｜➖横ばい｜🟡やや割高｜PASS｜3205｜💰32.0万｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】北陸、近畿、中国に鉄道を展開。関西圏、山陽新幹線と北陸新幹線が主力。
  > 【いま】終値3,205円・直近5日-0.03%（材料未確認）
  > 【調子】➖横ばい（2/13） — ⚠減速
  > 【水準】🟡やや割高（2.0/7）— PER12.26倍・PEG—・52週70.0% ／ 💰単元32.0万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 9022 東海旅客鉄道｜dm_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜4294｜💰42.7万｜—｜
- 7516 コーナン商事｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜4965｜💰49.0万｜—｜
- 2002 日清製粉グループ本社｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜2436.5｜💰24.0万｜—｜
- 8218 コメリ｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜4025｜💰39.6万｜—｜
- 3048 Bic Camera Inc.｜granville_oshime/dm_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜1722｜💰17.7万｜—｜
- 2267 Yakult Honsha Co., Ltd.｜granville_tenkan/dm_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜2832.5｜💰27.9万｜—｜
- 3086 J.フロント リテイリング｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜3057｜💰30.4万｜—｜
- 2695 くら寿司｜dm_reversal｜⚠減速｜🔴過熱｜PASS｜1681｜💰16.8万｜⛔提案なし(指名鮮度切れ 12営業日)｜🚨決算直前 12/10(残1営業日)・📐進捗 遅れ -32.6%・⚠業績基調が下向き（⚠減速）
  > 【業態】関西地盤の回転ずしチェーン「くら寿司」を直営で全国展開。店舗運営をIT化。
  > 【いま】終値1,681円・直近5日-0.83%（材料未確認）
  > 【調子】⚠減速（0/13） — ⚠減速・⚠進捗遅れ
  > 【水準】🔴過熱（1.0/7）— PER44.59倍・PEG—・52週44.7% ／ 💰単元16.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 8194 ライフコーポレーション｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜2727｜💰27.2万｜—｜
- 4704 トレンドマイクロ｜an_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜8456｜💰85.3万｜—｜
- 408A iシェアーズ AI グローバル・イノベーション アクティブ ETF（ベストAI）｜an_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜227.4｜💰0.2万｜—｜
## 📡常駐観測（SR ユニバース）
- 5020 ENEOSホールディングス｜sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜1214.5｜💰12.4万｜—｜
- 5802 住友電気工業｜sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜1459.5｜💰14.9万｜—｜
- 6594 ニデック｜sr_universe｜⚡好調｜🟢値頃｜PASS｜1714｜💰17.1万｜📡常駐観測（提案なし）｜⚠日程不明
  > 【業態】精密小型モーター大手。HDD用で世界首位。車載用など中大型に積極。
  > 【いま】終値1,714円・直近5日+4.13%・📌その他重要開示当社子会社の人事異動のお知らせ
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.0/7）— PER19.66倍・PEG0.144・52週13.3% ／ 💰単元17.1万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 7013 IHI｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2606｜💰26.1万｜—｜
- 7011 三菱重工業｜sr_universe｜⚡好調｜⚪妥当｜PASS｜3031｜💰30.3万｜📡常駐観測（提案なし）｜⚠日程不明・📐進捗 上振れ 11.2%
  > 【業態】総合重機最大手。エナジー、プラント、ドライブシステム、航空・宇宙・造船・防衛産業。
  > 【いま】終値3,031円・直近5日+0.90%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（4.0/7）— PER23.16倍・PEG0.877・52週16.4% ／ 💰単元30.3万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 7201 日産自動車｜sr_universe｜⚡好調｜⚪妥当｜PASS｜237.9｜💰2.4万｜📡常駐観測（提案なし）｜⚠日程不明
  > 【業態】自動車大手。仏ルノー、三菱自と連合でグローバル展開。経営再建中。
  > 【いま】終値238円・直近5日-4.19%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（3.5/7）— PER41.74倍・PEG—・52週5.0% ／ 💰単元2.4万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8830 住友不動産｜sr_universe｜⚡好調｜⚪妥当｜PASS｜3510｜💰35.1万｜📡常駐観測（提案なし）｜⚠日程不明
  > 【業態】総合不動産大手。都心オフィスビル賃貸が主力。大規模再開発も。個人向け注力。
  > 【いま】終値3,510円・直近5日+1.27%（材料未確認）
  > 【調子】⚡好調（6/13） — ⚠減速
  > 【水準】⚪妥当（4.0/7）— PER14.10倍・PEG1.582・52週21.1% ／ 💰単元35.1万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 1801 大成建設｜sr_universe｜⚡好調｜🟢値頃｜FAIL_INSEN｜11280｜💰114.3万｜—｜
- 8267 イオン｜sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1122｜💰11.2万｜—｜
- 5713 住友金属鉱山｜sr_universe｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜6328｜💰64.6万｜—｜
- 6301 小松製作所｜sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜6049｜💰61.0万｜—｜
- 7012 川崎重工業｜sr_universe｜✅順調｜💎割安｜FAIL_UWAHIGE｜1800.5｜💰18.0万｜—｜
- 6920 レーザーテック｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜36670｜💰380.5万｜—｜
- 8802 三菱地所｜sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜3964｜💰39.8万｜—｜
- 3382 セブン&アイ・ホールディングス｜sr_universe｜⚠減速｜🔴過熱｜PASS｜2210｜💰22.1万｜📡常駐観測（提案なし）｜📋カルテ窓 01/07(残19営業日)・📐進捗 上振れ 21.4%・⚠業績基調が下向き（⚠減速）
  > 【業態】流通大手。日米セブンイレブンが中核。百貨店売却。スーパー、金融も連結外へ。
  > 【いま】終値2,210円・直近5日-0.41%（材料未確認）
  > 【調子】⚠減速（3/13） — 減収
  > 【水準】🔴過熱（1.0/7）— PER18.03倍・PEG5.404・52週65.8% ／ 💰単元22.1万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 3289 東急不動産ホールディングス｜sr_universe｜➖横ばい｜💎割安｜PASS｜1180.5｜💰11.8万｜📡常駐観測（提案なし）｜⚠日程不明・📐進捗 遅れ -14.4%
  > 【業態】総合不動産大手。首都圏で住宅事業。商業ビルが収益源。リゾート開発、再エネ等。
  > 【いま】終値1,180円・直近5日+0.55%（材料未確認）
  > 【調子】➖横ばい（2/13） — ⚠減速・⚠進捗遅れ・⚠下期依存
  > 【水準】💎割安（6.0/7）— PER8.43倍・PEG0.944・52週5.5% ／ 💰単元11.8万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 1812 鹿島建設｜sr_universe｜⚠減速｜🟡やや割高｜PASS｜4711｜💰47.1万｜📡常駐観測（提案なし）｜⚠日程不明・📐進捗 上振れ 25.0%・⚠業績基調が下向き（⚠減速）
  > 【業態】総合建設大手。超高層ビル・耐震・原発など技術に強み。内外で不動産開発。
  > 【いま】終値4,711円・直近5日-2.77%（材料未確認）
  > 【調子】⚠減速（2/13） — 減収・⚠減速
  > 【水準】🟡やや割高（2.8/7）— PER12.74倍・PEG—・52週8.9% ／ 💰単元47.1万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 9603 エイチ・アイ・エス｜sr_universe｜⚠減速｜💎割安｜PASS｜1008｜💰10.1万｜📡常駐観測（提案なし）｜⏰決算 12/11(残2営業日)・📐進捗 遅れ -22.2%・⚠業績基調が下向き（⚠減速）・⚠バリュートラップ疑い
  > 【業態】格安航空券最大手。海外・個人旅行に強み。事業を多角化。ハウステンボスは売却。
  > 【いま】終値1,008円・直近5日+1.41%・📌その他重要開示HIS年末年始 海外旅行予約動向
  > 【調子】⚠減速（1/13） — ⚠減速・⚠進捗遅れ
  > 【水準】💎割安（7.0/7）— PER—倍・PEG—・52週21.1% ／ 💰単元10.1万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8951 日本ビルファンド投資法人｜sr_universe｜⚠減速｜🟡やや割高｜PASS｜117900｜💰11.8万｜📡常駐観測（提案なし）｜⚠日程不明・⚠業績基調が下向き（⚠減速）
  > 【業態】三井不動産系の不動産投資法人。東京大崎などの大型オフィスビルへ投資。
  > 【いま】終値117,900円・直近5日+1.81%（材料未確認）
  > 【調子】⚠減速（1/13） — 減収
  > 【水準】🟡やや割高（2.8/7）— PER52.05倍・PEG—・52週12.9% ／ 💰単元11.8万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8952 ジャパンリアルエステイト投資法人｜sr_universe｜⚠減速｜🟡やや割高｜PASS｜104800｜💰10.5万｜📡常駐観測（提案なし）｜⚠日程不明・⚠業績基調が下向き（⚠減速）
  > 【業態】三菱地所系不動産投資法人。都心の大型オフィス中心に運用。
  > 【いま】終値104,800円・直近5日+0.29%（材料未確認）
  > 【調子】⚠減速（1/13） — 減収
  > 【水準】🟡やや割高（2.8/7）— PER41.62倍・PEG—・52週7.6% ／ 💰単元10.5万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8031 三井物産｜sr_universe｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜4649｜💰46.3万｜—｜
- 8316 三井住友フィナンシャルグループ｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜3041｜💰31.1万｜—｜
- 7182 ゆうちょ銀行｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜2941.5｜💰30.0万｜—｜
- 9433 KDDI｜sr_universe｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜2843.5｜💰28.2万｜—｜
- 8306 三菱UFJフィナンシャル・グループ｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜3167｜💰32.6万｜—｜
- 8411 みずほフィナンシャルグループ｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜7660｜💰79.5万｜—｜
- 8591 オリックス｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜5362｜💰54.6万｜—｜
- 4519 中外製薬｜sr_universe｜取得不可｜⚪妥当｜PASS｜7316｜💰73.2万｜📡常駐観測（提案なし）｜⚠日程不明
  > 【業態】医薬品大手。ロシュ傘下で、タミフルなど拡大。抗がん、関節リウマチ剤が主力。
  > 【いま】終値7,316円・直近5日+0.16%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⚪妥当（3.0/7）— PER—倍・PEG—・52週28.4% ／ 💰単元73.2万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 7741 HOYA｜sr_universe｜業績データ取得不可(経常益予想非開示)｜🟡やや割高｜FAIL_INSEN｜24795｜💰252.5万｜—｜
- 8058 三菱商事｜sr_universe｜業績データ取得不可(売上予想非開示)｜🔴過熱｜FAIL_INSEN｜5250｜💰52.9万｜—｜
- 8601 大和証券グループ本社｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜1694｜💰17.1万｜—｜
- 8604 野村ホールディングス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜1385.5｜💰14.1万｜—｜
- 9501 東京電力ホールディングス｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜416.7｜💰4.1万｜—｜
## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 9823 Mammy Mart Holdings Corporation｜FAIL_INSEN｜📌その他重要開示 マミーマート小平小川店での「国連難民支援キャンペーン」実施のご報告
- 146A Columbia Works Inc.｜FAIL_UWAHIGE｜📌その他重要開示 「LUMIEC TAKADANOBABA」竣工に関するお知らせ
- 6862 Minato Holdings Inc.｜FAIL_UWAHIGE｜📌その他重要開示 上智大学ゴルフ部とスポンサー契約を締結～スポンサー契約を通じて若いアスリートたちの成長を支援～
- 7678 ASAKUMA CO.,LTD.｜FAIL_INSEN｜📊決算発表 2027年１月期　第３四半期決算［日本基準］(非連結）
- 8601 大和証券グループ本社｜FAIL_INSEN｜📌その他重要開示 三菱ＵＦＪフィナンシャル・グループの運用・管理による「ＭＵＦＧリアルティ・トークン東京ガーデンテラス紀尾井町」の公募および発行完了について
- 8616 Tokai Tokyo Financial Holdings, Inc.｜FAIL_INSEN｜📌その他重要開示 東海東京証券　「愛知県グリーンボンド」引受けのお知らせ
- 3097 The Monogatari Corporation｜FAIL_UWAHIGE｜📌その他重要開示 Notice Regarding Preliminary Monthly YoY Sales Results and Number of Restaurants for November 2026
- 3765 Gungho Online Entertainment, Inc.｜PASS｜📌その他重要開示 Simple Auto-Battle RPG for Smartphones 'Ragnarok: Adventures' Official Service Launches on December 9, 2026 (Wed)!
- 4704 トレンドマイクロ｜FAIL_INSEN｜🔁自己株式取得 自己株式の取得状況に関するお知らせ (会社法第459条第１項第1号の規定による定款の定めに基づく自己株式の取得)
- 6505 東洋電機製造｜FAIL_INSEN｜📌その他重要開示 [Delayed]Notice Concerning Absorption-type Merger (Simplified/Short-form Merger) of Wholly Owned Subsidiary
- 6594 ニデック｜PASS｜📌その他重要開示 当社子会社の人事異動のお知らせ
- 7157 Lifenet Insurance Company｜FAIL_INSEN｜📌その他重要開示 November 2026: MONTHLY DISCLOSURE
- 8766 東京海上ホールディングス｜FAIL_INSEN｜📌その他重要開示 Details of the Shareholder Benefits Program
- 9602 東宝｜PASS｜📌その他重要開示 THE MOVIE THEATER BUSINESS DIVISION PRELIMINARY BOX OFFICE REPORT: NOVEMBER 2026
## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&page=1〜24（12/08 19:55〜12/09 19:30 の掲載分・base_day 以前）・フォールバックなし・①-9へ引き渡し 1件（recalc_queue 新規）
- 📌 9823 マミーマート｜12-09 16:30｜マミーマート小平小川店での「国連難民支援キャンペーン」実施のご報告
- 📌 146A コロンビア｜12-09 16:00｜「LUMIEC TAKADANOBABA」竣工に関するお知らせ
- 📌 146A コロンビア｜12-09 10:30｜「LUMIEC KAMEIDO」竣工に関するお知らせ
- 📌 6862 ミナトＨＤ｜12-09 16:00｜上智大学ゴルフ部とスポンサー契約を締結～スポンサー契約を通じて若いアスリートたちの成長を支援～
- 📊 7678 あさくま｜12-09 16:00｜2027年１月期　第３四半期決算［日本基準］(非連結）
- 📌 8601 大和｜12-09 16:00｜三菱ＵＦＪフィナンシャル・グループの運用・管理による「ＭＵＦＧリアルティ・トークン東京ガーデンテラス紀尾井町」の公募および発行完了について
- 📌 8601 大和｜12-09 16:00｜東京ガーデンテラス紀尾井町を裏付け資産とした不動産セキュリティ・トークン及び不動産私募ファンドについて
- 📌 8601 大和｜12-09 15:30｜大和総研、「FITAアワード2026」特別賞（モダナイゼーション）を受賞
- 📌 8616 東海東京｜12-09 16:00｜東海東京証券　「愛知県グリーンボンド」引受けのお知らせ
- 📌 3097 物語コーポ｜12-09 15:30｜Notice Regarding Preliminary Monthly YoY Sales Results and Number of Restaurants for November 2026
- 📌 3097 物語コーポ｜12-09 15:30｜2027年６月期　11月度　月次売上高前期比（速報値）及び店舗数のお知らせ
- 📌 3765 ガンホー｜12-09 15:30｜Simple Auto-Battle RPG for Smartphones 'Ragnarok: Adventures' Official Service Launches on December 9, 2026 (Wed)!
- 📌 3765 ガンホー｜12-09 15:30｜スマートフォン向け かんたんオートバトルRPG『ラグナロク：アドベンチャーズ』 2026年12月9日(水)より正式サービス開始！
- 📌 4704 トレンド｜12-09 15:30｜Notice Concerning the Status of the Repurchase of Shares of our Common Stock (Under the provisions of the Articles of Incorporation pursuant to Articl
- 🔁 4704 トレンド｜12-09 15:30｜自己株式の取得状況に関するお知らせ (会社法第459条第１項第1号の規定による定款の定めに基づく自己株式の取得)
- 📌 6505 東洋電｜12-09 15:30｜[Delayed]Notice Concerning Absorption-type Merger (Simplified/Short-form Merger) of Wholly Owned Subsidiary
- 📌 6594 ニデック｜12-09 15:30｜当社子会社の人事異動のお知らせ
- 📌 7157 ライフネット｜12-09 15:30｜November 2026: MONTHLY DISCLOSURE
- 📌 7157 ライフネット｜12-09 15:30｜2026年11月の業績速報
- 📌 8766 東京海上｜12-09 15:30｜Details of the Shareholder Benefits Program
- 📌 8766 東京海上｜12-09 15:30｜株主優待制度の詳細に関するお知らせ
- 📌 9602 東宝｜12-09 15:30｜THE MOVIE THEATER BUSINESS DIVISION PRELIMINARY BOX OFFICE REPORT: NOVEMBER 2026
- 📌 9602 東宝｜12-09 15:30｜TOHO GROUP FILM DISTRIBUTION DIVISION PRELIMINARY BOX OFFICE REPORT: NOVEMBER 2026
- 📌 9602 東宝｜12-09 15:30｜2026年11月 映画興行部門 興行成績速報
- 📌 9602 東宝｜12-09 15:30｜2026年11月 東宝グループ映画配給部門 興行成績速報
- 📌 6167 冨士ダイス｜12-09 14:30｜2027年３月期第２四半期 決算説明会 ログミーFinance 書き起こし記事掲載のお知らせ
- 📌 6167 冨士ダイス｜12-09 14:30｜（訂正）「2027年3月期第2四半期決算 補足説明資料」の一部訂正について
- 📌 6167 冨士ダイス｜12-09 14:30｜(Correction) Partial Correction to the “Notice Concerning the Revision to the Full-Year Consolidated Financial Results Forecast”
- 📌 6167 冨士ダイス｜12-09 14:30｜（訂正）「2027年３月期第２四半期（中間期）連結業績予想と実績との差異及び通期連結業績予想の修正に関するお知らせ」の一部訂正について
- 📌 6238 フリュー｜12-09 13:00｜フリュー、Round One Entertainment Inc.と連携し、米国のラウンドワン5店舗で海外フォト機・シールプリント機のテストマーケティングを開始
- 📌 6238 フリュー｜12-09 11:00｜サンリオキャラクターズが『ギャルべび』に大変身！“ギャルかわ×ベビー”のフリューオリジナルアートがプライズになって登場
- 📌 4238 ミライアル｜12-09 12:00｜2027年１月期連結通期 配当予想に関するお知らせ
- 📌 4937 ワクー｜12-09 12:00｜大好評「メディカセル HAステムセラム」12月18日にQVC放送決定
- 📌 4434 サーバワクス｜12-09 11:30｜2027年２月期第３四半期 決算説明会オンライン開催のお知らせ
- 🔁 4488 ＡＩｉｎｓ｜12-09 11:30｜自己株式立会外買付取引（ToSTNeT-3）による自己株式の取得結果及び取得終了に関するお知らせ
- 📌 593A ティアフォー｜12-09 11:30｜鈴与株式会社および鈴与自動車運送株式会社との港湾・内陸拠点を結ぶ幹線輸送における取組開始に関するお知らせ
- 📌 9556 イントループ｜12-09 11:30｜伊藤忠テクノソリューションズとINTLOOP Strategyが 「フィジカルAI業務変革構想策定支援」を共同提供開始
- 📌 8031 三井物｜12-09 11:00｜Change of President and Chief Executive Officer
- 📌 8031 三井物｜12-09 11:00｜社長人事について
- 📌 9603 ＨＩＳ｜12-09 11:00｜HIS年末年始 海外旅行予約動向
- 📌 8151 東陽テク｜12-09 10:30｜東陽テクニカ、量子センシングの技術開発向けプラットフォーム「NV Core」の販売を開始
- 📌 3915 テラスカイ｜12-09 10:00｜TerraSky and Cuon Launch AI Agent for SFA, a Custom Enterprise AI Solution Delivering Next Best Actions for Sales
- 📌 3915 テラスカイ｜12-09 10:00｜営業の“次の一手”をAIが提案_自社専用AIソリューション「AI エージェント for SFA」を提供開始
- 📦 4071 ＰＡコンサル｜12-09 08:59｜プラスアルファ・コンサルティングの「タレントパレット」とNECの「GPRIME人事給与」の連携に向けて業務提携し、自治体の戦略的人材マネジメントを支援
- 📌 5411 ＪＦＥ｜12-09 00:30｜JFE GROUP REPORT 2025　- Integrated Report -
- 📌 5411 ＪＦＥ｜12-09 00:30｜JFE GROUP SUSTAINABILITY  REPORT 2026
- 📌 5411 ＪＦＥ｜12-09 00:30｜JFE GROUP REPORT 2026　- 統合報告書 -
- 📌 5411 ＪＦＥ｜12-09 00:30｜JFEグループ サステナビリティ報告書 2026
## 総当りゲート
### 5手法・スキャン
- PASS 67: 4249、6998、6570、7637、4434、3915、4058、5821、9560、3798、4743、9107、3186、4206、6432、1911、3291、3279、6080、5021、9301、9024、6277、9956、6804、3349、9065、5201、8966、9468、6460、7821、6379、4324、6141、9962、1980、6016、7366、6834、6918、1961、6758、6643、4005、1605、2914、4689、7550、9861、8282、2809、1878、2801、2229、9616、2875、4912、9602、2730、3397、7581、3003、3092、8113、9021、2695
- PASS_DOJI 3: 3994、4062、4182
- FAIL_UWAHIGE 107: 3374、6167、7480、6862、6264、421A、4286、5537、6418、147A、3675、6071、4771、4053、4258、146A、8151、6238、7685、3498、5741、6474、6952、6914、4061、4887、7004、1968、8919、2782、9621、9037、3769、8233、9627、4272、4975、3097、9336、6412、4095、9303、4776、4043、6463、2685、3038、9008、4967、9166、4755、3131、9308、2331、3091、3932、9434、7433、6779、2760、6762、6981、6227、6752、6971、5208、6501、2802、9503、9432、6723、9984、3407、7832、4452、9983、9843、6963、4661、9020、9202、4911、4680、3197、3087、2269、2587、2702、9531、9532、8276、9948、9042、3391、9064、4927、417A、9887、3050、3099、9022、7516、2002、8218、2267、3086、8194
- FAIL_INSEN 85: 5136、8704、135A、212A、4377、9556、6387、3556、558A、7678、9554、7409、4238、6943、1960、8336、8346、4188、7261、8386、8388、3964、8393、3116、7545、4633、4784、8923、1663、4768、1662、2726、8508、8399、7389、8343、7157、8359、8600、7173、319A、7184、8032、8616、8698、6969、3205、4180、6850、4503、7747、9048、4063、6505、6367、6857、8035、6613、7735、8159、1982、6146、4307、4502、4684、4568、9201、8766、8309、4716、5401、7267、5367、7203、8795、4478、3028、9143、2670、2810、7630、7419、3048、4704、408A
### グランビル
- PASS 44: 5411、9279、3252、4523、3402、4023、9006、9075、8803、3569、4091、8804、9513、2264、1925、9045、3231、9003、4204、8801、9404、9007、6072、2432、3401、3765、7846、4919、9470、436A、4686、4616、6317、7713、7609、5256、4431、9104、4040、6638、3371、4396、8070、4192
- PASS_DOJI 1: 3845
- FAIL_UWAHIGE 55: 8012、6482、141A、8697、1938、1941、2502、8934、5930、2206、9882、1820、5423、7239、7988、1928、7649、9025、9869、9605、1969、5101、4543、4994、9551、8173、4443、7537、7970、456A、3547、1762、2602、6947、2326、3479、4228、4373、3399、9889、9678、4343、6196、9824、2664、3696、8050、5033、3763、7826、6676、4849、3565、4240、3077
- FAIL_INSEN 50: 4587、6013、2429、4554、9823、5461、4540、4528、9936、2001、9401、7181、8425、4765、4888、9344、4611、3053、446A、3864、153A、8410、2384、4498、4475、7947、3661、6533、7504、5133、3697、4933、5027、7360、3753、3377、4937、428A、7083、3850、7213、4667、6904、4052、4025、5599、3909、4884、3858、8551
### 変化点
- PASS 4: 7695、6136、9218、4488
- FAIL_UWAHIGE 5: 5803、7318、4368、4165、4493
- FAIL_INSEN 9: 265A、4011、6866、5590、593A、6597、6284、4071、3993
### 常駐観測
- PASS 11: 6594、7011、7201、8830、3382、3289、1812、9603、8951、8952、4519
- FAIL_UWAHIGE 8: 7013、8267、5713、6301、7012、8802、9433、9501
- FAIL_INSEN 14: 5020、5802、1801、6920、8031、8316、7182、8306、8411、8591、7741、8058、8601、8604
- 除籍: 0件
## 機械詳細
- 検知内訳: 候補 87銘柄（新規 15）・プール 463（前夜 448）・評価 463・SKIP 0・除籍 0・未マージPR由来 0（直近24hのリモートブランチ 2本は main マージ済み／候補差分なし）
- log 追記 1件（2026-12-09）・gate_history: gate_history/2026-12-09.json 新規作成（verdicts 463／nominations 87）
- ヘッドライン: PASS 130件すべてに付与（抜粋なし）・群別 method40/scan30/granville45/changepoint4/universe11
- grades.json 1269銘柄/753KB・業種PER中央値 29業種
- method_score 保持 71件／null 392件
- kabutan 新規取得: 決算ページ 132件（発表日履歴・次回決算日）・トップページ 6/50件（打ち切り0）・profile_cache 本夜追加 5・業種埋め戻し 0（残り 1）・業態「未取得」で出た件数 2
- earnings_log 本夜追記 1／リターン補完 21／日足なし未補完 314・gyoseki history 退避 0（再計算なし）
- pool_bars.json 465銘柄/401KB（1306 を含む）
- 鮮度ゲート: 鮮度切れ除外 37件・nom_age分布 0-2:215/3-10:138/11+:110・last_seen欠損 0件
- 業種 付与済み 450／未付与 13
- トレンド文脈: ctx {'不一致': 109, 'レンジ': 228, '不一致（長期下向き）': 62, '合致': 63, '判定不能': 1}・PASS のうち合致 17件・形態付き 204件
- 3日ルール: 判定2銘柄・streak≥3 0・streak=2 1・判定不可0
- 業種別PER中央値: 算出 29業種・sec_per_med を写せた銘柄 436件
- 開示の分類別件数（プール照合）: 📌44・📊1・🔁2・📦1
- 熟成由来の候補 0件（watchlist triggered なし）
- 権利情報: rights_cache 総数 506・本夜 配当更新 1件／優待取得 0件（minkabu 優待ページが 403 のため取得不可）
- 次回決算日: 付与 281件（一覧 174／cache 107）・前年同期発表日 付与 816件・earnings_calendar.json 1272銘柄/199KB
- STEP 4.8 週末ブリーフ: スキップ（week_open=false）
- 提案の位置判定: ⏸位置不適 16件・⏸トラップ疑い 0・RS 劣後 9／相対強い 3
- スキャン由来: 収集 ai0/sr5/dm18/an0・常駐観測 82銘柄
- master.json の変更行数: +16268/-16545（W=2）
