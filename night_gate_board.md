# 夜間ゲート 2026-12-10
## サマリー
- 評価 447 / PASS 110（PASS_DOJI 6）/ 発注可能提案 71件 / 市場: 堅調
- 実行モード: 通常（2026-12-10 木 営業日・翌 2026-12-11 金 営業日）/ base_day 2026-12-10 / week_open false
- 📆 翌営業日 12/11: メジャーSQ（12月・第2金曜）（T+2 12/14: なし）
- 📑指数: 低減対象 提案11件／PASS16件／プール55件・新規採用 9件（index_flags 2026-10-07 公表分）・次の低減日 01/29 第2回/8（10営業日超先のため予告なし）
- 業績グレードはキャッシュ値（当夜の 📢📉📊 は recalc_queue で ①-9 へ引き渡し・本夜は再計算なし）。値頃感は PASS/PASS_DOJI を当日終値で再計算
## 検証結果
- V1: ✅ proposals 71＝results entry_price 71＝模擬行 71＝通知母数 71
- V2: ✅ PASS+DOJI 110＝提案 71＋除外 31＋常駐観測 8・order_status null 0件
- V3: ✅ code重複 0件
- V4: ✅ 既存 static 変更 0件（valuation_cache 不変）
- V5: ✅ 変更キー ['earnings_log', 'gyoseki_cache', 'night_gate', 'pipeline', 'profile_cache']・night_gate 内 ['log', 'pool', 'recalc_queue', 'results']・pipeline.runs ['night_gate']・profile_cache 既存書換 0・gyoseki_cache 変更 6件（next_earnings のみ）
- V6: ✅ 絵文字不整合 0件
- V7: ✅ 必須セクション存在・week_open=false
- V8: ✅ 模擬行 71行: ｜後ろ空・単元記載・カンマなし
- V9: ✅ gate_history/2026-12-10.json 新規作成・一致 True
- V10: ✅ base_day 4箇所 ['2026-12-10']
- V11: ✅ master.json +10476/-11011（W=2 往復一致・.new 経由で差し替え）・上限70,000行以内
- V12: ✅ (a)True (b)True (c)True
- V13: ✅ grades 1271銘柄（和集合 1271）/732KB・20キー True・nx一致 True・業種中央値再計算一致 True・gyf/trp型・pg/psr範囲 True
- V14: ✅ 出所不明 0・写し違い 0・保持 77件 {'kenmo_momentum': 17, 'stf_kakuhen': 4, 'granville_oshime': 7, 'choruko_reversal': 22, 'sr_reversal': 5, 'sr_momentum': 1, 'dm_momentum': 6, 'dm_reversal': 13, 'granville_tenkan': 2}／null 370件
- V15: ✅ PASS 110件中 110件付与・5キー True・4項目に未取得/取得不可 0件（業績キャッシュのグレード値そのものが「取得不可」の 5件はグレード欠損の表示であり組み立て不具合ではない）
- V16: ✅ 📊 当夜 4件（追記 4）・grade_before は再計算前（再計算なし）・history最大 3・earnings_log 518件
- V17: ✅ pool_bars 449銘柄・先読みゼロ True・保有2銘柄すべて収録 True・3日ルール判定 2/判定不可 0
- V18: ✅ 鮮度切れ 14件すべて nom_age>10・誤除外0・全件 nom_age 保持
- V19: ✅ verdicts 447＝評価 447・ctx {'不一致': 102, 'レンジ': 224, '不一致（長期下向き）': 56, '合致': 65}・nominations 86＝last_seen当夜 86（新規 5）・写し漏れなし True
- V20: ✅ 1274銘柄・nx非null 279・hist有 1211・pxd 828・205KB・(c)True (d)True (e)True
- V21: ✅ recent_pass 519銘柄・出所あり True・保有情報不使用（保有のみ銘柄の混入 0件）
- V22: ✅ PASS_DOJI 6件 規則どおり True（📡常駐観測・鮮度切れ・材料後出しが先に決まった行は対象外）・⏸位置不適の条件成立/✅誤通過0 True・トラップ True・RS20 付与 447/447・RSタグ整合 True
## 保有アラート
- 保有2銘柄・アラート7件（詳細は通知）
## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 519・日程不明（❓）454・🚨8／📉1／⏰8／📋21（保有情報は使っていない）
- 🚨決算直前 12/11(残1営業日) 446A Northsand, Inc.｜最後の提案 12/10（oshime 2596.4・⏳待機: 到達まで乖離-18.0%）｜当夜 PASS
- 🚨決算直前 12/11(残1営業日) 9556 INTLOOP, Inc.｜最後の提案 12/10（momentum 1779・⏸位置不適(52週 12.8%)）｜当夜 PASS
- 🚨決算直前 12/10(残0営業日) 1928 積水ハウス｜最後の提案 12/04（momentum 3389・⏸位置不適(25MA下 -3.52%／52週 30.0%)）｜当夜 FAIL_INSEN
- 🚨決算直前 12/10(残0営業日) 2695 くら寿司｜最後の提案 12/04（reversal 1697・✅即時可）｜当夜 PASS
- 🚨決算直前 12/10(残0営業日) 9627 Ain Holdings Inc.｜最後の提案 12/04（reversal 5190・✅即時可）｜当夜 PASS
- 🚨決算直前 12/11(残1営業日) 456A Human Made Inc.｜最後の提案 12/02（oshime 1969・✅即時可）｜当夜 PASS
- 🚨決算直前 12/10(残0営業日) 3491 ＧＡ　ｔｅｃｈｎｏｌｏｇｉｅｓ（ＧＡテクノ）｜最後の提案 11/27（momentum 1471・⏸位置不適(52週 27.4%)）｜当夜 評価外
- 🚨決算直前 12/11(残1営業日) 6336 石井表記｜最後の提案 11/17（reversal 1164・✅即時可）｜当夜 評価外
- 📉決算反応日 12/10 7678 ASAKUMA CO.,LTD.｜最後の提案 12/01（momentum 4360・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/14(残2営業日) 3038 Kobe Bussan Co., Ltd.｜最後の提案 12/10（reversal 2799・✅即時可）｜当夜 PASS
- ⏰決算 12/15(残3営業日) 4431 Smaregi, Inc.｜最後の提案 12/09（reversal 3165・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/15(残3営業日) 9279 GIFT HOLDINGS INC.｜最後の提案 12/09（momentum 2430・⏸位置不適(25MA下 -3.53%)）｜当夜 PASS
- ⏰決算 12/15(残3営業日) 212A FIT EASY Inc.｜最後の提案 12/08（momentum 2868・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/15(残3営業日) 5136 tripla Co.,Ltd.｜最後の提案 12/08（momentum 2702・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/14(残2営業日) 9166 GENDA Inc.｜最後の提案 12/08（reversal 589・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/15(残3営業日) 3565 Ascentech KK｜最後の提案 11/24（reversal 425・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/16(残4営業日) 8975 Ichigo Office REIT Investment Corporation｜最後の提案 11/16（reversal 88800・✅即時可）｜当夜 評価外
- 📋カルテ窓 12/25(残11営業日) 3086 J.フロント リテイリング｜最後の提案 12/10（reversal 3178・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/05(残16営業日) 3186 Nextage Co., Ltd.｜最後の提案 12/10（reversal 2453・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/07(残18営業日) 428A Cypress Holdings Co., Ltd.｜最後の提案 12/10（reversal 1419・✅即時可）｜当夜 PASS
- 📋カルテ窓 12/25(残11営業日) 7545 Nishimatsuya Chain Co., Ltd.｜最後の提案 12/10（reversal 1774・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/12(残20営業日) 8194 ライフコーポレーション｜最後の提案 12/10（reversal 2750・✅即時可）｜当夜 PASS
- 📋カルテ窓 12/25(残11営業日) 8233 Takashimaya Company, Limited｜最後の提案 12/10（reversal 2114・✅即時可）｜当夜 PASS
- 📋カルテ窓 12/24(残10営業日) 8276 平和堂｜最後の提案 12/10（momentum 2633・⏸位置不適(25MA下 -1.34%／52週 29.2%)）｜当夜 PASS
- 📋カルテ窓 01/12(残20営業日) 3349 COSMOS Pharmaceutical Corporation｜最後の提案 12/09（reversal 5727・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/12(残20営業日) 7713 Sigma Koki Co., Ltd.｜最後の提案 12/09（reversal 2762・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/25(残11営業日) 6264 Marumae Co., Ltd.｜最後の提案 12/08（momentum 1463・⏸位置不適(52週 23.5%)）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/06(残17営業日) 2670 エービーシー・マート｜最後の提案 12/07（momentum 3274・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 12/28(残12営業日) 2685 AND ST HD Co.Ltd.｜最後の提案 12/07（momentum 2918・⏳確認足待ち）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/12(残20営業日) 2726 PAL GROUP Holdings Co., Ltd.｜最後の提案 12/07（reversal 1414・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/25(残11営業日) 7630 壱番屋｜最後の提案 12/07（momentum 1242・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/08(残19営業日) 3391 Tsuruha Holdings Inc.｜最後の提案 12/04（momentum 2515・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/12(残20営業日) 7516 コーナン商事｜最後の提案 12/04（reversal 4900・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/07(残18営業日) 7649 Sugi Holdings Co.,Ltd.｜最後の提案 12/04（momentum 1364・⏸位置不適(25MA下 -0.9%／52週 20.5%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/07(残18営業日) 9948 アークス｜最後の提案 12/04（momentum 3705・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/07(残18営業日) 8016 オンワード HD｜最後の提案 11/19（momentum 792・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/06(残17営業日) 3612 WORLD CO.,LTD.｜最後の提案 11/16（reversal 1522・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/12(残20営業日) 9842 アークランズ｜最後の提案 11/12（momentum 1918・✅即時可）｜当夜 評価外
## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-12-09 の提案 72件 → 約定 53・不約定 19・判定不能 0（判定日 12/10）
- 4249 momentum 注文2696 → 不約定（始値2754・高値2822・安値2721）
- 6998 momentum 注文2888 → 不約定（始値2919・高値2980・安値2850）
- 6570 momentum 注文3585 → 約定 3585・終値 3690（+2.93%）
- 4434 momentum 注文3115 → 約定 3115・終値 3080（-1.12%）
- 3915 momentum 注文2101 → 約定 2101・終値 2061（-1.90%）
- 4058 momentum 注文2060 → 不約定（始値2089・高値2100・安値2062）
- 5821 momentum 注文3560 → 約定 3570・終値 3540（-0.84%）
- 9560 momentum 注文977 → 約定 977・終値 972（-0.51%）
- 3798 momentum 注文527 → 約定 527・終値 518（-1.71%）
- 4743 momentum 注文1575 → 約定 1575・終値 1573（-0.13%）
- 3186 reversal 注文2399 → 不約定（始値2435・高値2457・安値2407）
- 1911 reversal 注文1097 → 約定 1097・終値 1097（+0.00%）
- 3291 reversal 注文1945 → 約定 1945・終値 1945.5（+0.03%）
- 3279 reversal 注文118900 → 約定 118800・終値 119200（+0.34%）
- 6080 reversal 注文4155 → 不約定（始値4165・高値4355・安値4165）
- 9024 reversal 注文3540 → 約定 3540・終値 3578（+1.07%）
- 9956 reversal 注文1525 → 約定 1525・終値 1525（+0.00%）
- 3349 reversal 注文5727 → 約定 5662・終値 5746（+1.48%）
- 9065 reversal 注文1640.5 → 不約定（始値1663・高値1664.5・安値1646）
- 8966 reversal 注文115400 → 約定 115400・終値 115800（+0.35%）
- 6460 reversal 注文3325 → 約定 3289・終値 3382（+2.83%）
- 7821 reversal 注文1912 → 不約定（始値1922・高値1988・安値1922）
- 4324 reversal 注文3652 → 約定 3626・終値 3639（+0.36%）
- 9962 momentum 注文3862 → 約定 3862・終値 3765（-2.51%）
- 3994 momentum 注文6273 → 不約定（始値6061・高値6260・安値6053）
- 1980 momentum 注文3515 → 約定 3530・終値 3600（+1.98%）
- 6016 momentum 注文10450 → 不約定（始値10760・高値10970・安値10340）
- 7366 momentum 注文1978 → 約定 1978・終値 1986（+0.40%）
- 4062 momentum 注文5843 → 不約定（始値6140・高値6251・安値5701）
- 6758 reversal 注文4200 → 約定 4113・終値 4118（+0.12%）
- 4005 reversal 注文474.3 → 約定 474.3・終値 476.7（+0.51%）
- 1605 reversal 注文3407 → 不約定（始値3460・高値3460・安値3413）
- 2914 reversal 注文6127 → 約定 6088・終値 6090（+0.03%）
- 4689 reversal 注文516.4 → 約定 516.4・終値 523.8（+1.43%）
- 7550 momentum 注文13005 → 約定 13005・終値 13020（+0.12%）
- 9861 momentum 注文5051 → 約定 5051・終値 5099（+0.95%）
- 8282 momentum 注文1797.5 → 約定 1797.5・終値 1790（-0.42%）
- 2809 momentum 注文4930 → 不約定（始値4855・高値4911・安値4828）
- 1878 momentum 注文3344 → 約定 3360・終値 3401（+1.22%）
- 2801 momentum 注文1775 → 約定 1775・終値 1776.5（+0.08%）
- 2229 momentum 注文3436 → 不約定（始値3394・高値3424・安値3360）
- 9616 momentum 注文4208 → 約定 4228・終値 4328（+2.37%）
- 2875 momentum 注文12130 → 約定 12130・終値 12085（-0.37%）
- 4912 momentum 注文2437.5 → 約定 2437.5・終値 2413.5（-0.98%）
- 7581 reversal 注文8430 → 約定 8400・終値 8540（+1.67%）
- 5411 momentum 注文1862.5 → 約定 1880・終値 1849.5（-1.62%）
- 9279 momentum 注文2430 → 約定 2430・終値 2459（+1.19%）
- 3252 momentum 注文2867 → 約定 2875・終値 2867（-0.28%）
- 4023 momentum 注文4280 → 約定 4280・終値 4280（+0.00%）
- 9006 momentum 注文1566.5 → 約定 1566.5・終値 1555.5（-0.70%）
- 8803 momentum 注文2351 → 約定 2360・終値 2362（+0.08%）
- 3569 momentum 注文3505 → 約定 3540・終値 3520（-0.56%）
- 4091 momentum 注文6374 → 不約定（始値6464・高値6478・安値6398）
- 8804 momentum 注文3370 → 約定 3385・終値 3393（+0.24%）
- 1925 momentum 注文2319 → 約定 2331・終値 2313（-0.77%）
- 3231 momentum 注文893 → 約定 893.1・終値 891（-0.24%）
- 9003 momentum 注文2557 → 約定 2560・終値 2572（+0.47%）
- 4204 momentum 注文2673.5 → 約定 2690・終値 2698（+0.30%）
- 8801 momentum 注文1533.5 → 約定 1545・終値 1545（+0.00%）
- 2432 momentum 注文2758 → 約定 2758・終値 2751.5（-0.24%）
- 3401 momentum 注文1773 → 約定 1781・終値 1762（-1.07%）
- 4919 oshime 注文3698.4 → 不約定（始値3700・高値3785・安値3700）
- 9470 oshime 注文1069.9 → 不約定（始値1097・高値1097・安値1087）
- 4616 reversal 注文996 → 不約定（始値1011・高値1020・安値1004）
- 7713 reversal 注文2762 → 約定 2762・終値 2805（+1.56%）
- 4431 reversal 注文3165 → 約定 3165・終値 3215（+1.58%）
- 8070 reversal 注文1175 → 約定 1171・終値 1246（+6.40%）
- 3845 momentum 注文294 → 不約定（始値285・高値293・安値275）
- 4192 reversal 注文286 → 約定 286・終値 284（-0.70%）
- 7695 changepoint 注文858 → 約定 858・終値 845（-1.52%）
- 6136 changepoint 注文3262 → 不約定（始値3327・高値3348・安値3268）
- 9218 changepoint 注文763 → 約定 761・終値 750（-1.45%）
## 模擬テンプレ
```
# base_day 2026-12-10 ／ 提案71件
# 使い方: 参戦する0〜3銘柄の行だけをコピーし、｜の後ろに参戦理由を書いてポジション株PJへ送る。
# 選ばなかった行は送らなくてよい（全行に理由を書く必要はない）。見送りは末尾の1行で足りる。
# 特定銘柄を理由つきで見送る場合のみ『模擬 見送り {code} ｜{理由}』を送る。
模擬 4249 kenmo_momentum 逆指値2823 SL2652.7 単元100 ｜
模擬 6570 kenmo_momentum 逆指値3730 SL3501.5 単元100 ｜
模擬 8704 kenmo_momentum 逆指値1203 SL1129.9 単元100 ｜
模擬 421A kenmo_momentum 逆指値3435 SL3224.2 単元100 ｜
模擬 135A kenmo_momentum 逆指値3255 SL3055 単元100 ｜
模擬 4286 kenmo_momentum 逆指値1871 SL1757.8 単元100 ｜
模擬 5537 kenmo_momentum 逆指値3165 SL2970.4 単元100 ｜
模擬 6418 kenmo_momentum 逆指値1615 SL1517.2 単元100 ｜
模擬 6071 kenmo_momentum 逆指値867 SL814 単元100 ｜
模擬 9556 kenmo_momentum 逆指値1779 SL1671.3 単元100 ｜
模擬 7685 choruko_reversal 指値2096 SL2034 単元100 ｜
模擬 3498 choruko_reversal 指値6200 SL5950 単元100 ｜
模擬 3186 choruko_reversal 指値2453 SL2285 単元100 ｜
模擬 7545 choruko_reversal 指値1774 SL1758 単元100 ｜
模擬 2782 choruko_reversal 指値3710 SL3535 単元100 ｜
模擬 4784 choruko_reversal 指値331 SL322 単元100 ｜
模擬 3769 choruko_reversal 指値7826 SL7635 単元100 ｜
模擬 8233 choruko_reversal 指値2114 SL2007.5 単元100 ｜
模擬 6080 choruko_reversal 指値4292 SL4270.6 単元100 ｜
模擬 9024 choruko_reversal 指値3578 SL3385 単元100 ｜
模擬 3038 choruko_reversal 指値2799 SL2688 単元100 ｜
模擬 6460 choruko_reversal 指値3382 SL3151 単元100 ｜
模擬 7821 choruko_reversal 指値1985 SL1820 単元100 ｜
模擬 8698 choruko_reversal 指値550 SL525 単元100 ｜
模擬 4180 stf_kakuhen 逆指値1353 SL1270.9 単元100 ｜
模擬 3994 stf_kakuhen 逆指値6270 SL5884.4 単元100 ｜
模擬 3091 stf_kakuhen 逆指値2976 SL2796.5 単元100 ｜
模擬 1980 stf_kakuhen 逆指値3630 SL3407.5 単元100 ｜
模擬 7747 stf_kakuhen 逆指値4215 SL3957.4 単元100 ｜
模擬 6367 ai_momentum 逆指値24025 SL22574.1 単元100 ｜
模擬 6501 ai_reversal 指値5593 SL5470 単元100 ｜
模擬 4307 sr_momentum 逆指値7520 SL7059.4 単元100 ｜
模擬 7832 sr_momentum 逆指値7321 SL6872.3 単元100 ｜
模擬 9201 sr_momentum 逆指値3568 SL3349.2 単元100 ｜
模擬 4661 sr_reversal 指値3746 SL3528 単元100 ｜
模擬 9202 sr_reversal 指値3340 SL3197 単元100 ｜
模擬 4680 dm_momentum 逆指値1596 SL1499.3 単元100 ｜
模擬 1878 dm_momentum 逆指値3410 SL3200.7 単元100 ｜
模擬 2801 dm_momentum 逆指値1784 SL1676 単元100 ｜
模擬 9532 dm_momentum 逆指値6174 SL5794.2 単元100 ｜
模擬 8276 dm_momentum 逆指値2633 SL2474.1 単元100 ｜
模擬 9042 dm_momentum 逆指値5068 SL4754.5 単元100 ｜
模擬 3099 dm_reversal 指値1861.5 SL1738.5 単元100 ｜
模擬 3048 dm_reversal 指値1738.5 SL1714 単元100 ｜
模擬 2267 dm_reversal 逆指値2859.5 SL2687 単元100 ｜
模擬 3086 dm_reversal 指値3178 SL2951 単元100 ｜
模擬 8194 dm_reversal 指値2750 SL2640 単元100 ｜
模擬 4587 granville_tenkan 逆指値870 SL816.9 単元100 ｜
模擬 8012 granville_tenkan 逆指値1250.5 SL1174.5 単元100 ｜
模擬 8697 granville_tenkan 逆指値2294.5 SL2155.9 単元100 ｜
模擬 2429 granville_tenkan 逆指値3030 SL2843.5 単元100 ｜
模擬 1820 granville_tenkan 逆指値5770 SL5414.4 単元100 ｜
模擬 9003 granville_tenkan 逆指値2576.5 SL2421 単元100 ｜
模擬 4204 granville_tenkan 逆指値2699 SL2536.1 単元100 ｜
模擬 7181 granville_tenkan 逆指値1822.5 SL1712.2 単元100 ｜
模擬 3053 granville_oshime 指値222.2 SL221.1 単元100 ｜
模擬 446A granville_oshime 指値2596.4 SL2583.5 単元100 ｜
模擬 4919 granville_oshime 指値3698.4 SL3661.4 単元100 ｜
模擬 8410 granville_oshime 指値350.1 SL348.4 単元100 ｜
模擬 3661 granville_oshime 指値929 SL924.4 単元100 ｜
模擬 4343 granville_oshime 指値3045.1 SL3030 単元100 ｜
模擬 6196 granville_oshime 指値1792.2 SL1783.3 単元100 ｜
模擬 3697 granville_oshime 指値1143 SL1137.3 単元100 ｜
模擬 8153 granville_oshime 指値4786.6 SL4762.8 単元100 ｜
模擬 3753 granville_rebound 逆指値227 SL206 単元100 ｜
模擬 428A granville_rebound 指値1419 SL1387 単元100 ｜
模擬 6904 granville_rebound 指値622 SL598 単元100 ｜
模擬 4849 granville_rebound 指値1638 SL1564 単元100 ｜
模擬 3845 granville_rebound 逆指値294 SL272 単元100 ｜
模擬 4240 granville_rebound 指値468 SL425 単元100 ｜
模擬 593A changepoint🔔🔔 指値1796 SL1640 単元100 🔒 ｜
模擬 見送り ｜
```
## PASS内訳
- PASS 110件 = 提案 71件（✅即時可54／⏳待機・確認足待ち4／⏸位置不適13／⏸トラップ疑い0） + 常駐観測（提案なし）8件 + 除外 31件（型不一致11（うち十字線2）/材料後出し6/鮮度切れ14/その他0）
- 除外 4441 Tobila Systems, Inc.: ⛔提案なし(材料後出し)
- 除外 9627 Ain Holdings Inc.: ⛔提案なし(材料後出し)
- 除外 6758 ソニーグループ: ⛔型不一致(十字線: トウバ)
- 除外 4684 オービック: ⛔提案なし(材料後出し)
- 除外 9983 ファーストリテイリング: ⛔型不一致(既に支持帯以下)
- 除外 9843 ニトリホールディングス: ⛔型不一致(既に支持帯以下)
- 除外 7581 サイゼリヤ: ⛔型不一致(既に支持帯以下)
- 除外 9021 西日本旅客鉄道: ⛔型不一致(既に支持帯以下)
- 除外 9022 東海旅客鉄道: ⛔型不一致(既に支持帯以下)
- 除外 2695 くら寿司: ⛔提案なし(材料後出し)
- 除外 9279 GIFT HOLDINGS INC.: ⛔型不一致(既に支持帯以下)
- 除外 6072 ERTH Group Co.,Ltd.: ⛔提案なし(材料後出し)
- 除外 456A Human Made Inc.: ⛔型不一致(既に支持帯以下)
- 除外 4933 I-ne CO., LTD.: ⛔型不一致(既に支持帯以下)
- 除外 7976 Mitsubishi Pencil Co., Ltd.: ⛔型不一致(既に支持帯以下)
- 除外 7360 ONDECK Co., Ltd.: ⛔型不一致(十字線: トウバ)
- 除外 5599 S&J Corporation: ⛔提案なし(材料後出し)
- 鮮度切れ: 1960(nom_age 20)、6952(nom_age 17)、4182(nom_age 14)、6643(nom_age 15)、3028(nom_age 11)、9551(nom_age 13)、4475(nom_age 14)、6533(nom_age 11)、7504(nom_age 14)、4686(nom_age 17)、8050(nom_age 14)、7213(nom_age 20)、8070(nom_age 11)、4071(nom_age 11)
- 常駐観測（提案なし）: 7201、1801、8267、3382、3289、9603、8952、4519
## 5手法銘柄
- 4249 MORIROKU COMPANY LTD.｜kenmo_momentum/granville_tenkan/granville_oshime｜🚀確変｜💎割安｜PASS｜2797｜💰28.0万｜逆指値2823(上限2851.2) SL2652.7・乖離0.9%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ
  > 【業態】化学製品、樹脂加工品の製造販売。ホンダ車の内・外装向け大。点滴バッグも。
  > 【いま】終値2,797円・直近5日+1.64%（材料未確認）
  > 【調子】🚀確変（13/13）
  > 【水準】💎割安（6.0/7） — PER7.17倍・PEG0.087・52週70.5% ／ 💰単元28.0万円
  > 【戦略】当日高値超えの逆指値2823円で順張り参戦を検討。上限2851.2円・SL2652.7円目安
- 3374 Naigai Tec Corporation｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜1843｜💰18.2万｜—｜
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜1173｜💰11.5万｜—｜
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜2912｜💰28.6万｜—｜
- 6570 Kyowa Corporation Co. Ltd.｜kenmo_momentum/granville_rebound｜🚀確変｜🟢値頃｜PASS｜3690｜💰36.9万｜逆指値3730(上限3767.3) SL3501.5・乖離1.1%｜⚠日程不明・📆SQ・📐進捗 上振れ 28.1%
  > 【業態】アミューズメント施設運営やゲーム機器の販売。業界、高シェア。長野から全国展開。
  > 【いま】終値3,690円・直近5日+22.19%（材料未確認）
  > 【調子】🚀確変（13/13）
  > 【水準】🟢値頃（5.0/7） — PER11.24倍・PEG0.125・52週67.1% ／ 💰単元36.9万円
  > 【戦略】当日高値超えの逆指値3730円で順張り参戦を検討。上限3767.3円・SL3501.5円目安
- 7480 Suzuden Corporation｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜3690｜💰36.5万｜—｜
- 5136 tripla Co.,Ltd.｜kenmo_momentum/changepoint🔔/granville_oshime/changepoint🔔🔔｜🚀確変｜⚪妥当｜FAIL_INSEN｜2611｜💰26.9万｜—｜
- 6862 Minato Holdings Inc.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜2958｜💰29.9万｜—｜
- 7637 Hakudo Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜3370｜💰33.8万｜—｜
- 4434 Serverworks Co., Ltd.｜kenmo_momentum/granville_oshime｜🚀確変｜⚪妥当｜FAIL_INSEN｜3080｜💰29.9万｜—｜
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜1424｜💰14.5万｜—｜
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調｜💎割安｜PASS｜1198｜💰12.0万｜逆指値1203(上限1215) SL1129.9・乖離0.4%・⏸位置不適(25MA下 -0.75%)｜⚠日程不明・📆SQ・📐進捗 上振れ 44.7%
  > 【業態】証券・商品（外国為替証拠金取引・金融向けシステム・コンサルティング関連）
  > 【いま】終値1,198円・直近5日-3.93%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】💎割安（6.0/7） — PER5.22倍・PEG0.113・52週52.9% ／ 💰単元12.0万円
  > 【戦略】当日高値超えの逆指値1203円で順張り参戦を検討。上限1215円・SL1129.9円目安
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜PASS｜3390｜💰33.9万｜逆指値3435(上限3469.3) SL3224.2・乖離1.3%｜⚠日程不明・📆SQ
  > 【業態】サービス業（人材紹介・転職支援・コンサルティング関連）
  > 【いま】終値3,390円・直近5日+3.67%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.6/7） — PER14.43倍・PEG0.198・52週57.6% ／ 💰単元33.9万円
  > 【戦略】当日高値超えの逆指値3435円で順張り参戦を検討。上限3469.3円・SL3224.2円目安
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜PASS｜3225｜💰32.2万｜逆指値3255(上限3287.6) SL3055・乖離0.9%・⏸位置不適(25MA下 -2.92%)｜📆SQ・⚠市場に劣後 RS20 -12.2pt
  > 【業態】製造業に特化した人工知能(AI)ソリューションの提供。検査システム。DX支援も。
  > 【いま】終値3,225円・直近5日-6.39%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.0/7） — PER34.02倍・PEG0.578・52週31.6% ／ 💰単元32.2万円
  > 【戦略】当日高値超えの逆指値3255円で順張り参戦を検討。上限3287.6円・SL3055円目安
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜2061｜💰20.4万｜—｜
- 212A FIT EASY Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2928｜💰28.6万｜—｜
- 4286 CL Holdings Inc.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜PASS｜1865｜💰18.6万｜逆指値1871(上限1889.7) SL1757.8・乖離0.3%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ
  > 【業態】販促グッズ企画など、マーケティング活動を支援。食品、飲料、流通向けが主体。
  > 【いま】終値1,865円・直近5日+7.43%（材料未確認）
  > 【調子】🔥絶好調（10/13） — 税引前代替
  > 【水準】⚪妥当（4.0/7） — PER13.36倍・PEG0.198・52週99.4% ／ 💰単元18.6万円
  > 【戦略】当日高値超えの逆指値1871円で順張り参戦を検討。上限1889.7円・SL1757.8円目安
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜PASS｜3120｜💰31.2万｜逆指値3165(上限3196.7) SL2970.4・乖離1.4%・⏸位置不適(25MA下 -3.71%)｜⚠日程不明・📆SQ・📐進捗 上振れ 85.9%
  > 【業態】流動性が低下している不動産の買取再販やコンサルティングなどを手掛ける。
  > 【いま】終値3,120円・直近5日-1.89%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】⚪妥当（4.0/7） — PER17.95倍・PEG0.408・52週70.9% ／ 💰単元31.2万円
  > 【戦略】当日高値超えの逆指値3165円で順張り参戦を検討。上限3196.7円・SL2970.4円目安
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜PASS｜1614｜💰16.1万｜逆指値1615(上限1631.2) SL1517.2・乖離0.1%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ・📐進捗 上振れ 37.3%
  > 【業態】貨幣処理、硬貨計数機大手。紙幣鑑別機は米国でトップ。カジノ向け強み。
  > 【いま】終値1,614円・直近5日+4.47%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】⚪妥当（4.0/7） — PER11.24倍・PEG0.269・52週100.0% ／ 💰単元16.1万円
  > 【戦略】当日高値超えの逆指値1615円で順張り参戦を検討。上限1631.2円・SL1517.2円目安
- 147A SORACOM,INC.｜kenmo_momentum｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜1064｜💰10.6万｜—｜
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜540｜💰5.4万｜—｜
- 6071 IBJ, Inc.｜kenmo_momentum/kenmo_newhigh/stf_kakuhen/granville_rebound｜🔥絶好調｜🟢値頃｜PASS｜865｜💰8.7万｜逆指値867(上限875.7) SL814・乖離0.2%・⏸位置不適(25MA下 -4.69%)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ・⚠市場に劣後 RS20 -11.6pt
  > 【業態】婚活サイト、各種婚活サービス展開。アプリ、パーティー等。結婚相談や新生活支援も。
  > 【いま】終値865円・直近5日+3.59%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】🟢値頃（5.0/7） — PER13.01倍・PEG0.429・52週49.4% ／ 💰単元8.7万円
  > 【戦略】当日高値超えの逆指値867円で順張り参戦を検討。上限875.7円・SL814円目安
- 4377 Ｇ－ワンキャリア｜kenmo_momentum/stf_kakuhen/granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2552｜💰25.6万｜—｜
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜PASS｜1778｜💰17.8万｜逆指値1779(上限1796.8) SL1671.3・乖離0.1%・⏸位置不適(52週 12.8%)｜🚨決算直前 12/11(残1営業日)・📆SQ
  > 【業態】フリーランスを活用したコンサルティング・サービス提供。プロジェクト・マネジメント人材派遣も。
  > 【いま】終値1,778円・直近5日-3.00%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】💎割安（7.0/7） — PER6.83倍・PEG0.039・52週12.8% ／ 💰単元17.8万円
  > 【戦略】当日高値超えの逆指値1779円で順張り参戦を検討。上限1796.8円・SL1671.3円目安
- 4771 F&M Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3105｜💰30.3万｜—｜
- 6387 SAMCO, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜6160｜💰64.7万｜—｜
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜592｜💰6.0万｜—｜
- 4258 AMIYA Corporation｜kenmo_momentum/granville_oshime/granville_rebound｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜7880｜💰78.5万｜—｜
- 146A Columbia Works Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜3120｜💰30.5万｜—｜
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜858｜💰8.5万｜—｜
- 4058 Toyokumo, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜2086｜💰21.5万｜—｜
- 5821 Hirakawa Hewtech Corp.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜3540｜💰35.5万｜—｜
- 558A SQUEEZE Inc.｜kenmo_momentum/kenmo_newhigh｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜6600｜💰65.6万｜—｜
- 7678 ASAKUMA CO.,LTD.｜kenmo_momentum/granville_oshime/kenmo_newhigh｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜4450｜💰43.5万｜—｜
- 9554 AViC Co. Ltd.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜1552｜💰16.0万｜—｜
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1130｜💰11.0万｜—｜
- 8151 TOYO Corporation｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1887｜💰18.7万｜—｜
- 9560 PROGRIT, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜972｜💰9.7万｜—｜
- 4441 Tobila Systems, Inc.｜kenmo_momentum｜⚡好調｜🔴過熱｜PASS｜1549｜💰15.5万｜⛔提案なし(材料後出し)｜🚨決算直前 12/10(残0営業日)・⚡材料後出し
  > 【業態】スマホや固定電話向けの迷惑情報フィルタリングサービス。IoTデバイスにプラットホーム提供。
  > 【いま】終値1,549円・直近5日+1.77%・📊決算発表2026年10月期　決算短信〔日本基準〕(非連結)
  > 【調子】⚡好調（5/13） — 質注意
  > 【水準】🔴過熱（0.0/7） — PER30.08倍・PEG—・52週78.3% ／ 💰単元15.5万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 3798 ULS Group Incorporated｜kenmo_momentum｜✅順調｜💎割安｜FAIL_INSEN｜518｜💰5.0万｜—｜
- 4743 ITFOR Inc.｜kenmo_momentum/changepoint🔔｜✅順調｜💎割安｜FAIL_UWAHIGE｜1573｜💰15.5万｜—｜
- 4238 Miraial Co., Ltd.｜kenmo_momentum｜－未評価｜－未評価｜FAIL_INSEN｜1843｜💰—｜—｜
- 6943 ＮＫＫスイッチズ｜kenmo_newhigh｜🚀確変｜🟢値頃｜FAIL_INSEN｜6690｜💰67.7万｜—｜
- 1960 サンテック｜kenmo_newhigh｜⚡好調｜⚪妥当｜PASS｜1809｜💰18.1万｜⛔提案なし(指名鮮度切れ 20営業日)｜⚠日程不明・📐進捗 上振れ 62.5%
  > 【業態】独立系の電気工事大手。電力・民間・公共に展開。海外工事でも実績。
  > 【いま】終値1,809円・直近5日-2.00%（材料未確認）
  > 【調子】⚡好調（6/13） — 質注意
  > 【水準】⚪妥当（4.0/7） — PER8.96倍・PEG0.663・52週89.0% ／ 💰単元18.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 6238 フリュー｜kenmo_newhigh/granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1705｜💰17.4万｜—｜
- 7685 BuySell Technologies Co., Ltd.｜choruko_reversal｜🚀確変｜💎割安｜PASS｜2096｜💰21.0万｜終値指値2096 SL2034｜⚠日程不明・📆SQ
  > 【業態】出張買取を中心に多様なリユース商材の買取や販売。高額品などシニア向け強み。
  > 【いま】終値2,096円・直近5日-4.42%（材料未確認）
  > 【調子】🚀確変（11/13）
  > 【水準】💎割安（7.0/7） — PER13.23倍・PEG0.167・52週3.0% ／ 💰単元21.0万円
  > 【戦略】当日終値2096円の指値で反転を取りにいく。SL2034円（直近5日安値）
- 8336 Musashino Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜2300｜💰23.4万｜—｜
- 9107 Kawasaki Kisen Kaisha, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3240｜💰32.1万｜—｜
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜6200｜💰62.0万｜終値指値6200 SL5950｜📆SQ
  > 【業態】不動産コンサル業。再生可能エネ発電施設、投資用不動産の開発、投資家に売却。
  > 【いま】終値6,200円・直近5日+0.81%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（7.0/7） — PER6.35倍・PEG0.163・52週22.4% ／ 💰単元62.0万円
  > 【戦略】当日終値6200円の指値で反転を取りにいく。SL5950円（直近5日安値）
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1646｜💰16.1万｜—｜
- 6474 Nachi-Fujikoshi Corp.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1001｜💰9.8万｜—｜
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜2453｜💰24.5万｜終値指値2453 SL2285｜📋カルテ窓 01/05(残16営業日)・📆SQ
  > 【業態】中古車販売大手。東海から全国展開。車種別専門店や輸入新車販売店も。
  > 【いま】終値2,453円・直近5日+3.90%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7） — PER11.25倍・PEG0.297・52週8.2% ／ 💰単元24.5万円
  > 【戦略】当日終値2453円の指値で反転を取りにいく。SL2285円（直近5日安値）
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜783｜💰8.0万｜—｜
- 4188 三菱ケミカルグループ｜choruko_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜1090.5｜💰11.1万｜—｜
- 6952 カシオ｜choruko_reversal｜🔥絶好調｜⚪妥当｜PASS｜2194.5｜💰21.9万｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明・📐進捗 上振れ 18.1%
  > 【業態】腕時計、電子辞書でシェア高い。業務用PDA、電子レジなど法人向け事業を強化。
  > 【いま】終値2,194.5円・直近5日-3.92%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】⚪妥当（4.0/7） — PER17.83倍・PEG0.331・52週73.6% ／ 💰単元21.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 6914 OPTEX GROUP Company Limited｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜2906｜💰29.5万｜—｜
- 7261 Mazda Motor Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1015.5｜💰10.4万｜—｜
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜2434｜💰24.6万｜—｜
- 4061 Denka Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜2943.5｜💰28.6万｜—｜
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜2088｜💰21.3万｜—｜
- 3116 Toyota Boshoku Corp.｜choruko_reversal/sr_universe｜⚡好調｜💎割安｜FAIL_UWAHIGE｜2063｜💰20.5万｜—｜
- 4887 SAWAI GROUP HOLDINGS Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜1497.5｜💰15.3万｜—｜
- 7004 Kanadevia Corporation｜choruko_reversal｜⚠減速｜💎割安｜FAIL_INSEN｜995｜💰9.9万｜—｜
- 7545 Nishimatsuya Chain Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜PASS｜1774｜💰17.7万｜終値指値1774 SL1758｜📋カルテ窓 12/25(残11営業日)・📆SQ・📐進捗 遅れ -10.2%
  > 【業態】ベビー・子供用品専門店を全国展開。低価格戦略、PB商品充実。EC拡大へ。
  > 【いま】終値1,774円・直近5日-1.44%（材料未確認）
  > 【調子】⚡好調（6/13） — ⚠進捗遅れ
  > 【水準】💎割安（7.0/7） — PER12.62倍・PEG0.548・52週3.1% ／ 💰単元17.7万円
  > 【戦略】当日終値1774円の指値で反転を取りにいく。SL1758円（直近5日安値）
- 1968 Taihei Dengyo Kaisha, Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2343｜💰23.1万｜—｜
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2887｜💰28.6万｜—｜
- 2782 Seria Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜PASS｜3710｜💰37.1万｜終値指値3710 SL3535｜📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・📆SQ・📐進捗 上振れ 20.0%
  > 【業態】100円ショップ大手。中部地方軸に全国展開。POS活用と商品開発に注力。
  > 【いま】終値3,710円・直近5日-8.73%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟢値頃（5.0/7） — PER15.10倍・PEG1.230・52週27.1% ／ 💰単元37.1万円
  > 【戦略】当日終値3710円の指値で反転を取りにいく。SL3535円（直近5日安値）
- 4633 Sakata Inx Corp.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2501｜💰25.1万｜—｜
- 9621 CTI Engineering Co., Ltd.｜choruko_reversal/granville_oshime/granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜3210｜💰31.4万｜—｜
- 9037 Hamakyorex Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜1645｜💰16.4万｜—｜
- 4784 GMO internet,Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜PASS｜331｜💰3.3万｜終値指値331 SL322｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ・📐進捗 上振れ 16.8%
  > 【業態】GMOグループ再編でネットインフラ事業が主力に。ネット広告代理やネットメディアも継続。
  > 【いま】終値331円・直近5日-8.06%（材料未確認）
  > 【調子】⚡好調（5/13） — ⚠減速
  > 【水準】⚪妥当（4.2/7） — PER17.06倍・PEG1.886・52週1.1% ／ 💰単元3.3万円
  > 【戦略】当日終値331円の指値で反転を取りにいく。SL322円（直近5日安値）
- 6432 Takeuchi Mfg.Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜7120｜💰70.4万｜—｜
- 1911 Sumitomo Forestry Co., Ltd.｜choruko_reversal/granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_INSEN｜1097｜💰10.9万｜—｜
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜PASS｜7826｜💰78.3万｜終値指値7826 SL7635｜⚠日程不明・📆SQ
  > 【業態】GMO系のカード決済代行会社。ECサイト向けに与信処理代行。送金サービスも。
  > 【いま】終値7,826円・直近5日-1.53%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（3.0/7） — PER22.18倍・PEG1.943・52週26.4% ／ 💰単元78.3万円
  > 【戦略】当日終値7826円の指値で反転を取りにいく。SL7635円（直近5日安値）
- 8233 Takashimaya Company, Limited｜choruko_reversal｜⚡好調｜🔴過熱｜PASS｜2114｜💰21.1万｜終値指値2114 SL2007.5｜📋カルテ窓 12/25(残11営業日)・📆SQ
  > 【業態】老舗百貨店で東京、大阪等全国展開。アジア・中国でも展開。SC開発に定評。
  > 【いま】終値2,114円・直近5日-1.42%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🔴過熱（1.0/7） — PER16.30倍・PEG2.970・52週49.8% ／ 💰単元21.1万円
  > 【戦略】当日終値2114円の指値で反転を取りにいく。SL2007.5円（直近5日安値）
- 3291 Iida Group Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜1945.5｜💰19.3万｜—｜
- 8923 Tosei Corporation｜choruko_reversal/granville_oshime｜✅順調｜🟢値頃｜FAIL_INSEN｜1738｜💰17.4万｜—｜
- 3279 Activia Properties, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜119200｜💰11.8万｜—｜
- 9627 Ain Holdings Inc.｜choruko_reversal｜✅順調｜⚪妥当｜PASS｜5300｜💰53.0万｜⛔提案なし(材料後出し)｜🚨決算直前 12/10(残0営業日)・📐進捗 遅れ -16.6%・⚡材料後出し
  > 【業態】調剤薬局首位。大型店を全国展開。女性向けドラッグストアも。雑貨フランフラン買収。
  > 【いま】終値5,300円・直近5日+3.52%・📊決算発表2027年４月期  第２四半期（中間期）決算短信〔日本基準〕（連結）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】⚪妥当（4.2/7） — PER12.43倍・PEG2.227・52週16.4% ／ 💰単元53.0万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 1663 K&O Energy Group, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1879｜💰18.9万｜—｜
- 4272 Nippon Kayaku Co., Ltd.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1868.5｜💰18.7万｜—｜
- 4975 JCU Corporation｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜5270｜💰53.1万｜—｜
- 5021 コスモＨＤ｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜3428｜💰34.3万｜—｜
- 6080 M&A Capital Partners Co. Ltd.｜choruko_reversal/granville_oshime/changepoint🔔｜✅順調｜⚪妥当｜PASS｜4335｜💰43.4万｜指値4292 SL4270.6・乖離-1.0%・⏸位置不適(25日線 下向き -0.18%)｜⚠日程不明・📆SQ・⚠市場に劣後 RS20 -5.8pt
  > 【業態】独立系の中小向けM&A仲介サービス会社。事業売却・買収、事業承継に強み。
  > 【いま】終値4,335円・直近5日+3.83%（材料未確認）
  > 【調子】✅順調（4/13） — 税引前代替
  > 【水準】⚪妥当（3.0/7） — PER16.04倍・PEG1.129・52週78.7% ／ 💰単元43.4万円
  > 【戦略】4292円までの押し目を指値で待つ。SL4270.6円（25日線基準）
- 3097 The Monogatari Corporation｜choruko_reversal/granville_oshime｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜5490｜💰54.7万｜—｜
- 9301 三菱倉｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜1304.5｜💰13.1万｜—｜
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3715｜💰36.5万｜—｜
- 9024 Seibu Holdings, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜PASS｜3578｜💰35.8万｜終値指値3578 SL3385｜⚠日程不明・📆SQ・📐進捗 上振れ 36.3%
  > 【業態】東京・埼玉地盤の鉄道とプリンスホテルが主軸。都内の大型開発で不動産活発。
  > 【いま】終値3,578円・直近5日+2.23%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】🔴過熱（1.4/7） — PER35.01倍・PEG7.362・52週43.3% ／ 💰単元35.8万円
  > 【戦略】当日終値3578円の指値で反転を取りにいく。SL3385円（直近5日安値）
- 6277 Hosokawa Micron Corporation｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜6090｜💰61.4万｜—｜
- 4768 OTSUKA CORPORATION｜choruko_reversal/granville_rebound｜✅順調｜🔴過熱｜FAIL_INSEN｜4226｜💰42.3万｜—｜
- 1662 Japan Petroleum Exploration Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜1543｜💰15.3万｜—｜
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1368｜💰13.8万｜—｜
- 6412 Heiwa Holdings Inc.｜choruko_reversal/granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜1970｜💰19.8万｜—｜
- 9956 Valor Holdings Co., Ltd.｜choruko_reversal/granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜1525｜💰15.1万｜—｜
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜5746｜💰56.6万｜—｜
- 9065 Sankyu Inc.｜choruko_reversal/granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜1649｜💰16.2万｜—｜
- 4095 Nihon Parkerizing Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜1716｜💰17.2万｜—｜
- 5201 AGC Inc.｜choruko_reversal｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜4946｜💰48.7万｜—｜
- 9303 Sumitomo Warehouse Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3835｜💰37.9万｜—｜
- 4776 Cybozu, Inc.｜choruko_reversal/granville_rebound｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜2623｜💰26.1万｜—｜
- 4043 Tokuyama Corporation｜choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_INSEN｜3699｜💰36.5万｜—｜
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜115800｜💰11.4万｜—｜
- 6463 TPR Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜1429｜💰13.9万｜—｜
- 9468 カドカワ｜choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜3738｜💰34.9万｜—｜
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜2904｜💰28.9万｜—｜
- 8508 J Trust Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜628｜💰6.3万｜—｜
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜PASS｜2799｜💰28.0万｜終値指値2799 SL2688｜⏰決算 12/14(残2営業日)・📆SQ・⚠業績基調が下向き（⚠減速）
  > 【業態】業務用食品スーパーFC展開。個人客も多数。レストラン、総菜店運営も。輸入品多。
  > 【いま】終値2,799円・直近5日+0.97%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🟡やや割高（2.0/7） — PER20.40倍・PEG—・52週19.2% ／ 💰単元28.0万円
  > 【戦略】当日終値2799円の指値で反転を取りにいく。SL2688円（直近5日安値）
- 6460 Sega Sammy Holdings Inc.｜choruko_reversal｜⚠減速｜🔴過熱｜PASS｜3382｜💰33.8万｜終値指値3382 SL3151｜⚠日程不明・📆SQ・📐進捗 上振れ 12.6%・⚠業績基調が下向き（⚠減速）
  > 【業態】セガとサミーが統合。ゲーム、アミューズメント機・運営。コンテンツ事業に強み。リゾート運営も。
  > 【いま】終値3,382円・直近5日+1.65%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🔴過熱（0.0/7） — PER21.12倍・PEG—・52週90.5% ／ 💰単元33.8万円
  > 【戦略】当日終値3382円の指値で反転を取りにいく。SL3151円（直近5日安値）
- 9008 Keio Corporation｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜732.7｜💰7.2万｜—｜
- 6379 レイズネク｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜1014｜💰10.0万｜—｜
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal/granville_rebound｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜6203｜💰62.0万｜—｜
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速｜🔴過熱｜PASS｜1985｜💰19.9万｜終値指値1985 SL1820｜⚠日程不明・📆SQ・📐進捗 遅れ -18.2%・⚠業績基調が下向き（⚠減速）
  > 【業態】土木・産業資材大手。地盤補強材主力。高性能樹脂シート、自動車ホイールなども。
  > 【いま】終値1,985円・直近5日+4.86%（材料未確認）
  > 【調子】⚠減速（0/13） — 質注意
  > 【水準】🔴過熱（1.4/7） — PER13.52倍・PEG217.904・52週41.8% ／ 💰単元19.9万円
  > 【戦略】当日終値1985円の指値で反転を取りにいく。SL1820円（直近5日安値）
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜2321｜💰23.8万｜—｜
- 9166 GENDA Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜580｜💰5.9万｜—｜
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜1416｜💰14.7万｜—｜
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜1230｜💰12.6万｜—｜
- 7157 Lifenet Insurance Company｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜1142｜💰11.6万｜—｜
- 4324 Dentsu Group Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜3639｜💰35.7万｜—｜
- 6141 DMG MORI CO., LTD.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜2616｜💰26.1万｜—｜
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜🟢値頃｜FAIL_INSEN｜2138.5｜💰21.7万｜—｜
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜867｜💰8.9万｜—｜
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜1254｜💰12.6万｜—｜
- 319A Next Generation Technology Group, Inc.｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_UWAHIGE｜17640｜💰175.0万｜—｜
- 8032 紙パル商｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜1142｜💰11.6万｜—｜
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜550.5｜💰5.3万｜—｜
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可｜⏸判定不能｜FAIL_INSEN｜697｜💰7.0万｜—｜
- 8698 Monex Group, Inc.｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜PASS｜550｜💰5.5万｜終値指値550 SL525｜⚠日程不明・📆SQ
  > 【業態】ネット証券。米など海外でも。国内証券はNTTドコモ傘下に。子会社にコインチェック。
  > 【いま】終値550円・直近5日-3.68%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13） — ⚠減速
  > 【水準】⏸判定不能 — PER—倍・PEG—・52週9.7% ／ 💰単元5.5万円
  > 【戦略】当日終値550円の指値で反転を取りにいく。SL525円（直近5日安値）
- 3131 Shinden Hightex Corp.｜stf_kakuhen/granville_rebound/ai_reversal/granville_oshime｜🚀確変｜💎割安｜FAIL_INSEN｜7160｜💰72.0万｜—｜
- 9308 乾汽船｜stf_kakuhen/granville_oshime/changepoint🔔/changepoint｜🚀確変｜🟢値頃｜FAIL_INSEN｜2171｜💰21.8万｜—｜
- 6969 松尾電機｜stf_kakuhen｜🔥絶好調｜💎割安｜FAIL_INSEN｜998｜💰10.2万｜—｜
- 3205 ダイドー｜stf_kakuhen｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜728｜💰7.3万｜—｜
- 4180 Appier Group, Inc.｜stf_kakuhen/granville_oshime｜🔥絶好調｜⚪妥当｜PASS｜1347｜💰13.5万｜逆指値1353(上限1366.5) SL1270.9・乖離0.4%・⏸位置不適(25MA下 -4.98%)｜⚠日程不明・📆SQ・⚠市場に劣後 RS20 -10.3pt
  > 【業態】企業の販促など経営課題の解決を支援するAI搭載のプラットフォームを提供。
  > 【いま】終値1,347円・直近5日-0.59%（材料未確認）
  > 【調子】🔥絶好調（10/13） — 税引前代替
  > 【水準】⚪妥当（4.0/7） — PER27.55倍・PEG0.289・52週66.1% ／ 💰単元13.5万円
  > 【戦略】当日高値超えの逆指値1353円で順張り参戦を検討。上限1366.5円・SL1270.9円目安
- 9962 ミスミグループ本社（ミスミＧ）｜stf_kakuhen/changepoint🔔🔔/granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3765｜💰37.6万｜—｜
- 3994 マネーフォワード｜stf_kakuhen/changepoint🔔🔔/changepoint🔔/changepoint｜🔥絶好調｜🟡やや割高｜PASS｜6223｜💰62.2万｜逆指値6270(上限6332.7) SL5884.4・乖離0.8%・⏸位置不適(25MA下 -9.64%)｜⚠1単元でリスク枠超過(38,560円)・📆SQ・⚠市場に劣後 RS20 -19.8pt
  > 【業態】クラウド会計中心の法人向けバックオフィスSaaS事業が柱。個人向け家計簿アプリも。
  > 【いま】終値6,223円・直近5日-5.50%（材料未確認）
  > 【調子】🔥絶好調（9/13） — 赤字企業(経常赤字)
  > 【水準】🟡やや割高（2.8/7） — PER—倍・PEG—・52週65.6% ／ 💰単元62.2万円
  > 【戦略】当日高値超えの逆指値6270円で順張り参戦を検討。上限6332.7円・SL5884.4円目安／⚠1単元リスク38,560円（枠超過）
- 2331 ＡＬＳＯＫ｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜1491.5｜💰14.7万｜—｜
- 3091 ブロンコビリー｜stf_kakuhen/dm_reversal/changepoint🔔/granville_oshime｜⚡好調｜⚪妥当｜PASS｜2975｜💰29.8万｜逆指値2976(上限3005.8) SL2796.5・乖離0.0%・⏸位置不適(25MA下 -0.96%)｜⚠日程不明・📆SQ
  > 【業態】名古屋地盤に高級ステーキ店チェーン展開。炭焼き等、高付加価値提供。関東進出。
  > 【いま】終値2,975円・直近5日+1.36%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（3.0/7） — PER34.08倍・PEG1.036・52週74.7% ／ 💰単元29.8万円
  > 【戦略】当日高値超えの逆指値2976円で順張り参戦を検討。上限3005.8円・SL2796.5円目安
- 6850 チノー｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜2003｜💰20.4万｜—｜
- 1980 ダイダン｜stf_kakuhen/ai_momentum｜⚡好調｜🟡やや割高｜PASS｜3600｜💰36.0万｜逆指値3630(上限3666.3) SL3407.5・乖離0.8%｜⚠日程不明・📆SQ・📐進捗 上振れ 52.8%
  > 【業態】総合設備老舗。空調・電気・水道衛生工事に強み。関西地盤から首都圏に。
  > 【いま】終値3,600円・直近5日-2.31%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟡やや割高（2.0/7） — PER15.54倍・PEG0.826・52週92.3% ／ 💰単元36.0万円
  > 【戦略】当日高値超えの逆指値3630円で順張り参戦を検討。上限3666.3円・SL3407.5円目安
- 6016 ジャパンエンジン｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜10640｜💰102.9万｜—｜
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜PASS｜4185｜💰41.9万｜逆指値4215(上限4257.1) SL3957.4・乖離0.7%｜⚠日程不明・📆SQ・📐進捗 遅れ -35.4%
  > 【業態】医療用器具を製造。カテーテル治療用ガイドワイヤなど。産業用ワイヤも。海外生産。
  > 【いま】終値4,185円・直近5日-3.88%（材料未確認）
  > 【調子】⚡好調（5/13） — ⚠進捗遅れ
  > 【水準】🔴過熱（1.0/7） — PER29.35倍・PEG1.788・52週82.3% ／ 💰単元41.9万円
  > 【戦略】当日高値超えの逆指値4215円で順張り参戦を検討。上限4257.1円・SL3957.4円目安
- 3932 アカツキ｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_INSEN｜1609｜💰15.2万｜—｜
- 7366 ＬＩＴＡＬＩＣＯ（りたりこ）｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_UWAHIGE｜1986｜💰19.5万｜—｜
- 9434 ソフトバンク｜stf_kakuhen/ai_reversal/sr_universe/granville_tenkan｜取得不可｜⚪妥当｜FAIL_INSEN｜241.7｜💰2.4万｜—｜
- 9048 名古屋鉄道｜value_gap｜⚡好調｜⚪妥当｜FAIL_INSEN｜1969｜💰19.8万｜—｜
## グランビル銘柄
- 4587 Peptidream Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜PASS｜860｜💰8.6万｜逆指値870(上限878.7) SL816.9・乖離1.2%・⏸位置不適(25MA下 -21.06%／52週 3.9%)｜⚠日程不明・📆SQ・⚠市場に劣後 RS20 -19.0pt・📐進捗 遅れ -40.6%
  > 【業態】創薬ベンチャー。ペプチドの医薬品を大手と共同開発。放射性医薬品事業買収。
  > 【いま】終値860円・直近5日-29.74%（材料未確認）
  > 【調子】🔥絶好調（9/13） — ⚠進捗遅れ
  > 【水準】💎割安（7.0/7） — PER36.91倍・PEG0.204・52週3.9% ／ 💰単元8.6万円
  > 【戦略】当日高値超えの逆指値870円で順張り参戦を検討。上限878.7円・SL816.9円目安
- 5411 JFEホールディングス｜granville_tenkan/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜1849.5｜💰18.5万｜—｜
- 6013 Takuma Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3280｜💰31.4万｜—｜
- 9279 GIFT HOLDINGS INC.｜granville_tenkan/granville_oshime｜🔥絶好調｜⚪妥当｜PASS｜2459｜💰24.6万｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8）・⏰決算 12/15(残3営業日)
  > 【業態】「横浜家系」などのラーメン店を運営。食材や開業のプロデュース事業に注力。
  > 【いま】終値2,459円・直近5日+1.07%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】⚪妥当（4.2/7） — PER32.66倍・PEG0.690・52週76.8% ／ 💰単元24.6万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3252 JINUSHI Co.,Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜2867｜💰28.7万｜—｜
- 6482 Yushin Company｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜713｜💰7.1万｜—｜
- 8012 Nagase & Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜PASS｜1246.5｜💰12.5万｜逆指値1250.5(上限1263) SL1174.5・乖離0.3%｜⚠日程不明・📆SQ・📐進捗 上振れ 26.1%
  > 【業態】染料、合成樹脂化学の専門商社最大手。医薬品原料に強み。海外を拡大。
  > 【いま】終値1,246.5円・直近5日-3.75%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】🟢値頃（5.0/7） — PER10.47倍・PEG0.332・52週83.8% ／ 💰単元12.5万円
  > 【戦略】当日高値超えの逆指値1250.5円で順張り参戦を検討。上限1263円・SL1174.5円目安
- 141A TRIAL Holdings.Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜4100｜💰40.8万｜—｜
- 3402 Toray Industries, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1452.5｜💰14.6万｜—｜
- 8697 Japan Exchange Group, Inc.｜granville_tenkan/changepoint🔔/changepoint｜🔥絶好調｜⚪妥当｜PASS｜2286.5｜💰22.9万｜逆指値2294.5(上限2317.4) SL2155.9・乖離0.3%｜⚠日程不明・📆SQ・📐進捗 上振れ 24.0%
  > 【業態】総合取引所。現物は東証、デリバティブは大証に集約。東京商品取引所統合。
  > 【いま】終値2,286.5円・直近5日-0.48%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】⚪妥当（3.0/7） — PER22.18倍・PEG0.655・52週90.0% ／ 💰単元22.9万円
  > 【戦略】当日高値超えの逆指値2294.5円で順張り参戦を検討。上限2317.4円・SL2155.9円目安
- 4023 Kureha Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜4280｜💰42.6万｜—｜
- 9006 Keikyu Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜1555.5｜💰15.4万｜—｜
- 8803 Heiwa Real Estate Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜2362｜💰23.2万｜—｜
- 1938 NIPPON RIETEC CO., LTD.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2853｜💰28.0万｜—｜
- 1941 CHUDENKO CORPORATION｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜5350｜💰52.6万｜—｜
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan｜⚡好調｜⚪妥当｜PASS｜3020｜💰30.2万｜逆指値3030(上限3060.3) SL2843.5・乖離0.3%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ
  > 【業態】九州地盤に製造派遣・請負。自動車向け主力。マンション開発販売、携帯ショップも。
  > 【いま】終値3,020円・直近5日-0.82%（材料未確認）
  > 【調子】⚡好調（6/13） — 質注意
  > 【水準】⚪妥当（4.2/7） — PER7.41倍・PEG0.730・52週83.9% ／ 💰単元30.2万円
  > 【戦略】当日高値超えの逆指値3030円で順張り参戦を検討。上限3060.3円・SL2843.5円目安
- 2502 Asahi Group Holdings, Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1825｜💰17.9万｜—｜
- 3569 Seiren Co.,Ltd.｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜3520｜💰34.9万｜—｜
- 4091 Nippon Sanso Holdings Corporation｜granville_tenkan｜⚡好調｜🔴過熱｜FAIL_INSEN｜6426｜💰63.7万｜—｜
- 8934 Sun Frontier Fudousan Co., Ltd.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜2344｜💰23.2万｜—｜
- 4554 Fuji Pharma Co., Ltd.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜1717｜💰17.2万｜—｜
- 5930 Bunka Shutter Co., Ltd.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜1858｜💰18.7万｜—｜
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1776｜💰17.5万｜—｜
- 9513 Electric Power Development Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜4036｜💰40.2万｜—｜
- 1820 Nishimatsu Construction Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜PASS｜5760｜💰57.6万｜逆指値5770(上限5827.7) SL5414.4・乖離0.2%｜⚠日程不明・⚠1単元でリスク枠超過(35,560円)・📆SQ・📐進捗 上振れ 66.1%
  > 【業態】総合建設会社。ダム・トンネルなど土木に強み。開発事業強化。伊藤忠の持分法。
  > 【いま】終値5,760円・直近5日+1.61%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】⚪妥当（3.0/7） — PER10.58倍・PEG4.703・52週38.4% ／ 💰単元57.6万円
  > 【戦略】当日高値超えの逆指値5770円で順張り参戦を検討。上限5827.7円・SL5414.4円目安／⚠1単元リスク35,560円（枠超過）
- 2264 Morinaga Milk Industry Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜1259.5｜💰12.5万｜—｜
- 5423 Tokyo Steel Manufacturing Co., Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_INSEN｜1686｜💰16.8万｜—｜
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜✅順調｜🟢値頃｜FAIL_INSEN｜2345｜💰23.4万｜—｜
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan/sr_universe｜🔻悪化｜⚪妥当｜FAIL_INSEN｜2313｜💰23.0万｜—｜
- 7988 Nifco Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜2557.5｜💰25.5万｜—｜
- 9045 Keihan Holdings Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜3197｜💰31.7万｜—｜
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜1020｜💰10.2万｜—｜
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜891｜💰8.8万｜—｜
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜2099｜💰21.5万｜—｜
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜PASS｜2572｜💰25.7万｜逆指値2576.5(上限2602.3) SL2421・乖離0.2%・⏸位置不適(25MA下 -1.1%／52週 29.5%)｜⚠日程不明・📆SQ・📐進捗 上振れ 18.6%
  > 【業態】神奈川、私鉄大手。横浜駅前を再開発。都心へ直通乗入で沿線価値が向上。
  > 【いま】終値2,572円・直近5日+1.72%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🟡やや割高（2.8/7） — PER11.54倍・PEG—・52週29.5% ／ 💰単元25.7万円
  > 【戦略】当日高値超えの逆指値2576.5円で順張り参戦を検討。上限2602.3円・SL2421円目安
- 4204 Sekisui Chemical Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜PASS｜2698｜💰27.0万｜逆指値2699(上限2726) SL2536.1・乖離0.0%｜⚠日程不明・📆SQ・📐進捗 上振れ 18.3%
  > 【業態】ユニット型住宅で先駆。高機能樹脂、環境・ライフラインが主軸。医療関連も注力。
  > 【いま】終値2,698円・直近5日-0.81%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🟡やや割高（2.0/7） — PER14.34倍・PEG3.512・52週55.1% ／ 💰単元27.0万円
  > 【戦略】当日高値超えの逆指値2699円で順張り参戦を検討。上限2726円・SL2536.1円目安
- 4540 Tsumura & Co.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜3950｜💰39.4万｜—｜
- 8801 三井不動産｜granville_tenkan/sr_universe｜➖横ばい｜⚪妥当｜FAIL_INSEN｜1545｜💰15.1万｜—｜
- 9404 Nippon Television Holdings, Inc.｜granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_INSEN｜2863.5｜💰28.3万｜—｜
- 9007 Odakyu Electric Railway Co., Ltd.｜granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_INSEN｜1772.5｜💰17.4万｜—｜
- 4528 ONO Pharmaceutical Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜2535.5｜💰25.4万｜—｜
- 1928 積水ハウス｜granville_tenkan/sr_universe｜⚠減速｜⚪妥当｜FAIL_INSEN｜3352｜💰33.4万｜—｜
- 7649 Sugi Holdings Co.,Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜1349.5｜💰13.2万｜—｜
- 9025 Konoike Transport Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜2818｜💰28.1万｜—｜
- 6072 ERTH Group Co.,Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜PASS｜980｜💰9.8万｜⛔提案なし(材料後出し)｜⚠日程不明・⚠業績基調が下向き（🔻悪化）・⚡材料後出し
  > 【業態】地盤解析や品質証明の請負。工事は担わない。FC展開。個人住宅に進出。
  > 【いま】終値980円・直近5日+30.84%・📌その他重要開示第２回無担保普通社債の発行、買取契約の締結、第８回新株予約権の資金使途変更及び株式会社Kaihouの行使意向に関するお知らせ
  > 【調子】🔻悪化（1/13） — 赤字・上限適用
  > 【水準】🟡やや割高（2.8/7） — PER—倍・PEG—・52週45.2% ／ 💰単元9.8万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 9869 Kato Sangyo Co., Ltd.｜granville_tenkan/granville_oshime｜⚠減速｜🟡やや割高｜FAIL_INSEN｜6590｜💰66.3万｜—｜
- 9605 Toei Company, Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜6240｜💰61.7万｜—｜
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜3030｜💰29.9万｜—｜
- 1969 Takasago Thermal Engineering Co., Ltd.｜granville_tenkan｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜4613｜💰44.0万｜—｜
- 7181 JAPAN POST INSURANCE Co., Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜PASS｜1818｜💰18.2万｜逆指値1822.5(上限1840.7) SL1712.2・乖離0.2%｜⚠日程不明・📆SQ・📐進捗 遅れ -29.9%・⚠業績基調が下向き（🔻悪化）
  > 【業態】日本最大の生命保険会社。小口、簡易保険に強み。第一生命と提携。
  > 【いま】終値1,818円・直近5日-5.02%（材料未確認）
  > 【調子】🔻悪化（0/13） — 質注意
  > 【水準】🔴過熱（2.0/7） — PER11.46倍・PEG—・52週81.0% ／ 💰単元18.2万円
  > 【戦略】当日高値超えの逆指値1822.5円で順張り参戦を検討。上限1840.7円・SL1712.2円目安
- 2432 DeNA Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜2751.5｜💰26.6万｜—｜
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜1399｜💰13.9万｜—｜
- 3401 Teijin Limited｜granville_tenkan/granville_oshime｜業績データ取得不可(経常益予想非開示)｜🟢値頃｜FAIL_INSEN｜1762｜💰17.8万｜—｜
- 5101 Yokohama Rubber Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜7517｜💰73.9万｜—｜
- 4543 Terumo Corporation｜granville_tenkan｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜2485.5｜💰25.0万｜—｜
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜2704｜💰26.0万｜—｜
- 4888 STELLA PHARMA CORPORATION｜granville_tenkan｜－未評価｜－未評価｜FAIL_UWAHIGE｜434｜💰—｜—｜
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3160｜💰31.6万｜—｜
- 9344 Axis Consulting Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1458｜💰14.7万｜—｜
- 4611 Dai Nippon Toryo Company, Limited｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1845｜💰19.3万｜—｜
- 3053 Pepper Food Service Co., Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜PASS｜226｜💰2.3万｜指値222.2 SL221.1・乖離-1.7%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ
  > 【業態】小売業（外食・レストラン・ステーキチェーン関連）
  > 【いま】終値226円・直近5日+0.00%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】⚪妥当（4.2/7） — PER86.92倍・PEG0.189・52週75.9% ／ 💰単元2.3万円
  > 【戦略】222.2円までの押し目を指値で待つ。SL221.1円（25日線基準）
- 446A Northsand, Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜PASS｜3165｜💰31.6万｜指値2596.4 SL2583.5・乖離-18.0%・⏳待機: 到達まで乖離-18.0%｜🚨決算直前 12/11(残1営業日)・📆SQ
  > 【業態】ITコンサルティング、ビジネスコンサルティングやNotionサービスの提供などを手掛ける。
  > 【いま】終値3,165円・直近5日+11.80%（材料未確認）
  > 【調子】🔥絶好調（9/13） — ⚠進捗遅れ
  > 【水準】⚪妥当（3.0/7） — PER32.00倍・PEG0.469・52週99.1% ／ 💰単元31.6万円
  > 【戦略】2596.4円までの押し目を指値で待つ。SL2583.5円（25日線基準）
- 9551 METAWATER Co.Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜PASS｜3870｜💰38.7万｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明・📐進捗 遅れ -71.7%
  > 【業態】上下水処理設備工事で首位級。処理機の販売・運営も。水資源循環に強み。
  > 【いま】終値3,870円・直近5日+3.06%（材料未確認）
  > 【調子】🔥絶好調（8/13） — ⚠進捗遅れ
  > 【水準】🟢値頃（5.0/7） — PER14.09倍・PEG0.450・52週74.7% ／ 💰単元38.7万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 3864 Mitsubishi Paper Mills, Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1259｜💰12.6万｜—｜
- 7846 PILOT Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2125｜💰21.1万｜—｜
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜4490｜💰45.0万｜—｜
- 7537 Marubun Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2118｜💰21.2万｜—｜
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2191｜💰23.0万｜—｜
- 4919 Milbon Co., Ltd.｜granville_oshime｜🔥絶好調｜🟡やや割高｜PASS｜3785｜💰37.9万｜指値3698.4 SL3661.4・乖離-2.3%｜⚠日程不明・📆SQ・📐進捗 上振れ 35.7%
  > 【業態】美容院向けヘア化粧品専業で首位。ヘアケア製品や染毛剤など。ECで個人取込。
  > 【いま】終値3,785円・直近5日+0.00%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】🟡やや割高（2.8/7） — PER25.75倍・PEG1.093・52週91.1% ／ 💰単元37.9万円
  > 【戦略】3698.4円までの押し目を指値で待つ。SL3661.4円（25日線基準）
- 7970 Shin-Etsu Polymer Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜2326｜💰23.3万｜—｜
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜PASS｜350.4｜💰3.5万｜指値350.1 SL348.4・乖離-0.1%｜⚠日程不明・📆SQ
  > 【業態】セブンイレブン店舗内などにATMを全国展開。キャッシュレス化に備え非銀行と提携。
  > 【いま】終値350.4円・直近5日-0.26%・📌その他重要開示(Correction) Partial correction of “October 2026 Monthly Data (Non-consolidated)”
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（3.0/7） — PER17.79倍・PEG0.685・52週88.0% ／ 💰単元3.5万円
  > 【戦略】350.1円までの押し目を指値で待つ。SL348.4円（25日線基準）
- 456A Human Made Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜1865｜💰18.6万｜⛔型不一致(既に支持帯以下)｜🚨決算直前 12/11(残1営業日)・📐進捗 上振れ 14.7%
  > 【業態】ストリートファッションなどを主力とするアパレルブランドを展開する。
  > 【いま】終値1,865円・直近5日-3.22%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟡やや割高（2.0/7） — PER46.16倍・PEG2.307・52週75.3% ／ 💰単元18.6万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3547 UNISIA HOLDINGS CO.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜2030｜💰20.7万｜—｜
- 1762 Takamatsu Construction Group Co., Ltd.｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜4350｜💰42.1万｜—｜
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜2181｜💰21.8万｜—｜
- 2326 Digital Arts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜6780｜💰67.9万｜—｜
- 3479 TKP Corporation｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜2031｜💰19.2万｜—｜
- 4417 Global Security Experts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜8490｜💰84.9万｜—｜
- 4498 Cybertrust Japan Co.Ltd.｜granville_oshime/changepoint🔔🔔/changepoint｜⚡好調｜🔴過熱｜FAIL_INSEN｜2260｜💰25.5万｜—｜
- 4475 Hennge K.K.｜granville_oshime/changepoint🔔🔔/changepoint｜⚡好調｜🔴過熱｜PASS｜3295｜💰33.0万｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 【業態】企業向けクラウドセキュリティーサービス「HENNGEOne」提供。メール配信に強み。
  > 【いま】終値3,295円・直近5日+10.61%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🔴過熱（0.0/7） — PER57.91倍・PEG2.841・52週99.2% ／ 💰単元33.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_INSEN｜735｜💰7.3万｜—｜
- 9470 Gakken Holdings Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜1092｜💰10.1万｜—｜
- 7947 FP Corporation｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜3285｜💰32.9万｜—｜
- 4373 Simplex Holdings,Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜1358｜💰13.1万｜—｜
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜963｜💰9.6万｜指値929 SL924.4・乖離-3.5%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ・📐進捗 上振れ 10.6%
  > 【業態】アーティストの有料ファンサイト運営と電子チケットが主力。関連EC事業・コンテンツ配信も。
  > 【いま】終値963円・直近5日+6.88%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🔴過熱（1.4/7） — PER19.22倍・PEG1.838・52週91.9% ／ 💰単元9.6万円
  > 【戦略】929円までの押し目を指値で待つ。SL924.4円（25日線基準）
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜2223｜💰22.2万｜⛔提案なし(指名鮮度切れ 11営業日)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
  > 【業態】運用型広告・SEOコンサルなどデジタルマーケティング事業やアプリ開発。キャリア支援も。
  > 【いま】終値2,223円・直近5日+5.51%（材料未確認）
  > 【調子】⚡好調（5/13） — 税引前代替
  > 【水準】🔴過熱（1.4/7） — PER21.62倍・PEG1.815・52週85.9% ／ 💰単元22.2万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜5590｜💰53.9万｜—｜
- 436A CyberSolutions, Inc.｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜1572｜💰15.6万｜—｜
- 9889 JBCC Holdings Inc.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜2157｜💰21.1万｜—｜
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_INSEN｜5820｜💰59.7万｜—｜
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜✅順調｜🔴過熱｜PASS｜3285｜💰32.9万｜指値3045.1 SL3030・乖離-7.3%｜📑TOPIX低減対象（次 01/29 第2回/8）・📆SQ・📐進捗 上振れ 31.8%
  > 【業態】イオン中心に大型SC内に遊戯施設を展開。業界首位。海外にも積極出店。
  > 【いま】終値3,285円・直近5日+7.35%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】🔴過熱（0.0/7） — PER21.65倍・PEG—・52週95.7% ／ 💰単元32.9万円
  > 【戦略】3045.1円までの押し目を指値で待つ。SL3030円（25日線基準）
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜PASS｜5990｜💰59.9万｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明・📐進捗 上振れ 24.4%
  > 【業態】食品軽包装資材商社。食品加工業向け中心。東北・北関東地盤。M&Aで拡大。
  > 【いま】終値5,990円・直近5日+0.67%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】🔴過熱（0.0/7） — PER28.95倍・PEG7.153・52週94.8% ／ 💰単元59.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 5133 Terilogy Holdings Corporation｜granville_oshime/granville_rebound｜➖横ばい｜⚪妥当｜FAIL_INSEN｜379｜💰3.9万｜—｜
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい｜⚪妥当｜PASS｜1942｜💰19.4万｜指値1792.2 SL1783.3・乖離-7.7%｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ
  > 【業態】公認会計士、税理士主体のM&A仲介業務。ネット活用のマッチングシステムに強み。
  > 【いま】終値1,942円・直近5日+8.73%（材料未確認）
  > 【調子】➖横ばい（2/13）
  > 【水準】⚪妥当（3.0/7） — PER14.23倍・PEG1.392・52週99.2% ／ 💰単元19.4万円
  > 【戦略】1792.2円までの押し目を指値で待つ。SL1783.3円（25日線基準）
- 9824 Senshu Electric Co., Ltd.｜granville_oshime/granville_rebound｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜7070｜💰66.6万｜—｜
- 2664 Cawachi Limited｜granville_oshime｜🔻悪化｜🔴過熱｜FAIL_INSEN｜4195｜💰41.6万｜—｜
- 3697 SHIFT, Inc.｜granville_oshime｜取得不可｜⚪妥当｜PASS｜1268｜💰12.7万｜指値1143 SL1137.3・乖離-9.9%・⏳待機: 到達まで乖離-9.9%｜📆SQ
  > 【業態】ソフトウエアのテスト受託事業が主力。ソフトの品質保証や関連コンサル、マーケティングも。
  > 【いま】終値1,268円・直近5日+7.28%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⚪妥当（4.2/7） — PER—倍・PEG—・52週92.3% ／ 💰単元12.7万円
  > 【戦略】1143円までの押し目を指値で待つ。SL1137.3円（25日線基準）
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可｜⚪妥当｜PASS｜2243｜💰22.4万｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
  > 【業態】ヘアケア製品と美容家電が主力。化粧品や健康食品関連の開発・販売を展開。
  > 【いま】終値2,243円・直近5日+0.09%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⚪妥当（4.2/7） — PER—倍・PEG—・52週78.5% ／ 💰単元22.4万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4686 JUSTSYSTEMS CORPORATION｜granville_oshime｜取得不可｜⏸判定不能｜PASS｜4890｜💰48.9万｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 【業態】日本語変換、法人向けソフト等を展開。通信教育が拡大。キーエンスの持分法適用。
  > 【いま】終値4,890円・直近5日+2.09%（材料未確認）
  > 【調子】取得不可（—/13） — ⚠減速
  > 【水準】⏸判定不能 — PER—倍・PEG—・52週79.7% ／ 💰単元48.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 7976 Mitsubishi Pencil Co., Ltd.｜granville_oshime｜－未評価｜－未評価｜PASS｜3520｜💰35.2万｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】筆記具の大手メーカー。ボールペンが主力、「uni」ブランド。ペンタイプの化粧品も。
  > 【いま】終値3,520円・直近5日-0.28%（材料未確認）
  > 【調子】－未評価（次回①-9で算定）
  > 【水準】－未評価（次回①-9で算定） — PER—倍・PEG—・52週84.5% ／ 💰単元35.2万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8153 Mos Food Services, Inc.｜granville_oshime｜－未評価｜－未評価｜PASS｜4825｜💰48.2万｜指値4786.6 SL4762.8・乖離-0.8%｜⚠日程不明・📆SQ
  > 【業態】ファストフード大手。FC中心「モスバーガー」展開。商品開発力に定評。ダスキンと提携。
  > 【いま】終値4,825円・直近5日-2.62%（材料未確認）
  > 【調子】－未評価（次回①-9で算定）
  > 【水準】－未評価（次回①-9で算定） — PER—倍・PEG—・52週82.2% ／ 💰単元48.2万円
  > 【戦略】4786.6円までの押し目を指値で待つ。SL4762.8円（25日線基準）
- 5027 AnyMind Group Inc.｜granville_rebound｜🚀確変｜🟢値頃｜FAIL_INSEN｜591｜💰5.8万｜—｜
- 7360 ONDECK Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜PASS_DOJI｜856｜💰8.6万｜⛔型不一致(十字線: トウバ)｜📐進捗 遅れ -17.6%
  > 【業態】中小企業を中心にM&Aの仲介やアドバイザリー業務。事業承継案件などに力。
  > 【いま】終値856円・直近5日-6.35%（材料未確認）
  > 【調子】🔥絶好調（10/13） — ⚠進捗遅れ
  > 【水準】💎割安（7.0/7） — PER6.92倍・PEG0.020・52週33.3% ／ 💰単元8.6万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜1006｜💰10.1万｜—｜
- 6317 Kitagawa Corporation｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3020｜💰28.8万｜—｜
- 7713 Sigma Koki Co., Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜2805｜💰27.6万｜—｜
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🔥絶好調｜💎割安｜PASS_DOJI｜220｜💰2.2万｜逆指値227(上限229.3) SL206・乖離3.2%・⏳確認足待ち｜⚠日程不明・📆SQ・⚠市場に劣後 RS20 -23.1pt・📐進捗 遅れ -10.9%
  > 【業態】携帯端末の電子決済端末アプリサービス展開。マイナンバー対応やITコンサル・開発も。
  > 【いま】終値220円・直近5日-8.33%（材料未確認）
  > 【調子】🔥絶好調（9/13） — ⚠進捗遅れ
  > 【水準】💎割安（7.0/7） — PER13.41倍・PEG0.060・52週35.7% ／ 💰単元2.2万円
  > 【戦略】当日高値超えの逆指値227円で順張り参戦を検討。上限229.3円・SL206円目安
- 3696 CERES INC.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜1890｜💰18.7万｜—｜
- 7609 Daitron Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜3825｜💰38.5万｜—｜
- 8050 SEIKO GROUP CORPORATION｜granville_rebound｜🔥絶好調｜🟢値頃｜PASS｜8631｜💰86.3万｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明・📐進捗 上振れ 17.2%
  > 【業態】腕時計で国内首位級、ムーブメント世界的。精密・電子部品、デバイス、クロック等展開。
  > 【いま】終値8,631円・直近5日-9.85%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】🟢値頃（5.6/7） — PER21.95倍・PEG0.506・52週60.8% ／ 💰単元86.3万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 5256 Fusic Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜2620｜💰26.6万｜—｜
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3215｜💰31.7万｜—｜
- 5033 Nulab Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1217｜💰12.1万｜—｜
- 9104 Mitsui O.S.K.Lines,Ltd.｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜6851｜💰68.6万｜—｜
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜436｜💰4.3万｜—｜
- 4937 Waqoo Inc.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1999｜💰20.2万｜—｜
- 428A Cypress Holdings Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜1419｜💰14.2万｜終値指値1419 SL1387｜📋カルテ窓 01/07(残18営業日)・📆SQ
  > 【業態】「築地食堂源ちゃん」などの飲食事業やグループ会社の経営管理を手掛ける。
  > 【いま】終値1,419円・直近5日-0.07%（材料未確認）
  > 【調子】⚡好調（7/13） — ⚠減速
  > 【水準】⚪妥当（4.0/7） — PER24.51倍・PEG0.619・52週58.7% ／ 💰単元14.2万円
  > 【戦略】当日終値1419円の指値で反転を取りにいく。SL1387円（直近5日安値）
- 4040 NANKAI CHEMICAL COMPANY LIMITED｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜3660｜💰36.5万｜—｜
- 7083 AHC Group Inc｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1007｜💰10.3万｜—｜
- 3850 INTRAMART CORPORATION｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜3210｜💰32.0万｜—｜
- 3763 Pro-Ship Incorporated｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜1765｜💰17.6万｜—｜
- 6638 Mimaki Engineering Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜2066｜💰20.8万｜—｜
- 7213 LECIP Holdings Corporation｜granville_rebound｜⚡好調｜💎割安｜PASS｜596｜💰6.0万｜⛔提案なし(指名鮮度切れ 20営業日)｜⚠日程不明
  > 【業態】車両用電装機器が主力。バスの運賃収受機器や乗り物用LED電源など。
  > 【いま】終値596円・直近5日+2.23%（材料未確認）
  > 【調子】⚡好調（5/13） — ⚠進捗遅れ
  > 【水準】💎割安（6.0/7） — PER7.02倍・PEG0.270・52週62.5% ／ 💰単元6.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 4667 Aisan Technology Co.,Ltd.｜granville_rebound/changepoint/changepoint🔔｜⚡好調｜🟢値頃｜FAIL_INSEN｜684｜💰7.0万｜—｜
- 6904 Harada Industry Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜622｜💰6.2万｜終値指値622 SL598｜⚠日程不明・📆SQ・📐進捗 上振れ 51.4%
  > 【業態】車載用アンテナ首位。ケーブル、アンプなど自動車関連部品も展開。海外にも拠点。
  > 【いま】終値622円・直近5日-6.18%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（3.0/7） — PER13.15倍・PEG3.415・52週22.7% ／ 💰単元6.2万円
  > 【戦略】当日終値622円の指値で反転を取りにいく。SL598円（直近5日安値）
- 4052 Ficha Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜563｜💰5.7万｜—｜
- 4396 System Support Holdings Inc.｜granville_rebound｜✅順調｜⚪妥当｜FAIL_INSEN｜1380｜💰13.4万｜—｜
- 4849 en Inc.｜granville_rebound｜⚠減速｜🟡やや割高｜PASS｜1638｜💰16.4万｜終値指値1638 SL1564｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・📆SQ・📐進捗 上振れ 99.1%・⚠業績基調が下向き（⚠減速）
  > 【業態】ネット求人大手で情報サイト運営。広告が収入源。採用支援engage事業は売却。
  > 【いま】終値1,638円・直近5日+3.93%（材料未確認）
  > 【調子】⚠減速（3/13） — 質注意
  > 【水準】🟡やや割高（2.0/7） — PER11.35倍・PEG—・52週65.1% ／ 💰単元16.4万円
  > 【戦略】当日終値1638円の指値で反転を取りにいく。SL1564円（直近5日安値）
- 5599 S&J Corporation｜granville_rebound｜✅順調｜🟡やや割高｜PASS｜1557｜💰15.6万｜⛔提案なし(材料後出し)｜⚠日程不明・📐進捗 遅れ -20.2%・⚡材料後出し
  > 【業態】サイバーセキュリティ対策専業。企業中心に監視・受託・コンサルティングサービスを手掛ける。
  > 【いま】終値1,557円・直近5日+6.79%・📌その他重要開示S&J、電通PRコンサルティング、電通総研の3社がサイバー危機対応を学べるオンライン講座を提供開始
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🟡やや割高（2.0/7） — PER21.42倍・PEG2.641・52週39.6% ／ 💰単元15.6万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 6676 BUFFALO INC.｜granville_rebound｜⚠減速｜🔴過熱｜FAIL_INSEN｜3400｜💰34.4万｜—｜
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化｜⚪妥当｜PASS｜1246｜💰12.5万｜⛔提案なし(指名鮮度切れ 11営業日)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明・⚠業績基調が下向き（🔻悪化）
  > 【業態】三菱系の機械専門商社。環境・化学・機械が主。生活関連も。プラントに強み。
  > 【いま】終値1,246円・直近5日+17.99%（材料未確認）
  > 【調子】🔻悪化（2/13） — 質注意
  > 【水準】⚪妥当（4.2/7） — PER—倍・PEG—・52週99.2% ／ 💰単元12.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 3909 Showcase, Inc. (Japan)｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜420｜💰4.7万｜—｜
- 4884 Kringle Pharma, Inc.｜granville_rebound｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜655｜💰6.5万｜—｜
- 3858 Ubiquitous AI Corporation｜granville_rebound｜⚠減速｜⚪妥当｜FAIL_INSEN｜685｜💰7.2万｜—｜
- 3845 I-Freek Mobile Inc.｜granville_rebound｜🔻悪化｜⚪妥当｜PASS_DOJI｜285｜💰2.9万｜逆指値294(上限296.9) SL272・乖離3.2%・⏳確認足待ち｜⚠日程不明・📆SQ・⚠市場に劣後 RS20 -19.2pt・📐進捗 遅れ -10.6%・⚠業績基調が下向き（🔻悪化）
  > 【業態】スマホ向け情報配信からコンテンツ制作にシフト。クリエイター支援。アプリやLINEスタンプも。
  > 【いま】終値285円・直近5日-8.65%（材料未確認）
  > 【調子】🔻悪化（1/13） — 赤字・上限適用
  > 【水準】⚪妥当（3.0/7） — PER—倍・PEG—・52週53.7% ／ 💰単元2.9万円
  > 【戦略】当日高値超えの逆指値294円で順張り参戦を検討。上限296.9円・SL272円目安
- 3565 Ascentech KK｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜431｜💰4.4万｜—｜
- 4240 Cluster Technology Co., Ltd.｜granville_rebound｜🔻悪化｜🟡やや割高｜PASS｜468｜💰4.7万｜終値指値468 SL425｜⚠日程不明・📆SQ・⚠業績基調が下向き（🔻悪化）
  > 【業態】機能性樹脂複合材料から成形加工までナノテクを一貫開発。精密部品に展開。
  > 【いま】終値468円・直近5日+1.30%（材料未確認）
  > 【調子】🔻悪化（0/13） — 質注意
  > 【水準】🟡やや割高（2.0/7） — PER67.83倍・PEG—・52週23.7% ／ 💰単元4.7万円
  > 【戦略】当日終値468円の指値で反転を取りにいく。SL425円（直近5日安値）
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可｜💎割安｜FAIL_INSEN｜284｜💰2.9万｜—｜
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算)｜🟢値頃｜FAIL_INSEN｜1017｜💰10.3万｜—｜
## 変化点銘柄
- 5803 Fujikura Ltd.｜changepoint🔔/changepoint｜🚀確変｜💎割安｜FAIL_INSEN｜2390｜💰24.3万｜—｜
- 265A Hmcomm Inc.｜changepoint🔔🔔｜🚀確変｜🟢値頃｜FAIL_INSEN｜561｜💰5.9万｜—｜
- 4011 Headwaters Co.,Ltd｜changepoint🔔｜🚀確変｜🟢値頃｜FAIL_INSEN｜1460｜💰15.2万｜—｜
- 7695 Reform Technology, Inc.｜changepoint🔔｜🚀確変｜⚪妥当｜FAIL_INSEN｜845｜💰8.5万｜—｜
- 6866 Hioki E.E. Corporation｜changepoint/changepoint🔔/changepoint🔔🔔｜🔥絶好調｜💎割安｜FAIL_INSEN｜8680｜💰88.6万｜—｜
- 7318 Serendip Holdings Co.,Ltd.｜changepoint/changepoint🔔🔔｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜927｜💰8.9万｜—｜
- 4368 Fuso Chemical Co.,Ltd.｜changepoint🔔/changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜2853｜💰28.6万｜—｜
- 6136 OSG CORP｜changepoint🔔｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3320｜💰32.4万｜—｜
- 9218 メンタルヘルステクノロジーズ｜changepoint🔔｜⚡好調｜⚪妥当｜FAIL_INSEN｜750｜💰7.6万｜—｜
- 5590 NETSTARS Co.,Ltd.｜changepoint🔔｜⚡好調｜💎割安｜FAIL_INSEN｜631｜💰6.3万｜—｜
- 4488 AI inside Inc.｜changepoint🔔｜⚡好調｜🟢値頃｜FAIL_INSEN｜1703｜💰16.3万｜—｜
- 593A Tier IV, Inc.｜changepoint🔔🔔/changepoint/changepoint🔔｜⚡好調｜⚪妥当｜PASS｜1796｜💰18.0万｜終値指値1796 SL1640｜🔒実弾封印中(PL3紙ログ収集中)・📑TOPIX新規採用（2026-10-30 組入）・⚠日程不明・📆SQ
  > 【業態】自動運転ソフトウェア「Autoware」を活用した自動運転車両の開発を手掛ける。
  > 【いま】終値1,796円・直近5日-2.44%（材料未確認）
  > 【調子】⚡好調（6/13） — 赤字企業(経常赤字)
  > 【水準】⚪妥当（4.2/7） — PER—倍・PEG—・52週31.7% ／ 💰単元18.0万円
  > 【戦略】発火日終値1796円の指値。追撃禁止・SL1640円。🔒実弾封印中（PL3紙ログ収集中）
- 6597 HPC SYSTEMS Inc.｜changepoint/changepoint🔔｜⚡好調｜🟢値頃｜FAIL_INSEN｜2660｜💰27.3万｜—｜
- 4165 PLAID Inc.｜changepoint🔔🔔｜🔻悪化｜💎割安｜FAIL_UWAHIGE｜221｜💰2.2万｜—｜
- 6284 日精エー・エス・ビー機械｜changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜8530｜💰86.2万｜—｜
- 4071 Plus Alpha Consulting Co.,Ltd.｜changepoint🔔｜✅順調｜⚪妥当｜PASS｜1915｜💰19.1万｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 【業態】データ分析プラットホーム・クラウドの提供。マーケティング、人材活用分野に強み。
  > 【いま】終値1,915円・直近5日-0.47%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】⚪妥当（3.0/7） — PER9.57倍・PEG4.137・52週8.5% ／ 💰単元19.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 4493 Cyber Security Cloud, Inc.｜changepoint｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜2029｜💰20.9万｜—｜
- 3993 PKSHA Technology Inc.｜changepoint🔔/changepoint｜取得不可｜⚪妥当｜FAIL_INSEN｜2850｜💰29.5万｜—｜
## 🤖AI特需銘柄（スキャン由来 ai/sr/dm/an）
- ①-S3 ai_scan: 当夜の ai 候補 0件（scored_at=2026-12-10 のもの）・波の詳細は ai_scan_today.json
- 4063 信越化学工業｜ai_momentum/ai_reversal/sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜5720｜💰57.8万｜—｜
- 6505 東洋電機製造｜ai_momentum/ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜3200｜💰32.1万｜—｜
- 6367 ダイキン工業｜ai_momentum/sr_universe/sr_momentum｜✅順調｜🔴過熱｜PASS｜24015｜💰240.2万｜逆指値24025(上限24265.2) SL22574.1・乖離0.0%｜⚠日程不明・⚠1単元でリスク枠超過(145,090円)・📆SQ
  > 【業態】エアコンで世界トップ級。業務用は国内圧倒。冷凍・冷蔵機器やフッソ化学事業も。
  > 【いま】終値24,015円・直近5日-1.17%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】🔴過熱（1.0/7） — PER23.86倍・PEG11.031・52週73.2% ／ 💰単元240.2万円
  > 【戦略】当日高値超えの逆指値24025円で順張り参戦を検討。上限24265.2円・SL22574.1円目安／⚠1単元リスク145,090円（枠超過）
- 6834 精工技研｜ai_reversal｜🚀確変｜💎割安｜FAIL_INSEN｜4325｜💰42.5万｜—｜
- 4062 イビデン｜ai_reversal/sr_reversal/an_reversal/sr_universe｜🚀確変｜🟢値頃｜FAIL_INSEN｜5874｜💰59.2万｜—｜
- 6857 アドバンテスト｜ai_reversal/sr_universe/sr_reversal/an_reversal｜🚀確変｜⚪妥当｜FAIL_INSEN｜27015｜💰280.4万｜—｜
- 8035 東京エレクトロン｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜8025｜💰87.8万｜—｜
- 6918 アバールデータ｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜2949｜💰29.7万｜—｜
- 7433 伯東｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1548｜💰15.5万｜—｜
- 6613 QDレーザ｜ai_reversal｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜1545｜💰15.8万｜—｜
- 4182 三菱ガス化学｜ai_reversal｜🔥絶好調｜💎割安｜PASS_DOJI｜3134｜💰31.3万｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 【業態】海外でメタノールを合弁生産。世界トップ級。基礎化学品、ファインケミカル、機能材料。
  > 【いま】終値3,134円・直近5日-6.62%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7） — PER9.40倍・PEG0.111・52週13.1% ／ 💰単元31.3万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 6779 日本電波工業｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1802｜💰18.6万｜—｜
- 2760 東京エレクトロンデバイス｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜4140｜💰41.9万｜—｜
- 6762 TDK｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜2477.5｜💰24.7万｜—｜
- 6981 村田製作所｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜5449｜💰54.9万｜—｜
- 7735 SCREENホールディングス｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜7425｜💰79.4万｜—｜
- 6227 AIメカテック｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜4090｜💰41.0万｜—｜
- 6752 パナソニックHD｜ai_reversal/an_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜3024｜💰30.5万｜—｜
- 8159 Tachibana Eletech Co., Ltd.｜ai_reversal/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜4455｜💰46.6万｜—｜
- 6758 ソニーグループ｜ai_reversal｜⚡好調｜⚪妥当｜PASS_DOJI｜4118｜💰41.2万｜⛔型不一致(十字線: トウバ)｜⚠日程不明
  > 【業態】AV機器世界大手。映画、ゲーム、音楽を展開。画像センサー等デバイス事業拡大。
  > 【いま】終値4,118円・直近5日-5.09%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（4.0/7） — PER18.04倍・PEG0.586・52週70.7% ／ 💰単元41.2万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 6971 京セラ｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜2908｜💰28.8万｜—｜
- 5208 有沢製作所｜ai_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜2225｜💰22.2万｜—｜
- 6643 戸上電機製作所｜ai_reversal｜✅順調｜⚪妥当｜PASS｜5050｜💰50.5万｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明・📐進捗 上振れ 23.6%
  > 【業態】高圧電力配電制御システム。電力向け依存度大。中国生産拡大。
  > 【いま】終値5,050円・直近5日+3.27%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】⚪妥当（4.0/7） — PER8.22倍・PEG27.302・52週32.5% ／ 💰単元50.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 6501 日立製作所｜ai_reversal/sr_universe｜✅順調｜🔴過熱｜PASS｜5593｜💰55.9万｜終値指値5593 SL5470｜⚠日程不明・📆SQ・ℹ相対強い RS20 14.0pt
  > 【業態】総合電機・重電トップ。事業広範で技術に定評。インフラ系重視。海外注力。
  > 【いま】終値5,593円・直近5日-3.03%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🔴過熱（1.0/7） — PER26.95倍・PEG3.542・52週74.3% ／ 💰単元55.9万円
  > 【戦略】当日終値5593円の指値で反転を取りにいく。SL5470円（直近5日安値）
- 2802 味の素｜ai_reversal/sr_reversal/dm_reversal/sr_universe｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜4374｜💰43.4万｜—｜
- 1982 日比谷総合設備｜ai_reversal/granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_INSEN｜3340｜💰32.5万｜—｜
- 9432 NTT｜ai_reversal/sr_universe｜⚠減速｜🔴過熱｜FAIL_INSEN｜174.9｜💰1.7万｜—｜
- 6146 ディスコ｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜44950｜💰476.6万｜—｜
- 6723 ルネサスエレクトロニクス｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜2720.5｜💰27.9万｜—｜
- 9984 ソフトバンクグループ｜ai_reversal/sr_universe｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜3458｜💰33.6万｜—｜
- 3407 旭化成｜sr_momentum/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜1614｜💰16.2万｜—｜
- 4307 野村総合研究所｜sr_momentum/sr_universe/an_momentum｜🔥絶好調｜⚪妥当｜PASS｜7486｜💰74.9万｜逆指値7520(上限7595.2) SL7059.4・乖離0.5%｜⚠日程不明・⚠1単元でリスク枠超過(46,060円)・📆SQ・📐進捗 遅れ -31.2%
  > 【業態】システム構築大手。コンサル・開発・運営と一貫。金融、流通に強み。野村証券系。
  > 【いま】終値7,486円・直近5日+7.71%（材料未確認）
  > 【調子】🔥絶好調（8/13） — 税引前代替
  > 【水準】⚪妥当（3.0/7） — PER33.80倍・PEG0.162・52週95.9% ／ 💰単元74.9万円
  > 【戦略】当日高値超えの逆指値7520円で順張り参戦を検討。上限7595.2円・SL7059.4円目安／⚠1単元リスク46,060円（枠超過）
- 4502 武田薬品工業｜sr_momentum/sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜7207｜💰72.5万｜—｜
- 7832 バンダイナムコホールディングス｜sr_momentum/sr_universe｜⚡好調｜🔴過熱｜PASS｜7301｜💰73.0万｜逆指値7321(上限7394.2) SL6872.3・乖離0.3%｜⚠日程不明・⚠1単元でリスク枠超過(44,870円)・📆SQ
  > 【業態】総合娯楽企業。玩具で首位級。人気キャラクターやゲーム、映像、娯楽施設など。
  > 【いま】終値7,301円・直近5日+1.01%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🔴過熱（1.0/7） — PER28.91倍・PEG1.665・52週93.6% ／ 💰単元73.0万円
  > 【戦略】当日高値超えの逆指値7321円で順張り参戦を検討。上限7394.2円・SL6872.3円目安／⚠1単元リスク44,870円（枠超過）
- 4452 花王｜sr_momentum/sr_universe/dm_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜4222｜💰41.9万｜—｜
- 4684 オービック｜sr_momentum/sr_universe｜⚡好調｜🔴過熱｜PASS｜6879｜💰68.8万｜⛔提案なし(材料後出し)｜⚠日程不明・⚡材料後出し
  > 【業態】独立系SI。企画から保守まで一貫。主力のERPは中小から大企業に拡大。
  > 【いま】終値6,879円・直近5日+4.80%・📌その他重要開示Notice Concerning Disposal of Treasury Shares as Restricted Share-Based Remuneration
  > 【調子】⚡好調（6/13）
  > 【水準】🔴過熱（1.0/7） — PER34.59倍・PEG2.381・52週98.7% ／ 💰単元68.8万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 4568 第一三共｜sr_momentum/granville_tenkan/sr_universe｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3022｜💰30.2万｜—｜
- 9983 ファーストリテイリング｜sr_momentum/sr_universe/dm_momentum/sr_reversal｜✅順調｜🔴過熱｜PASS｜79840｜💰798.4万｜⛔型不一致(既に支持帯以下)｜
  > 【業態】SPA大手で世界3位。「ユニクロ」を世界展開。アジア成長。「ジーユー」「セオリー」なども。
  > 【いま】終値79,840円・直近5日+1.06%（材料未確認）
  > 【調子】✅順調（3/13） — 税引前代替
  > 【水準】🔴過熱（1.0/7） — PER43.75倍・PEG4.531・52週73.4% ／ 💰単元798.4万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 9201 日本航空｜sr_momentum/sr_universe｜🔻悪化｜🔴過熱｜PASS｜3556｜💰35.6万｜逆指値3568(上限3603.7) SL3349.2・乖離0.3%｜⚠日程不明・📆SQ・⚠業績基調が下向き（🔻悪化）
  > 【業態】国際線、国内線2位。傘下にLCCジップエア、豪・中国系格安航空。マイレージ事業も。
  > 【いま】終値3,556円・直近5日+1.02%（材料未確認）
  > 【調子】🔻悪化（2/13） — 税引前代替
  > 【水準】🔴過熱（0.0/7） — PER13.90倍・PEG—・52週93.0% ／ 💰単元35.6万円
  > 【戦略】当日高値超えの逆指値3568円で順張り参戦を検討。上限3603.7円・SL3349.2円目安
- 9843 ニトリホールディングス｜sr_momentum/dm_momentum/sr_universe/dm_reversal｜➖横ばい｜🔴過熱｜PASS｜3588｜💰35.9万｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】家具・インテリア販売最大手。海外自社工場。島忠を傘下。モール事業、アパレルも。
  > 【いま】終値3,588円・直近5日-2.34%（材料未確認）
  > 【調子】➖横ばい（2/13）
  > 【水準】🔴過熱（0.0/7） — PER22.27倍・PEG7.786・52週87.9% ／ 💰単元35.9万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8766 東京海上ホールディングス｜sr_momentum/sr_reversal/sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜591.1｜💰5.9万｜—｜
- 8309 三井住友トラストグループ｜sr_momentum/sr_universe｜取得不可｜🔴過熱｜FAIL_INSEN｜1716｜💰16.8万｜—｜
- 4716 日本オラクル｜sr_momentum/sr_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜10570｜💰105.0万｜—｜
- 5401 日本製鉄｜sr_reversal/sr_universe/granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜684.2｜💰7.0万｜—｜
- 6963 ローム｜sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3089｜💰30.3万｜—｜
- 7267 本田技研工業｜sr_reversal/sr_universe｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1824.5｜💰18.5万｜—｜
- 4005 住友化学｜sr_reversal/granville_tenkan/sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜476.7｜💰4.7万｜—｜
- 5367 Nikkato Corporation｜sr_reversal/granville_rebound/sr_universe｜⚡好調｜🟢値頃｜FAIL_INSEN｜991｜💰10.0万｜—｜
- 4661 オリエンタルランド｜sr_reversal/sr_universe/dm_reversal｜⚡好調｜🔴過熱｜PASS｜3746｜💰37.5万｜終値指値3746 SL3528｜⚠日程不明・📆SQ・📐進捗 上振れ 18.5%
  > 【業態】東京ディズニーランド・シーを運営。入園者数世界有数。ホテルや商業施設なども。
  > 【いま】終値3,746円・直近5日-0.93%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🔴過熱（0.0/7） — PER46.02倍・PEG2.986・52週87.0% ／ 💰単元37.5万円
  > 【戦略】当日終値3746円の指値で反転を取りにいく。SL3528円（直近5日安値）
- 7203 トヨタ自動車｜sr_reversal/sr_universe｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3373｜💰34.2万｜—｜
- 9020 東日本旅客鉄道｜sr_reversal/sr_universe/dm_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3995｜💰38.9万｜—｜
- 1605 INPEX｜sr_reversal/sr_universe｜⚠減速｜🟢値頃｜FAIL_INSEN｜3440｜💰33.8万｜—｜
- 8795 T&Dホールディングス｜sr_reversal/sr_universe/granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜4856｜💰48.6万｜—｜
- 9202 ANAホールディングス｜sr_reversal/sr_universe｜🔻悪化｜🔴過熱｜PASS｜3340｜💰33.4万｜終値指値3340 SL3197｜⚠日程不明・📆SQ・📐進捗 上振れ 26.0%・⚠業績基調が下向き（🔻悪化）
  > 【業態】国内線、国際線で首位。アジア近距離路線に強み。傘下にピーチ、ウイングス。
  > 【いま】終値3,340円・直近5日+2.80%（材料未確認）
  > 【調子】🔻悪化（3/13） — 質注意
  > 【水準】🔴過熱（0.0/7） — PER14.47倍・PEG—・52週87.3% ／ 💰単元33.4万円
  > 【戦略】当日終値3340円の指値で反転を取りにいく。SL3197円（直近5日安値）
- 2914 日本たばこ産業｜sr_reversal/dm_reversal/sr_universe｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜6090｜💰60.5万｜—｜
- 4478 freee K.K.｜sr_reversal/changepoint/changepoint🔔/changepoint🔔🔔｜取得不可｜⚪妥当｜FAIL_INSEN｜2823｜💰28.4万｜—｜
- 4689 LINEヤフー｜sr_reversal/sr_universe｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜523.8｜💰5.1万｜—｜
- 4911 資生堂｜dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜4380｜💰42.9万｜—｜
- 4680 ラウンドワン｜dm_momentum｜🔥絶好調｜🟡やや割高｜PASS｜1591｜💰15.9万｜逆指値1596(上限1612) SL1499.3・乖離0.3%｜⚠日程不明・📆SQ
  > 【業態】複合レジャー大手。ボウリングやカラオケ、ゲーム、時間制スポーツなど。海外にも展開。
  > 【いま】終値1,591円・直近5日+10.99%（材料未確認）
  > 【調子】🔥絶好調（8/13） — 税引前代替
  > 【水準】🟡やや割高（2.8/7） — PER20.45倍・PEG0.916・52週99.5% ／ 💰単元15.9万円
  > 【戦略】当日高値超えの逆指値1596円で順張り参戦を検討。上限1612円・SL1499.3円目安
- 7550 ゼンショーホールディングス｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_UWAHIGE｜13020｜💰127.5万｜—｜
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜3651｜💰35.9万｜—｜
- 9861 吉野家ホールディングス｜dm_momentum/granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜5099｜💰49.4万｜—｜
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜1790｜💰17.8万｜—｜
- 8804 東京建物｜dm_momentum/granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3393｜💰33.2万｜—｜
- 3028 アルペン｜dm_momentum｜⚡好調｜⚪妥当｜PASS｜2676｜💰26.8万｜⛔提案なし(指名鮮度切れ 11営業日)｜📑TOPIX低減対象（次 01/29 第2回/8）・⚠日程不明
  > 【業態】スポーツ専門店最大手。スポーツ、ゴルフ、アウトドア用品店を全国展開。フィットネス事業も。
  > 【いま】終値2,676円・直近5日+1.67%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（3.0/7） — PER16.19倍・PEG0.892・52週93.0% ／ 💰単元26.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 9143 SG Holdings Co., Ltd.｜dm_momentum/granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1679｜💰16.8万｜—｜
- 2809 キユーピー｜dm_momentum/dm_reversal｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜4870｜💰48.2万｜—｜
- 1878 Daito Trust Construction Co., Ltd.｜dm_momentum/granville_tenkan｜✅順調｜⚪妥当｜PASS｜3401｜💰34.0万｜逆指値3410(上限3444.1) SL3200.7・乖離0.3%｜⚠日程不明・📆SQ
  > 【業態】地主に建物賃貸事業を提案。建設・賃貸仲介・管理・家賃保証など一貫。
  > 【いま】終値3,401円・直近5日+3.31%（材料未確認）
  > 【調子】✅順調（4/13） — ⚠減速
  > 【水準】⚪妥当（3.0/7） — PER10.19倍・PEG1.606・52週52.7% ／ 💰単元34.0万円
  > 【戦略】当日高値超えの逆指値3410円で順張り参戦を検討。上限3444.1円・SL3200.7円目安
- 3092 ZOZO｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜1203｜💰11.4万｜—｜
- 3087 ドトール・日レスホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜4310｜💰42.2万｜—｜
- 2801 キッコーマン｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜PASS｜1776.5｜💰17.8万｜逆指値1784(上限1801.8) SL1676・乖離0.4%・⏸位置不適(25MA下 -0.49%)｜⚠日程不明・📆SQ・📐進捗 上振れ 14.0%
  > 【業態】醤油で首位。酒類や食品も展開。北米事業が収益。アジアでデルモンテ商標権。
  > 【いま】終値1,776.5円・直近5日+0.79%（材料未確認）
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🔴過熱（1.4/7） — PER26.44倍・PEG19.650・52週73.3% ／ 💰単元17.8万円
  > 【戦略】当日高値超えの逆指値1784円で順張り参戦を検討。上限1801.8円・SL1676円目安
- 2229 カルビー｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜3410｜💰33.8万｜—｜
- 2269 明治ホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜4812｜💰47.5万｜—｜
- 2587 サントリー食品インターナショナル｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜5274｜💰53.0万｜—｜
- 2670 エービーシー・マート｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜3322｜💰32.7万｜—｜
- 2702 日本マクドナルドホールディングス｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜9954｜💰100.2万｜—｜
- 9616 共立メンテナンス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜4328｜💰41.1万｜—｜
- 2875 東洋水産｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜12085｜💰113.5万｜—｜
- 9531 東京ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜7083｜💰71.4万｜—｜
- 9532 大阪ガス｜dm_momentum｜➖横ばい｜🔴過熱｜PASS｜6157｜💰61.6万｜逆指値6174(上限6235.7) SL5794.2・乖離0.3%｜⚠日程不明・⚠1単元でリスク枠超過(37,980円)・📆SQ
  > 【業態】京阪地盤の都市ガス2位。電力・エネルギー注力。コージェネ推進。水素・アンモニアに技術。
  > 【いま】終値6,157円・直近5日-1.38%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（1.4/7） — PER15.93倍・PEG—・52週57.9% ／ 💰単元61.6万円
  > 【戦略】当日高値超えの逆指値6174円で順張り参戦を検討。上限6235.7円・SL5794.2円目安／⚠1単元リスク37,980円（枠超過）
- 2810 ハウス食品グループ本社｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4804｜💰48.9万｜—｜
- 7630 壱番屋｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜1239｜💰12.4万｜—｜
- 4912 ライオン｜dm_momentum｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜2413.5｜💰23.4万｜—｜
- 8276 平和堂｜dm_momentum｜⚠減速｜🟡やや割高｜PASS｜2624｜💰26.2万｜逆指値2633(上限2659.3) SL2474.1・乖離0.3%・⏸位置不適(25MA下 -1.34%／52週 29.2%)｜📋カルテ窓 12/24(残10営業日)・📆SQ・📐進捗 遅れ -18.3%・⚠業績基調が下向き（⚠減速）
  > 【業態】滋賀地盤のスーパー。大型店が主力。ドミナント戦略で拡大。中国に百貨店進出。
  > 【いま】終値2,624円・直近5日-0.04%（材料未確認）
  > 【調子】⚠減速（1/13） — ⚠進捗遅れ
  > 【水準】🟡やや割高（2.8/7） — PER13.24倍・PEG3.250・52週29.2% ／ 💰単元26.2万円
  > 【戦略】当日高値超えの逆指値2633円で順張り参戦を検討。上限2659.3円・SL2474.1円目安
- 9948 アークス｜dm_momentum/dm_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜3620｜💰36.2万｜—｜
- 9042 Hankyu Hanshin Holdings, Inc.｜dm_momentum/granville_tenkan｜⚠減速｜🔴過熱｜PASS｜5058｜💰50.6万｜逆指値5068(上限5118.7) SL4754.5・乖離0.2%｜⚠日程不明・⚠1単元でリスク枠超過(31,350円)・📆SQ・⚠業績基調が下向き（⚠減速）
  > 【業態】阪急阪神グループの持株会社。鉄道主軸にホテル、エンタメ等多角。梅田再開発。
  > 【いま】終値5,058円・直近5日+1.53%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🔴過熱（1.0/7） — PER12.97倍・PEG—・52週90.7% ／ 💰単元50.6万円
  > 【戦略】当日高値超えの逆指値5068円で順張り参戦を検討。上限5118.7円・SL4754.5円目安／⚠1単元リスク31,350円（枠超過）
- 9602 東宝｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜1894｜💰18.5万｜—｜
- 3391 Tsuruha Holdings Inc.｜dm_reversal/granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2428.5｜💰23.9万｜—｜
- 7419 Nojima Co.,Ltd.｜dm_reversal/granville_tenkan｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1311｜💰13.2万｜—｜
- 2730 Edion Corporation｜dm_reversal/granville_tenkan/granville_oshime｜⚡好調｜🟢値頃｜FAIL_INSEN｜2561｜💰25.2万｜—｜
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜2369.5｜💰23.1万｜—｜
- 3397 トリドールホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜5230｜💰52.3万｜—｜
- 7581 サイゼリヤ｜dm_reversal｜⚡好調｜🟡やや割高｜PASS｜8540｜💰85.4万｜⛔型不一致(既に支持帯以下)｜
  > 【業態】イタリアンレストラン「サイゼリヤ」を直営展開。低価格メニューに特色。中国展開に注力。
  > 【いま】終値8,540円・直近5日-0.93%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟡やや割高（2.0/7） — PER31.39倍・PEG1.331・52週85.9% ／ 💰単元85.4万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3003 ヒューリック｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1949.5｜💰19.2万｜—｜
- 4927 ポーラ・オルビスホールディングス｜dm_reversal/granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜1452｜💰14.6万｜—｜
- 8113 ユニ・チャーム｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜1082.5｜💰10.7万｜—｜
- 9887 松屋フーズホールディングス｜dm_reversal｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜5370｜💰53.0万｜—｜
- 3050 DCMホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜1638｜💰16.3万｜—｜
- 9021 西日本旅客鉄道｜dm_reversal｜➖横ばい｜🟡やや割高｜PASS｜3253｜💰32.5万｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】北陸、近畿、中国に鉄道を展開。関西圏、山陽新幹線と北陸新幹線が主力。
  > 【いま】終値3,253円・直近5日+1.43%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🟡やや割高（2.0/7） — PER12.44倍・PEG—・52週74.4% ／ 💰単元32.5万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 9022 東海旅客鉄道｜dm_reversal｜➖横ばい｜🟡やや割高｜PASS｜4381｜💰43.8万｜⛔型不一致(既に支持帯以下)｜⚠日程不明・📐進捗 上振れ 12.3%
  > 【業態】好採算の東海道新幹線が柱。在来線12路線保有。流通、不動産事業も。
  > 【いま】終値4,381円・直近5日-0.21%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🟡やや割高（2.0/7） — PER8.54倍・PEG—・52週72.4% ／ 💰単元43.8万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3088 マツキヨココカラ＆カンパニー｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜2843｜💰27.9万｜—｜
- 3099 三越伊勢丹ホールディングス｜dm_reversal｜➖横ばい｜🔴過熱｜PASS｜1861.5｜💰18.6万｜終値指値1861.5 SL1738.5｜⚠日程不明・📆SQ・ℹ相対強い RS20 8.6pt・📐進捗 上振れ 12.6%
  > 【業態】未取得（次回以降に取得）
  > 【いま】終値1,861.5円・直近5日-1.61%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（1.0/7） — PER19.62倍・PEG41.124・52週75.5% ／ 💰単元18.6万円
  > 【戦略】当日終値1861.5円の指値で反転を取りにいく。SL1738.5円（直近5日安値）
- 7516 コーナン商事｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4935｜💰49.0万｜—｜
- 2002 日清製粉グループ本社｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜2424.5｜💰24.0万｜—｜
- 8218 コメリ｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜4075｜💰39.6万｜—｜
- 3048 Bic Camera Inc.｜dm_reversal/granville_oshime｜⚠減速｜🟡やや割高｜PASS｜1738.5｜💰17.4万｜終値指値1738.5 SL1714｜📆SQ・⚠業績基調が下向き（⚠減速）
  > 【業態】家電量販店大手。首都圏駅前に大型店を展開。ネット販売も。傘下にコジマ。
  > 【いま】終値1,738.5円・直近5日-1.11%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🟡やや割高（2.0/7） — PER14.04倍・PEG9.277・52週49.3% ／ 💰単元17.4万円
  > 【戦略】当日終値1738.5円の指値で反転を取りにいく。SL1714円（直近5日安値）
- 9936 Ohsho Food Service Corp.｜dm_reversal/granville_tenkan｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜2949｜💰29.3万｜—｜
- 2267 Yakult Honsha Co., Ltd.｜dm_reversal/granville_tenkan｜⚠減速｜🔴過熱｜PASS｜2852｜💰28.5万｜逆指値2859.5(上限2888.1) SL2687・乖離0.3%｜⚠日程不明・📆SQ・⚠業績基調が下向き（⚠減速）
  > 【業態】乳酸菌飲料最大手。独自の販売員網に強み。医薬品推進。海外収益が柱。
  > 【いま】終値2,852円・直近5日+2.00%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🔴過熱（1.0/7） — PER17.23倍・PEG—・52週67.3% ／ 💰単元28.5万円
  > 【戦略】当日高値超えの逆指値2859.5円で順張り参戦を検討。上限2888.1円・SL2687円目安
- 3086 J.フロント リテイリング｜dm_reversal｜⚠減速｜🔴過熱｜PASS｜3178｜💰31.8万｜終値指値3178 SL2951｜📋カルテ窓 12/25(残11営業日)・📆SQ・ℹ相対強い RS20 6.4pt・⚠業績基調が下向き（⚠減速）
  > 【業態】大丸、松坂屋が統合。大手百貨店グループ。テナント導入推進。パルコ、GINZA-SIXも。
  > 【いま】終値3,178円・直近5日-0.16%（材料未確認）
  > 【調子】⚠減速（1/13） — 税引前代替
  > 【水準】🔴過熱（1.0/7） — PER26.77倍・PEG—・52週71.4% ／ 💰単元31.8万円
  > 【戦略】当日終値3178円の指値で反転を取りにいく。SL2951円（直近5日安値）
- 2695 くら寿司｜dm_reversal｜⚠減速｜🔴過熱｜PASS｜1703｜💰17.0万｜⛔提案なし(材料後出し)｜🚨決算直前 12/10(残0営業日)・📐進捗 遅れ -32.6%・⚠業績基調が下向き（⚠減速）・⚡材料後出し
  > 【業態】関西地盤の回転ずしチェーン「くら寿司」を直営で全国展開。店舗運営をIT化。
  > 【いま】終値1,703円・直近5日+1.61%・📊決算発表2026年10月期 決算短信〔日本基準〕（連結）
  > 【調子】⚠減速（0/13） — 質注意
  > 【水準】🔴過熱（1.0/7） — PER45.17倍・PEG—・52週50.6% ／ 💰単元17.0万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 8194 ライフコーポレーション｜dm_reversal｜⚠減速｜🔴過熱｜PASS｜2750｜💰27.5万｜終値指値2750 SL2640｜📋カルテ窓 01/12(残20営業日)・📆SQ・⚠業績基調が下向き（⚠減速）
  > 【業態】食品スーパー大手。首都圏・近畿地方で積極的に展開。三菱商事の持分法。
  > 【いま】終値2,750円・直近5日+1.78%（材料未確認）
  > 【調子】⚠減速（0/13）
  > 【水準】🔴過熱（0.0/7） — PER12.52倍・PEG3.637・52週82.7% ／ 💰単元27.5万円
  > 【戦略】当日終値2750円の指値で反転を取りにいく。SL2640円（直近5日安値）
- 4704 トレンドマイクロ｜an_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜8370｜💰85.3万｜—｜
- 408A iシェアーズ AI グローバル・イノベーション アクティブ ETF（ベストAI）｜an_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜230.3｜💰0.2万｜—｜
## 📡常駐観測（SR ユニバース）
- 5020 ENEOSホールディングス｜sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜1206.5｜💰12.4万｜—｜
- 5802 住友電気工業｜sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜1499.5｜💰14.9万｜—｜
- 6594 ニデック｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1763｜💰15.8万｜—｜
- 7013 IHI｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2676｜💰26.1万｜—｜
- 7011 三菱重工業｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜3071｜💰30.1万｜—｜
- 7201 日産自動車｜sr_universe｜⚡好調｜⚪妥当｜PASS｜238｜💰2.4万｜📡常駐観測（提案なし）｜⚠日程不明
  > 【業態】自動車大手。仏ルノー、三菱自と連合でグローバル展開。経営再建中。
  > 【いま】終値238円・直近5日-5.56%（材料未確認）
  > 【調子】⚡好調（7/13） — 赤字→黒字転換
  > 【水準】⚪妥当（3.5/7） — PER41.75倍・PEG—・52週5.0% ／ 💰単元2.4万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8830 住友不動産｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜3577｜💰34.7万｜—｜
- 1801 大成建設｜sr_universe｜⚡好調｜🟢値頃｜PASS｜11615｜💰116.2万｜📡常駐観測（提案なし）｜⚠日程不明・📐進捗 上振れ 22.2%
  > 【業態】非同族、総合建設大手。市街地再開発に強み。不動産縮小。国内事業に集中。
  > 【いま】終値11,615円・直近5日-2.15%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🟢値頃（5.0/7） — PER11.14倍・PEG1.344・52週12.5% ／ 💰単元116.2万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8267 イオン｜sr_universe｜⚡好調｜⚪妥当｜PASS_DOJI｜1114｜💰11.1万｜📡常駐観測（提案なし）｜⚠日程不明・📐進捗 遅れ -10.8%・⚡材料後出し
  > 【業態】総合小売大手。国内流通で首位。総合、食品スーパーが核、傘下に不動産・金融。
  > 【いま】終値1,114円・直近5日-5.03%・📌その他重要開示AEON Monthly Operating Performance of Major Consolidated Companies in November 2026
  > 【調子】⚡好調（5/13） — ⚠進捗遅れ
  > 【水準】⚪妥当（3.0/7） — PER42.20倍・PEG2.183・52週0.9% ／ 💰単元11.1万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 5713 住友金属鉱山｜sr_universe｜⚡好調｜🟡やや割高｜FAIL_INSEN｜6432｜💰64.6万｜—｜
- 6301 小松製作所｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜6100｜💰61.0万｜—｜
- 7012 川崎重工業｜sr_universe｜✅順調｜💎割安｜FAIL_INSEN｜1817.5｜💰18.0万｜—｜
- 6920 レーザーテック｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜37110｜💰380.5万｜—｜
- 8802 三菱地所｜sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜4044｜💰39.8万｜—｜
- 3382 セブン&アイ・ホールディングス｜sr_universe｜⚠減速｜🔴過熱｜PASS｜2222.5｜💰22.2万｜📡常駐観測（提案なし）｜📋カルテ窓 01/07(残18営業日)・📐進捗 上振れ 21.4%・⚠業績基調が下向き（⚠減速）
  > 【業態】流通大手。日米セブンイレブンが中核。百貨店売却。スーパー、金融も連結外へ。
  > 【いま】終値2,222.5円・直近5日-1.16%（材料未確認）
  > 【調子】⚠減速（3/13） — 減収
  > 【水準】🔴過熱（1.0/7） — PER18.13倍・PEG5.435・52週67.9% ／ 💰単元22.2万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 3289 東急不動産ホールディングス｜sr_universe｜➖横ばい｜💎割安｜PASS｜1191.5｜💰11.9万｜📡常駐観測（提案なし）｜⚠日程不明・📐進捗 遅れ -14.4%
  > 【業態】総合不動産大手。首都圏で住宅事業。商業ビルが収益源。リゾート開発、再エネ等。
  > 【いま】終値1,191.5円・直近5日+1.10%（材料未確認）
  > 【調子】➖横ばい（2/13） — ⚠減速
  > 【水準】💎割安（6.0/7） — PER8.51倍・PEG0.953・52週8.0% ／ 💰単元11.9万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 1812 鹿島建設｜sr_universe｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜4831｜💰46.8万｜—｜
- 9603 エイチ・アイ・エス｜sr_universe｜⚠減速｜💎割安｜PASS｜1019｜💰10.2万｜📡常駐観測（提案なし）｜🚨決算直前 12/11(残1営業日)・📐進捗 遅れ -22.2%・⚠業績基調が下向き（⚠減速）・⚠バリュートラップ疑い
  > 【業態】格安航空券最大手。海外・個人旅行に強み。事業を多角化。ハウステンボスは売却。
  > 【いま】終値1,019円・直近5日+0.69%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】💎割安（7.0/7） — PER—倍・PEG—・52週23.4% ／ 💰単元10.2万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8951 日本ビルファンド投資法人｜sr_universe｜⚠減速｜🟡やや割高｜FAIL_INSEN｜117900｜💰11.4万｜—｜
- 8952 ジャパンリアルエステイト投資法人｜sr_universe｜⚠減速｜🟡やや割高｜PASS｜105700｜💰10.6万｜📡常駐観測（提案なし）｜⚠日程不明・⚠業績基調が下向き（⚠減速）・⚡材料後出し
  > 【業態】三菱地所系不動産投資法人。都心の大型オフィス中心に運用。
  > 【いま】終値105,700円・直近5日+1.05%・📌その他重要開示規約 2026/12/10
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🟡やや割高（2.8/7） — PER41.98倍・PEG—・52週10.5% ／ 💰単元10.6万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8031 三井物産｜sr_universe｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜4665｜💰46.3万｜—｜
- 8316 三井住友フィナンシャルグループ｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜3055｜💰31.1万｜—｜
- 7182 ゆうちょ銀行｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜2949｜💰30.0万｜—｜
- 9433 KDDI｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜2825｜💰28.2万｜—｜
- 8306 三菱UFJフィナンシャル・グループ｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜3184｜💰32.6万｜—｜
- 8411 みずほフィナンシャルグループ｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜7721｜💰79.5万｜—｜
- 8591 オリックス｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜5350｜💰54.6万｜—｜
- 4519 中外製薬｜sr_universe｜取得不可｜⚪妥当｜PASS｜7344｜💰73.4万｜📡常駐観測（提案なし）｜⚠日程不明
  > 【業態】医薬品大手。ロシュ傘下で、タミフルなど拡大。抗がん、関節リウマチ剤が主力。
  > 【いま】終値7,344円・直近5日-1.22%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⚪妥当（3.0/7） — PER—倍・PEG—・52週29.0% ／ 💰単元73.4万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 7741 HOYA｜sr_universe｜業績データ取得不可(経常益予想非開示)｜🟡やや割高｜FAIL_UWAHIGE｜24890｜💰252.5万｜—｜
- 8058 三菱商事｜sr_universe｜業績データ取得不可(売上予想非開示)｜🔴過熱｜FAIL_INSEN｜5282｜💰52.9万｜—｜
- 8601 大和証券グループ本社｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜1712｜💰17.1万｜—｜
- 8604 野村ホールディングス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜1400.5｜💰14.1万｜—｜
- 9501 東京電力ホールディングス｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜411.8｜💰4.1万｜—｜
## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 212A FIT EASY Inc.｜FAIL_UWAHIGE｜📌その他重要開示 Notice Regarding Potential Personal Information Leak Due to Unauthorized Access
- 4441 Tobila Systems, Inc.｜PASS｜📌その他重要開示 【アンケート調査】企業の8割が従業員を狙った詐欺メール・SMSを懸念 一方、約6割が自社の対策は「不十分」と回答
- 9627 Ain Holdings Inc.｜PASS｜📌その他重要開示 Consolidated Financial Results for the First Half of Fiscal Year Ending April 30, 2027 [Under Japanese GAAP]
- 5201 AGC Inc.｜FAIL_INSEN｜📌その他重要開示 Changes in Executive Officers
- 7157 Lifenet Insurance Company｜FAIL_INSEN｜📌その他重要開示 [Summary]Lifenet's Cancer Insurance Applications from 20s and 30s Reach 131.4% YoY One Year After Launch
- 6969 松尾電機｜FAIL_INSEN｜📌その他重要開示 固定資産の取得(本社工場の再活用および物流拠点移転に伴う設備投資)に関するお知らせ
- 6505 東洋電機製造｜FAIL_INSEN｜📌その他重要開示 法定事後開示書類（合併）（株式会社ティーディー・ドライブ）
- 4684 オービック｜PASS｜📌その他重要開示 Notice Concerning Disposal of Treasury Shares as Restricted Share-Based Remuneration
- 9602 東宝｜FAIL_UWAHIGE｜📌その他重要開示 Notice Regarding Execution of Agreement for Transfer of Shares in Consolidated Subsidiary (Specified Subsidiary) Subaru Enterprise Co., Ltd., and Plan
- 2695 くら寿司｜PASS｜📌その他重要開示 Notice Regarding Differences Between Full-Year Consolidated Earnings Forecasts and Actual Results
- 141A TRIAL Holdings.Inc.｜FAIL_UWAHIGE｜📌その他重要開示 Monthly Sales Report, November 2026 (Retail/Preliminary)
- 2264 Morinaga Milk Industry Co., Ltd.｜FAIL_INSEN｜📌その他重要開示 Notice Regarding Absorption-Type Merger with MORITECK CO., LTD., a Wholly Owned Subsidiary
- 6072 ERTH Group Co.,Ltd.｜PASS｜📌その他重要開示 第２回無担保普通社債の発行、買取契約の締結、第８回新株予約権の資金使途変更及び株式会社Kaihouの行使意向に関するお知らせ
- 3399 Maruchiyo Yamaokaya Corporation｜FAIL_UWAHIGE｜📌その他重要開示 2027年1月期11月度売上高速報及び概況等について
- 4667 Aisan Technology Co.,Ltd.｜FAIL_INSEN｜📌その他重要開示 京都府精華町における自動運転バスの運行について
- 5599 S&J Corporation｜PASS｜📌その他重要開示 S&J、電通PRコンサルティング、電通総研の3社がサイバー危機対応を学べるオンライン講座を提供開始
- 6676 BUFFALO INC.｜FAIL_INSEN｜📌その他重要開示 [Delayed]Notice Concerning Status of Purchase of Treasury Shares
- 8267 イオン｜PASS_DOJI｜📌その他重要開示 AEON Monthly Operating Performance of Major Consolidated Companies in November 2026
- 8952 ジャパンリアルエステイト投資法人｜PASS｜📌その他重要開示 規約 2026/12/10
## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&page=1〜32（12/09 19:30〜12/10 20:00 の掲載分・base_day 以前）・フォールバックなし・①-9へ引き渡し 4件（recalc_queue 新規）
- 📊 1928 積水ハウス｜12-10 12:00｜2027年1月期　第3四半期決算短信〔日本基準〕(連結)
- 📊 2695 くら寿司｜12-10 15:30｜2026年10月期 決算短信〔日本基準〕（連結）
- 📊 4441 トビラシステ｜12-10 12:00｜2026年10月期　決算短信〔日本基準〕(非連結)
- 📊 9627 アインＨＤ｜12-10 15:30｜2027年４月期  第２四半期（中間期）決算短信〔日本基準〕（連結）
- 📌 141A トライアル｜12-10 15:30｜Monthly Sales Report, November 2026 (Retail/Preliminary)
- 📌 141A トライアル｜12-10 15:30｜2026年11月度 月次売上高速報(小売)
- 📌 1928 積水ハウス｜12-10 12:00｜Notice Regarding Change in Representative Directors
- 📌 1928 積水ハウス｜12-10 12:00｜代表取締役の異動について
- 📌 1928 積水ハウス｜12-10 12:00｜Consolidated Financial Results for the Nine Months Ended October 31, 2026 (Under Japanese GAAP)
- 📌 212A ＦＥＡＳＹ｜12-10 19:30｜Notice Regarding Potential Personal Information Leak Due to Unauthorized Access
- 📌 212A ＦＥＡＳＹ｜12-10 19:30｜不正アクセスによる個人情報漏えいのおそれに関するお知らせ
- 📌 2264 森永乳｜12-10 15:30｜Notice Regarding Absorption-Type Merger with MORITECK CO., LTD., a Wholly Owned Subsidiary
- 📌 2264 森永乳｜12-10 15:30｜Notice Regarding Absorption-Type Merger with MORINAGAMILK INDUSTRY BUSINESS SERVICE CO., LTD., a Wholly Owned Subsidiary
- 📌 2264 森永乳｜12-10 15:30｜Notice Regarding Absorption-Type Merger with Morinaga Milk Industry Sales Co., Ltd., a Wholly Owned Subsidiary
- 📌 2264 森永乳｜12-10 15:30｜当社完全子会社である株式会社モリテックとの吸収合併（簡易合併・略式合併）に関するお知らせ
- 📌 2264 森永乳｜12-10 15:30｜当社完全子会社である株式会社森永乳業ビジネスサービスとの吸収合併（簡易合併・略式合併）に関するお知らせ
- 📌 2264 森永乳｜12-10 15:30｜当社完全子会社である森永乳業販売株式会社との吸収合併（簡易合併・略式合併）に関するお知らせ
- 📌 2695 くら寿司｜12-10 15:30｜Notice Regarding Differences Between Full-Year Consolidated Earnings Forecasts and Actual Results
- 📌 2695 くら寿司｜12-10 15:30｜[Summary] Consolidated Financial Results for the Fiscal Year Ended October 31, 2026 (Under Japanese GAAP)
- 📌 2695 くら寿司｜12-10 15:30｜通期連結業績予想と実績値との差異に関するお知らせ
- 📌 3399 山岡家｜12-10 16:00｜2027年1月期11月度売上高速報及び概況等について
- 📌 4441 トビラシステ｜12-10 15:30｜【アンケート調査】企業の8割が従業員を狙った詐欺メール・SMSを懸念 一方、約6割が自社の対策は「不十分」と回答
- 📌 4441 トビラシステ｜12-10 13:00｜2026年10月期通期決算説明動画公開のお知らせ
- 📌 4441 トビラシステ｜12-10 12:00｜Notice Concerning Appointment of Directors and Executive Officers
- 📌 4441 トビラシステ｜12-10 12:00｜役員人事の内定に関するお知らせ
- 📌 4441 トビラシステ｜12-10 12:00｜Explanatory Notes on the Financial Results Presentation for the Fiscal Year Ended October 31, 2026
- 📌 4441 トビラシステ｜12-10 12:00｜2026年10月期通期決算説明資料の解説
- 📌 4441 トビラシステ｜12-10 12:00｜FY2026 Full-Year Results of Operations
- 📌 4441 トビラシステ｜12-10 12:00｜2026年10月期通期決算説明資料
- 📌 4441 トビラシステ｜12-10 12:00｜Notice Regarding Differences Between the Full-Year Earnings Forecast and Actual Results, and Dividends of Surplus (Dividend Increase)
- 📌 4441 トビラシステ｜12-10 12:00｜通期業績予想と実績値との差異および剰余金の配当（増配）に関するお知らせ
- 📌 4441 トビラシステ｜12-10 12:00｜Non-consolidated Financial Results for the Fiscal Year Ended October 31, 2026
- 📌 4667 アイサンテク｜12-10 15:00｜京都府精華町における自動運転バスの運行について
- 📌 4667 アイサンテク｜12-10 14:00｜投資家向け会社説明会開催のお知らせ
- 📌 4684 オービック｜12-10 15:30｜Notice Concerning Disposal of Treasury Shares as Restricted Share-Based Remuneration
- 📌 4684 オービック｜12-10 15:30｜譲渡制限株式報酬としての自己株式の処分に関するお知らせ
- 📌 5201 ＡＧＣ｜12-10 16:00｜Changes in Executive Officers
- 📌 5201 ＡＧＣ｜12-10 16:00｜執行役員の異動について
- 📌 5201 ＡＧＣ｜12-10 16:00｜Changes in the Representative Directors
- 📌 5201 ＡＧＣ｜12-10 16:00｜代表取締役の異動について
- 📌 5599 Ｓ＆Ｊ｜12-10 16:00｜S&J、電通PRコンサルティング、電通総研の3社がサイバー危機対応を学べるオンライン講座を提供開始
- 📌 6072 ＥＲＴＨ｜12-10 16:00｜第２回無担保普通社債の発行、買取契約の締結、第８回新株予約権の資金使途変更及び株式会社Kaihouの行使意向に関するお知らせ
- 📌 6167 冨士ダイス｜12-10 13:40｜「おおたオープンファクトリー2026」に参加
- 📌 6238 フリュー｜12-10 13:00｜かわいい×トレンド総合1位は「ちいかわ」。フレネミー・ドパガキなどが流行語に「フリューかわいいトレンド大賞 2026年」を発表
- 📌 6277 ホソミクロン｜12-10 08:00｜（訂正版）2026年定時株主総会招集ご通知
- 📌 6277 ホソミクロン｜12-10 08:00｜「第82回定時株主総会招集ご通知」の一部訂正について
- 📌 6505 東洋電｜12-10 17:00｜法定事後開示書類（合併）（株式会社ティーディー・ドライブ）
- 📌 6638 ミマキエンジ｜12-10 11:30｜資機材卸売販売会社「株式会社トーヨーコーポレーション」の株式取得に関する株式譲渡契約締結のお知らせ
- 📌 6676 ＢＵＦ｜12-10 15:40｜[Delayed]Notice Concerning Status of Purchase of Treasury Shares
- 📌 6969 松尾電｜12-10 15:30｜固定資産の取得(本社工場の再活用および物流拠点移転に伴う設備投資)に関するお知らせ
- 📌 7157 ライフネット｜12-10 15:35｜[Summary]Lifenet's Cancer Insurance Applications from 20s and 30s Reach 131.4% YoY One Year After Launch
- 📌 7157 ライフネット｜12-10 15:35｜ライフネット生命、がん保険の発売・刷新から1年で20代～30代の申込が前年比131.4%に拡大
- 📌 7267 ホンダ｜12-10 09:00｜Notice Concerning Changes in Representative Executive Officers and Related Changes in Directors
- 📌 7267 ホンダ｜12-10 09:00｜代表執行役の異動およびこれに関連する取締役の異動に関するお知らせ
- 📌 8267 イオン｜12-10 15:30｜AEON Monthly Operating Performance of Major Consolidated Companies in November 2026
- 📌 8267 イオン｜12-10 15:30｜イオン（株）11月度連結営業概況
- 📌 8410 セブン銀｜12-10 09:00｜(Correction) Partial correction of “October 2026 Monthly Data (Non-consolidated)”
- 📌 8410 セブン銀｜12-10 09:00｜（訂正）「2026年10月 月次データ（単体）」の一部訂正について
- 📌 8410 セブン銀｜12-10 09:00｜November 2026 Monthly Data (Non-consolidated)
- 📌 8410 セブン銀｜12-10 09:00｜2026年11月 月次データ（単体）
- 📌 8952 ジャパンＲＥ｜12-10 17:04｜規約 2026/12/10
- 📌 9602 東宝｜12-10 16:00｜Notice Regarding Execution of Agreement for Transfer of Shares in Consolidated Subsidiary (Specified Subsidiary) Subaru Enterprise Co., Ltd., and Plan
- 📌 9602 東宝｜12-10 16:00｜連結子会社（特定子会社）であるスバル興業株式会社の株式譲渡に係る契約の締結及び連結子会社（特定子会社）の異動（予定）に関するお知らせ
- 📌 9627 アインＨＤ｜12-10 15:30｜Consolidated Financial Results for the First Half of Fiscal Year Ending April 30, 2027 [Under Japanese GAAP]
- 📌 9956 バローＨＤ｜12-10 13:00｜NOTICE OF MONTHLY BUSINESS RESULTS FOR NOVEMBER (Fiscal Year Ended March 2027)
- 📌 9956 バローＨＤ｜12-10 13:00｜2027年3月期　11月度月次営業情報に関するお知らせ
## 総当りゲート
### 5手法・スキャン
- PASS 60: 4249、6570、8704、421A、135A、4286、5537、6418、6071、9556、4441、1960、7685、3498、3186、6952、7545、2782、4784、3769、8233、9627、6080、9024、3038、6460、7821、8698、4180、3994、3091、1980、7747、6367、6643、6501、4307、7832、4684、9983、9201、9843、4661、9202、4680、3028、1878、2801、9532、8276、9042、7581、9021、9022、3099、3048、2267、3086、2695、8194
- PASS_DOJI 2: 4182、6758
- FAIL_UWAHIGE 71: 6167、7637、212A、3675、4771、146A、3556、558A、7678、7409、8151、9560、4743、3116、8919、6432、3279、3097、9336、3349、9303、4776、8966、6463、9468、8508、4967、4324、319A、4755、3205、6850、7366、2802、4502、4452、4568、4716、7203、9020、2914、4689、4911、7550、3197、9861、8804、2809、3092、3087、2229、2269、2587、2670、2702、9616、2875、4912、9602、3391、7419、9064、3397、3003、8113、9887、3088、2002、8218、9936、4704
- FAIL_INSEN 124: 3374、6998、7480、5136、6862、4434、6264、3915、147A、4377、6387、4053、4258、4058、5821、9554、3798、4238、6943、6238、8336、9107、5741、6474、8346、4188、6914、7261、8386、4061、8393、4887、7004、1968、4633、9621、9037、1911、3291、8923、1663、4272、4975、5021、9301、6277、4768、1662、2726、6412、9956、9065、4095、5201、4043、2685、9008、6379、8399、9166、7389、8343、7157、6141、8359、8600、7173、8032、8616、3131、9308、6969、9962、2331、6016、3932、9434、9048、4063、6505、6834、4062、6857、8035、6918、7433、6613、6779、2760、6762、6981、7735、6227、6752、8159、6971、5208、1982、9432、6146、6723、9984、3407、8766、8309、5401、6963、7267、4005、5367、1605、8795、4478、8282、9143、9531、2810、7630、9948、2730、4927、3050、7516、408A
### グランビル
- PASS 35: 4587、9279、8012、8697、2429、1820、9003、4204、6072、7181、3053、446A、9551、4919、8410、456A、4475、3661、6533、4343、7504、6196、3697、4933、4686、7976、8153、8050、428A、7213、6904、4849、5599、8070、4240
- PASS_DOJI 3: 7360、3753、3845
- FAIL_UWAHIGE 28: 6482、141A、8803、1938、2502、9882、4528、7649、9605、1969、2432、5101、4543、3765、4888、7846、1762、2602、3479、4373、3399、9889、4431、3377、4937、7083、4052、4884
- FAIL_INSEN 73: 5411、6013、3252、3402、4023、9006、1941、3569、4091、8934、4554、5930、9513、2264、5423、7239、1925、7988、9045、9823、3231、5461、4540、8801、9404、9007、1928、9025、9869、2001、8425、3401、4994、9344、4611、3864、8173、7537、153A、7970、3547、2326、4417、4498、4228、9470、7947、436A、9678、5133、9824、2664、5027、4616、6317、7713、3696、7609、5256、5033、9104、4040、3850、3763、6638、4667、4396、6676、3909、3858、3565、4192、3077
### 変化点
- PASS 2: 593A、4071
- FAIL_UWAHIGE 2: 7318、4165
- FAIL_INSEN 14: 5803、265A、4011、7695、6866、4368、6136、9218、5590、4488、6597、6284、4493、3993
### 常駐観測
- PASS 7: 7201、1801、3382、3289、9603、8952、4519
- PASS_DOJI 1: 8267
- FAIL_UWAHIGE 5: 6594、7013、8802、1812、7741
- FAIL_INSEN 20: 5020、5802、7011、8830、5713、6301、7012、6920、8951、8031、8316、7182、9433、8306、8411、8591、8058、8601、8604、9501
- 除籍: 22件（SBIグループ登録解除候補）: 6804 ホシデン(first_seen 2026-11-09)、7366 ＬＩＴＡＬＩＣＯ（りたりこ）(first_seen 2026-11-09)、4503 アステラス製薬（アステラス）(first_seen 2026-11-09)、4765 ＳＢＩグローバルアセットマネジメント(first_seen 2026-11-09)、4523 エーザイ(first_seen 2026-11-09)、2206 江崎グリコ(first_seen 2026-11-09)、3964 オークネット(first_seen 2026-11-09)、417A ブルーゾーンホールディングス(first_seen 2026-11-09)、9401 東京放送ホールディングス(first_seen 2026-11-09)、4206 アイカ工業(first_seen 2026-11-09)、2384 ＳＢＳホールディングス(first_seen 2026-11-09)、9075 福山通運(first_seen 2026-11-09)、8388 阿波銀行(first_seen 2026-11-09)、6947 図研(first_seen 2026-11-09)、8551 北日本銀行(first_seen 2026-11-09)、7184 富山第一銀行(first_seen 2026-11-09)、7826 フルヤ金属(first_seen 2026-11-09)、4025 多木化学(first_seen 2026-11-09)、3371 ソフトクリエイトホールディングス(first_seen 2026-11-09)、1961 三機工業(first_seen 2026-11-09)、9503 関西電力(first_seen 2026-11-09)、4443 Ｓａｎｓａｎ(first_seen 2026-11-09)
## 機械詳細
- 検知内訳: 候補 86銘柄（新規 5）・プール 446（前夜 463）・評価 447（プール 446＋前夜提案の除籍銘柄 1）・SKIP 0・除籍 22・未マージPR由来 0（直近24hのリモートブランチ 1本は morning ⑤ の未マージPR＝候補は 12/08 付の古い値で全件プール在籍済みのため追加なし）
- log 追記 1件（2026-12-10）・gate_history: gate_history/2026-12-10.json 新規作成（verdicts 447／nominations 86）
- ヘッドライン: PASS 110件すべてに付与（抜粋なし）・群別 method33/scan29/granville38/changepoint2/universe8
- grades.json 1271銘柄/732KB・業種PER中央値 29業種
- method_score 保持 77件／null 370件
- kabutan 新規取得: 決算ページ 111件（発表日履歴・次回決算日）・トップページ 7/50件（打ち切り0）・profile_cache 本夜追加 6・業種埋め戻し 0（残り 1＝3480 はページから業態・業種を読めず）・業態「未取得」で出た件数 1
- earnings_log 本夜追記 4／リターン補完 18／日足なし未補完 321・gyoseki history 退避 0（再計算なし）
- pool_bars.json 449銘柄/397KB（1306 を含む）
- 鮮度ゲート: 鮮度切れ除外 14件・nom_age分布 0-2:142/3-10:194/11+:111・last_seen欠損 0件
- 業種 付与済み 437／未付与 10
- トレンド文脈: ctx {'レンジ': 224, '不一致': 102, '合致': 65, '不一致（長期下向き）': 56}・PASS のうち合致 17件・形態付き 168件
- 3日ルール: 判定2銘柄・streak≥3 1・streak=2 0・判定不可0
- 業種別PER中央値: 算出 29業種・sec_per_med を写せた銘柄 423件
- 開示の分類別件数（プール照合）: 📌62・📊4
- 熟成由来の候補 0件（watchlist triggered なし）
- 権利情報: rights_cache 総数 506・本夜 配当更新 0件／優待取得 0件（minkabu 優待ページが 403 のため取得不可・T+1/T+2 は権利日に当たらない）
- 次回決算日: 付与 279件（一覧 170／cache 109）・前年同期発表日 付与 828件・earnings_calendar.json 1274銘柄/205KB
- STEP 4.8 週末ブリーフ: スキップ（week_open=false）
- 提案の位置判定: ⏸位置不適 13件・⏸トラップ疑い 0・RS 劣後 8／相対強い 3
- スキャン由来: 収集 ai0/sr6/dm21/an0・常駐観測 82銘柄（除籍適用なし）
- master.json の変更行数: +10476/-11011（W=2）
