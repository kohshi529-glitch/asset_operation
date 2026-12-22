# 夜間ゲート 2026-12-22
## サマリー
- 評価 421 / PASS 93（PASS_DOJI 2）/ 発注可能提案 59件 / 市場: レンジ様子見（2026-12-22）
- 実行モード: 通常（本日 2026-12-22 火 営業日）/ base_day 2026-12-22 / week_open false（翌営業日 2026-12-23 水）
- 📆 翌営業日 12/23: なし（T+2 12/24: なし）
- 📑指数: 低減対象 提案7件／PASS12件／プール57件・新規採用 9件（index_flags 2026-10-07 公表分）・次の低減日 01/29 第2/8（あと25営業日・10営業日超先のため予告なし）
- 候補収集: 手法・枠・スキャン 111件＋変化点🔔 6件・新規指名 16・除籍 0
- 業績グレード: 再計算 2件（5013 キャッシュ無し＝—→✅順調 4/13・9828 次回決算日経過＝⚡好調→⚡好調 6/13）。値頃感は PASS/PASS_DOJI を当日終値で再計算（results のみ）
- 日足の補足: TOPIX 基準（1306）の 12/21 の足が取得元で欠損していたため、前夜の記録値で補って相対強弱を計算（他銘柄に欠損なし）
## 検証結果
- V1: ✅ proposals 59＝results entry_price 59＝模擬行 59＝通知母数 59
- V2: ✅ PASS+DOJI 93＝提案 59＋除外 30＋常駐観測 4・order_status null 0件
- V3: ✅ code重複 0件
- V4: ✅ 既存 static 変更 0件（新規 1件）
- V5: ✅ 変更キー ['earnings_log', 'gyoseki_cache', 'night_gate', 'pipeline', 'profile_cache', 'rights_cache', 'valuation_cache']・night_gate 内 ['pool', 'results', 'log', 'recalc_queue']・pipeline は runs.night_gate のみ・spec 不変
- V6: ✅ 絵文字不整合 0件
- V7: ✅ 必須セクション存在（week_open=false のため📅今週のカタリストは対象外）
- V8: ✅ 模擬行 59行: ｜後ろ空・単元記載・カンマなし
- V9: ✅ gate_history/2026-12-22.json 新規作成・verdicts/nominations 除き night_gate_today.json と完全一致
- V10: ✅ base_day 4箇所 ['2026-12-22']
- V11: ✅ master.json +10856/-9537（W=2 往復一致・.new 経由で差し替え）・上限70,000行以内
- V12: ✅ proposals/模擬行/results の順序一致（STEP 5.2(1) のキー）
- V13: ✅ grades 1299銘柄（gyoseki∪valuation 全件収録）/789KB ≤800KB・20キー/型/nx一致/業種中央値再計算 True・ix 256（pg ±100 範囲外 0件）
- V14: ✅ 出所不明/写し違い 0・保持 92件 {'kenmo_momentum': 18, 'stf_kakuhen': 4, 'kenmo_newhigh': 2, 'choruko_reversal': 26, 'ai_momentum': 5, 'ai_reversal': 2, 'sr_momentum': 6, 'sr_reversal': 3, 'dm_momentum': 4, 'dm_reversal': 14, 'granville_tenkan': 5, 'granville_oshime': 3}／null 329件
- V15: ✅ PASS 93件中 93件付与・5キー・組み立て不具合 0件（業績グレードの値そのものが「取得不可」のもの 8件）
- V16: ✅ 📊 当夜 1件・本夜追記 1・grade_before は再計算前・history最大 3・earnings_log 535件
- V17: ✅ pool_bars 423銘柄・先読みゼロ・保有3銘柄すべて収録・3日ルール 判定/判定不可 記録 3件
- V18: ✅ 鮮度切れ 14件すべて nom_age>10・誤除外0・全件 nom_age 保持
- V19: ✅ verdicts 421＝評価 421・12要素/ctx（判定不能 28件）・nominations 107＝last_seen==base_day 107・profile 既存書換 0
- V20: ✅ 1302銘柄・nx非null 241（一覧 138/個別 103）・hist有 1241・pxd 880・208KB・出典文字列なし
- V21: ✅ recent_pass 518銘柄・出所あり・当夜提案全件含む・保有情報不使用（保有のみ銘柄の混入 0件）
- V22: ✅ PASS_DOJI 2件 規則どおり・⏸位置不適の条件成立/誤通過0・トラップ整合・RS20 付与 421/421・RSタグ整合
- 公開物: ✅ 保有のみ銘柄のコード混入 0件・保有語 0件
## 保有アラート
- 保有3銘柄・アラート8件（詳細は通知）
## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 518・日程不明（❓）467・🚨0／📉1／⏰7／📋41（保有情報は使っていない）
- 📉決算反応日 12/22 4716 日本オラクル｜最後の提案 12/17（momentum 10875・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/25(残3営業日) 8233 Takashimaya Company, Limited｜最後の提案 12/21（reversal 1977.5・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/25(残3営業日) 7545 Nishimatsuya Chain Co., Ltd.｜最後の提案 12/18（reversal 1759・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/25(残3営業日) 6264 Marumae Co., Ltd.｜最後の提案 12/17（momentum 1516・⏸位置不適(52週 25.8%)）｜当夜 FAIL_INSEN
- ⏰決算 12/28(残4営業日) 2685 AND ST HD Co.Ltd.｜最後の提案 12/14（reversal 2963・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/24(残2営業日) 8276 平和堂｜最後の提案 12/14（momentum 2668・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/25(残3営業日) 3086 J.フロント リテイリング｜最後の提案 12/10（reversal 3178・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/25(残3営業日) 7630 壱番屋｜最後の提案 12/07（momentum 1242・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残14営業日) 2809 キユーピー｜最後の提案 12/22（momentum 4746・⏸位置不適(25MA下 -2.13%)）｜当夜 PASS
- 📋カルテ窓 01/07(残10営業日) 3382 セブン&アイ・ホールディングス｜最後の提案 12/22（reversal 2223・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残14営業日) 339A プログレス・テクノロジーズ グループ｜最後の提案 12/22（changepoint 710・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/13(残13営業日) 6505 東洋電機製造｜最後の提案 12/22（momentum 3295・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/18(残16営業日) 8966 HEIWA REAL ESTATE REIT Inc.｜最後の提案 12/22（reversal 122400・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残14営業日) 135A VRAIN Solution,Inc.｜最後の提案 12/21（momentum 3675・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/08(残11営業日) 3050 DCMホールディングス｜最後の提案 12/21（reversal 1577・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/12(残12営業日) 3349 COSMOS Pharmaceutical Corporation｜最後の提案 12/21（reversal 5785・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残14営業日) 3994 マネーフォワード｜最後の提案 12/21（momentum 6200・⏸位置不適(25MA下 -4.1%)）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残13営業日) 6136 OSG CORP｜最後の提案 12/21（changepoint 3445・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/12(残12営業日) 8194 ライフコーポレーション｜最後の提案 12/21（reversal 2704・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残14営業日) 9560 PROGRIT, Inc.｜最後の提案 12/21（momentum 1021・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残14営業日) 9983 ファーストリテイリング｜最後の提案 12/21（momentum 77780・⏸位置不適(25MA下 -4.1%)）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/12(残12営業日) 2726 PAL GROUP Holdings Co., Ltd.｜最後の提案 12/18（reversal 1350・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残14営業日) 3087 ドトール・日レスホールディングス｜最後の提案 12/18（momentum 4265・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/18(残16営業日) 3279 Activia Properties, Inc.｜最後の提案 12/18（reversal 127700・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残14営業日) 3479 TKP Corporation｜最後の提案 12/18（momentum 2032・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残14営業日) 4434 Serverworks Co., Ltd.｜最後の提案 12/18（momentum 3305・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残14営業日) 9602 東宝｜最後の提案 12/18（momentum 1877・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残14営業日) 3915 TerraSky Co., Ltd.｜最後の提案 12/17（momentum 2151・⏸位置不適(52週 29.5%)）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残13営業日) 4343 AEON Fantasy Co.,LTD.｜最後の提案 12/17（oshime 3160・⏳待機: 到達まで乖離-9.3%）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残14営業日) 618A KOMPEITO Inc.｜最後の提案 12/17（momentum 1754・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残13営業日) 7581 サイゼリヤ｜最後の提案 12/17（reversal 8280・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残14営業日) 4616 Kawakami Paint Mfg.Co.,Ltd.｜最後の提案 12/15（reversal 1000・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残13営業日) 3048 Bic Camera Inc.｜最後の提案 12/14（reversal 1748.5・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残14営業日) 3498 Kasumigaseki Capital Co., Ltd.｜最後の提案 12/14（reversal 6180・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残13営業日) 7360 ONDECK Co., Ltd.｜最後の提案 12/14（reversal 874・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残13営業日) 3377 BIKE-O & Co., Ltd.｜最後の提案 12/11（reversal 434・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/08(残11営業日) 3391 Tsuruha Holdings Inc.｜最後の提案 12/11（reversal 2520・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/07(残10営業日) 7649 Sugi Holdings Co.,Ltd.｜最後の提案 12/11（momentum 1367・⏸位置不適(25MA下 -0.85%／52週 21.1%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残14営業日) 3697 SHIFT, Inc.｜最後の提案 12/10（oshime 1143・⏳待機: 到達まで乖離-9.9%）｜当夜 評価外
- 📋カルテ窓 01/07(残10営業日) 428A Cypress Holdings Co., Ltd.｜最後の提案 12/10（reversal 1419・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/12(残12営業日) 7713 Sigma Koki Co., Ltd.｜最後の提案 12/09（reversal 2762・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/13(残13営業日) 6432 Takeuchi Mfg.Co., Ltd.｜最後の提案 12/08（reversal 7040・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/14(残14営業日) 6474 Nachi-Fujikoshi Corp.｜最後の提案 12/08（reversal 984・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/14(残14営業日) 3547 UNISIA HOLDINGS CO.｜最後の提案 12/04（oshime 1931・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/12(残12営業日) 7516 コーナン商事｜最後の提案 12/04（reversal 4900・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/07(残10営業日) 9948 アークス｜最後の提案 12/04（momentum 3705・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残13営業日) 3077 Horiifoodservice Co., Ltd.｜最後の提案 12/03（reversal 1010・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/13(残13営業日) 5246 ＥＬＥＭＥＮＴＳ｜最後の提案 12/03（momentum 894・⏸位置不適(25MA下 -0.37%)）｜当夜 評価外
- 📋カルテ窓 01/15(残15営業日) 7083 AHC Group Inc｜最後の提案 12/03（reversal 1080・✅即時可）｜当夜 FAIL_UWAHIGE
## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-12-21 の提案 105件 → 約定 83・不約定 22・判定不能 0（判定日 12/22 の足）
- 約定 421A Movin' Strategic Career CO.,LTD.｜momentum 3870 → 約定 3900・終値 3855（-1.15%）
- 約定 3475 Good Com Asset Co.,Ltd.｜momentum 1028 → 約定 1028・終値 1050（+2.14%）
- 約定 8704 TRADERS HOLDINGS CO LTD｜momentum 1251 → 約定 1251・終値 1239（-0.96%）
- 約定 135A VRAIN Solution,Inc.｜momentum 3675 → 約定 3675・終値 3640（-0.95%）
- 約定 656A Allganize Holdings,Inc.｜momentum 1212 → 約定 1212・終値 1282（+5.78%）
- 約定 6071 IBJ, Inc.｜momentum 916 → 約定 916・終値 922（+0.66%）
- 約定 4377 Ｇ－ワンキャリア｜momentum 2695 → 約定 2700・終値 2672（-1.04%）
- 約定 9556 INTLOOP, Inc.｜momentum 1815 → 約定 1815・終値 1816（+0.06%）
- 約定 4053 Sun Asterisk, Inc.｜momentum 602 → 約定 602・終値 591（-1.83%）
- 約定 3496 AZOOM CO.,LTD｜momentum 3865 → 約定 3900・終値 3825（-1.92%）
- 約定 8151 TOYO Corporation｜momentum 1961 → 約定 1961・終値 1952（-0.46%）
- 約定 4477 BASE, Inc.｜momentum 313 → 約定 313・終値 316（+0.96%）
- 約定 7409 AeroEdge Co.,Ltd｜momentum 1310 → 約定 1310・終値 1334（+1.83%）
- 約定 9560 PROGRIT, Inc.｜momentum 1021 → 約定 1028・終値 1008（-1.95%）
- 約定 5136 tripla Co.,Ltd.｜momentum 2725 → 約定 2744・終値 2810（+2.41%）
- 約定 4188 三菱ケミカルグループ｜reversal 1068 → 約定 1068・終値 1061.5（-0.61%）
- 約定 7564 Workman Co., Ltd.｜reversal 4980 → 約定 4980・終値 4970（-0.20%）
- 約定 8233 Takashimaya Company, Limited｜reversal 1977.5 → 約定 1977.5・終値 1987（+0.48%）
- 約定 6080 M&A Capital Partners Co. Ltd.｜reversal 4285 → 約定 4285・終値 4270（-0.35%）
- 約定 3349 COSMOS Pharmaceutical Corporation｜reversal 5785 → 約定 5785・終値 5711（-1.28%）
- 約定 2433 Hakuhodo Dy Holdings Incorporated｜reversal 1253.5 → 約定 1253.5・終値 1270.5（+1.36%）
- 約定 7381 CCI Group, Inc.｜reversal 897 → 約定 897・終値 897（+0.00%）
- 約定 8304 Aozora Bank, Ltd.｜reversal 2762.5 → 約定 2762.5・終値 2751（-0.42%）
- 約定 8544 Keiyo Bank, Ltd.｜reversal 1902 → 約定 1895・終値 1869（-1.37%）
- 約定 7337 Hirogin Holdings, Inc.｜reversal 1975.5 → 約定 1975.5・終値 1977（+0.08%）
- 約定 8358 Suruga Bank Ltd.｜reversal 2332 → 約定 2332・終値 2307（-1.07%）
- 約定 8600 TOMONY Holdings, Inc.｜reversal 851 → 約定 850・終値 837（-1.53%）
- 約定 7173 Tokyo Kiraboshi Financial Group, Inc.｜reversal 1196.5 → 約定 1196.5・終値 1191.5（-0.42%）
- 約定 8698 Monex Group, Inc.｜reversal 548 → 約定 548・終値 544（-0.73%）
- 約定 9434 ソフトバンク｜momentum 249.3 → 約定 250・終値 251.4（+0.56%）
- 約定 1961 三機工業｜momentum 2823 → 約定 2823・終値 2900（+2.73%）
- 約定 4658 日本空調サービス｜momentum 1716 → 約定 1725・終値 1724（-0.06%）
- 約定 6988 日東電工｜oshime 3643 → 約定 3643・終値 3612（-0.85%）
- 約定 2802 味の素｜reversal 4337 → 約定 4337・終値 4287（-1.15%）
- 約定 9432 NTT｜reversal 179 → 約定 178・終値 179.6（+0.90%）
- 約定 6146 ディスコ｜reversal 47590 → 約定 47000・終値 46310（-1.47%）
- 約定 6723 ルネサスエレクトロニクス｜reversal 2558.5 → 約定 2458.5・終値 2505（+1.89%）
- 約定 7013 IHI｜momentum 2697 → 約定 2697・終値 2757.5（+2.24%）
- 約定 7832 バンダイナムコホールディングス｜momentum 7276 → 約定 7290・終値 7338（+0.66%）
- 約定 9983 ファーストリテイリング｜momentum 77780 → 約定 77990・終値 77250（-0.95%）
- 約定 9202 ANAホールディングス｜momentum 3519 → 約定 3542・終値 3589（+1.33%）
- 約定 9201 日本航空｜momentum 3706 → 約定 3712・終値 3751（+1.05%）
- 約定 8952 ジャパンリアルエステイト投資法人｜momentum 111700 → 約定 111700・終値 112700（+0.90%）
- 約定 8766 東京海上ホールディングス｜momentum 573.4 → 約定 574.8・終値 580（+0.90%）
- 約定 5401 日本製鉄｜reversal 684.2 → 約定 684.2・終値 695（+1.58%）
- 約定 5367 Nikkato Corporation｜reversal 1096 → 約定 1081・終値 1075（-0.56%）
- 約定 8795 T&Dホールディングス｜reversal 4690 → 約定 4690・終値 4689（-0.02%）
- 約定 2914 日本たばこ産業｜reversal 6001 → 約定 6001・終値 5928（-1.22%）
- 約定 4478 freee K.K.｜reversal 2966 → 約定 2870・終値 2772（-3.41%）
- 約定 4689 LINEヤフー｜reversal 534.9 → 約定 534.9・終値 535.1（+0.04%）
- 約定 3197 すかいらーくホールディングス｜momentum 3748 → 約定 3770・終値 3799（+0.77%）
- 約定 2809 キユーピー｜momentum 4704 → 約定 4704・終値 4740（+0.77%）
- 約定 8252 Marui Group Co., Ltd.｜momentum 2892.5 → 約定 2910・終値 2925.5（+0.53%）
- 約定 2229 カルビー｜momentum 3396 → 約定 3401・終値 3419（+0.53%）
- 約定 2587 サントリー食品インターナショナル｜momentum 5177 → 約定 5212・終値 5186（-0.50%）
- 約定 2670 エービーシー・マート｜momentum 3272 → 約定 3272・終値 3232（-1.22%）
- 約定 9021 西日本旅客鉄道｜momentum 3255 → 約定 3274・終値 3316（+1.28%）
- 約定 2810 ハウス食品グループ本社｜momentum 4773 → 約定 4773・終値 4788（+0.31%）
- 約定 4912 ライオン｜momentum 2379.5 → 約定 2379.5・終値 2378.5（-0.04%）
- 約定 3050 DCMホールディングス｜reversal 1577 → 約定 1571・終値 1575（+0.25%）
- 約定 8218 コメリ｜reversal 3900 → 約定 3900・終値 3870（-0.77%）
- 約定 8194 ライフコーポレーション｜reversal 2704 → 約定 2704・終値 2704（+0.00%）
- 約定 5411 JFEホールディングス｜momentum 1835.5 → 約定 1850・終値 1864.5（+0.78%）
- 約定 1945 Tokyo Energy & Systems Inc.｜momentum 2031 → 約定 2031・終値 2055（+1.18%）
- 約定 8803 Heiwa Real Estate Co., Ltd.｜momentum 2365 → 約定 2370・終値 2393（+0.97%）
- 約定 2429 WORLD HOLDINGS CO.,LTD｜momentum 3060 → 約定 3060・終値 3040（-0.65%）
- 約定 6371 Tsubakimoto Chain Co.｜momentum 2664 → 約定 2670・終値 2692（+0.82%）
- 約定 6473 JTEKT Corporation｜momentum 2203 → 約定 2219.5・終値 2235（+0.70%）
- 約定 3569 Seiren Co.,Ltd.｜momentum 3575 → 約定 3575・終値 3560（-0.42%）
- 約定 7716 Nakanishi Inc.｜momentum 1644.5 → 約定 1650・終値 1645（-0.30%）
- 約定 1417 MIRAIT ONE Corporation｜momentum 3611 → 約定 3621・終値 3647（+0.72%）
- 約定 1820 Nishimatsu Construction Co., Ltd.｜momentum 6016 → 約定 6049・終値 6124（+1.24%）
- 約定 1925 Daiwa House Industry Co., Ltd.｜momentum 2299 → 約定 2301・終値 2345.5（+1.93%）
- 約定 1928 積水ハウス｜momentum 3211 → 約定 3212・終値 3231（+0.59%）
- 約定 7988 Nifco Inc.｜momentum 2572 → 約定 2585・終値 2579.5（-0.21%）
- 約定 3231 Nomura Real Estate Holdings, Inc.｜momentum 896.9 → 約定 904.8・終値 916.6（+1.30%）
- 約定 8253 Credit Saison Co., Ltd.｜momentum 4811 → 約定 4839・終値 4883（+0.91%）
- 約定 4972 Soken Chemical & Engineering Co., Ltd.｜oshime 5760 → 約定 5760・終値 5730（-0.52%）
- 約定 7695 Reform Technology, Inc.｜changepoint 882 → 約定 882・終値 896（+1.59%）
- 約定 4180 Ａｐｐｉｅｒ｜changepoint 1394 → 約定 1388・終値 1398（+0.72%）
- 約定 6136 OSG CORP｜changepoint 3445 → 約定 3425・終値 3397（-0.82%）
- 約定 218A Liberaware Co., Ltd.｜changepoint 766 → 約定 766・終値 804（+4.96%）
- 約定 546A Miraini Holdings Co., Ltd.｜changepoint 2202 → 約定 2202・終値 2179（-1.04%）
- 不約定: 7047 150A 3116 3291 9024 3994 4307 7267 7203 1605 8113 9042 3088 4406 9344 3864 153A 6730 1762 4418 6196 3932
## 模擬テンプレ
```
# base_day 2026-12-22 ／ 提案59件
# 使い方: 参戦する0〜3銘柄の行だけをコピーし、｜の後ろに参戦理由を書いてポジション株PJへ送る。
# 選ばなかった行は送らなくてよい（全行に理由を書く必要はない）。見送りは末尾の1行で足りる。
# 特定銘柄を理由つきで見送る場合のみ『模擬 見送り {code} ｜{理由}』を送る。
模擬 6570 kenmo_momentum 逆指値3595 SL3374.6 単元100 ｜
模擬 656A kenmo_momentum 逆指値1299 SL1220.1 単元100 ｜
模擬 4286 kenmo_momentum 逆指値2046 SL1922.3 単元100 ｜
模擬 7318 kenmo_momentum 逆指値912 SL856.3 単元100 ｜
模擬 9211 kenmo_momentum 逆指値1187 SL1114.8 単元100 ｜
模擬 5892 kenmo_momentum 逆指値2216 SL2082.1 単元100 ｜
模擬 558A kenmo_momentum 逆指値6950 SL6523.6 単元100 ｜
模擬 3116 choruko_reversal 指値2151 SL2037.5 単元100 ｜
模擬 9536 choruko_reversal 指値2713 SL2625 単元100 ｜
模擬 9024 choruko_reversal 指値3594 SL3280 単元100 ｜
模擬 3880 choruko_reversal 指値989 SL961 単元100 ｜
模擬 8966 choruko_reversal 指値122400 SL118300 単元1 ｜
模擬 2433 choruko_reversal 指値1270.5 SL1223 単元100 ｜
模擬 4506 choruko_reversal 指値1838 SL1755 単元100 ｜
模擬 7747 stf_kakuhen 逆指値4201 SL3948 単元100 ｜
模擬 1961 ai_momentum 逆指値2906 SL2730.7 単元100 ｜
模擬 6505 ai_momentum 逆指値3295 SL3092.6 単元100 ｜
模擬 1982 ai_momentum 逆指値3575 SL3355.8 単元100 ｜
模擬 5411 sr_momentum 逆指値1867.5 SL1755 単元100 ｜
模擬 7267 sr_momentum 逆指値1934 SL1817.5 単元100 ｜
模擬 4502 sr_momentum 逆指値6994 SL6573.4 単元100 ｜
模擬 7832 sr_momentum 逆指値7344 SL6902.4 単元100 ｜
模擬 4568 sr_momentum 逆指値3010 SL2828.5 単元100 ｜
模擬 8802 sr_momentum 逆指値4349 SL4087.1 単元100 ｜
模擬 8801 sr_momentum 逆指値1625 SL1527 単元100 ｜
模擬 8766 sr_momentum 逆指値582.1 SL547.1 単元100 ｜
模擬 5401 sr_reversal 指値695 SL664 単元100 ｜
模擬 3382 sr_reversal 指値2223 SL2149.5 単元100 ｜
模擬 9861 dm_momentum 逆指値4989 SL4688.7 単元100 ｜
模擬 3028 dm_momentum 逆指値2676 SL2514.5 単元100 ｜
模擬 2809 dm_momentum 逆指値4746 SL4460.3 単元100 ｜
模擬 1878 dm_momentum 逆指値3462 SL3253.3 単元100 ｜
模擬 2229 dm_momentum 逆指値3423 SL3216.7 単元100 ｜
模擬 2801 dm_momentum 逆指値1789 SL1681.2 単元100 ｜
模擬 9532 dm_momentum 逆指値6152 SL5781.9 単元100 ｜
模擬 9021 dm_momentum 逆指値3317 SL3117 単元100 ｜
模擬 2810 dm_momentum 逆指値4805 SL4515.8 単元100 ｜
模擬 4927 dm_reversal 指値1412.5 SL1395 単元100 ｜
模擬 9936 dm_reversal 指値2910 SL2878 単元100 ｜
模擬 4704 an_momentum 逆指値8141 SL7651.6 単元100 ｜
模擬 2678 granville_tenkan 逆指値1270 SL1192.9 単元100 ｜
模擬 6013 granville_tenkan 逆指値3510 SL3294.7 単元100 ｜
模擬 4023 granville_tenkan 逆指値4280 SL4018.5 単元100 ｜
模擬 9302 granville_tenkan 逆指値3248 SL3052.2 単元100 ｜
模擬 5013 granville_tenkan 逆指値3210 SL3012.7 単元100 ｜
模擬 7239 granville_tenkan 逆指値2439 SL2291.7 単元100 ｜
模擬 2267 granville_tenkan 逆指値2772 SL2605.2 単元100 ｜
模擬 9344 granville_oshime 指値1475 SL1468.3 単元100 ｜
模擬 2805 granville_oshime 逆指値7240 SL6800 単元100 ｜
模擬 3661 granville_oshime 指値956 SL938.8 単元100 ｜
模擬 338A granville_oshime 指値3850 SL3834.3 単元100 ｜
模擬 8179 granville_oshime 指値1699 SL1690.9 単元100 ｜
模擬 7504 granville_oshime 指値5740 SL5714.8 単元100 ｜
模擬 8255 granville_oshime 逆指値1402 SL1376 単元100 ｜
模擬 6184 granville_rebound 指値559 SL534 単元100 ｜
模擬 3843 granville_rebound 指値1864 SL1760 単元100 ｜
模擬 7695 変化点🔔🔔 指値896 SL840 単元100 🔒 ｜
模擬 4180 変化点🔔 指値1398 SL1222 単元100 🔒 ｜
模擬 339A 変化点🔔 指値710 SL671 単元100 🔒 ｜
模擬 見送り ｜
```
## PASS内訳
- PASS 93件 = 提案 59件（✅即時可44／⏳待機・確認足待ち3／⏸位置不適12／⏸トラップ疑い0） + 常駐観測（提案なし）4件 + 除外 30件（型不一致10（うち十字線0）/材料後出し6/鮮度切れ14/その他0）
- 除外 212A FIT EASY Inc.｜⛔提案なし(材料後出し)
- 除外 4441 Tobila Systems, Inc.｜⛔提案なし(材料後出し)
- 除外 4324 Dentsu Group Inc.｜⛔提案なし(材料後出し)
- 除外 9202 ANAホールディングス｜⛔提案なし(材料後出し)
- 除外 3091 ブロンコビリー｜⛔型不一致(既に支持帯以下)
- 除外 3397 トリドールホールディングス｜⛔型不一致(既に支持帯以下)
- 除外 417A BLUE ZONES HOLDINGS CO. LTD.｜⛔型不一致(既に支持帯以下)
- 除外 8227 しまむら｜⛔型不一致(既に支持帯以下)
- 除外 3563 FOOD & LIFE COMPANIES｜⛔提案なし(材料後出し)
- 除外 9887 松屋フーズホールディングス｜⛔型不一致(既に支持帯以下)
- 除外 3088 マツキヨココカラ＆カンパニー｜⛔型不一致(既に支持帯以下)
- 除外 9828 Genki Global Dining Concepts Corp｜⛔提案なし(材料後出し)
- 除外 8410 Seven Bank, Ltd.｜⛔型不一致(既に支持帯以下)
- 除外 6238 FURYU CORP.｜⛔型不一致(既に支持帯以下)
- 除外 8200 Ringer Hut Co., Ltd.｜⛔型不一致(既に支持帯以下)
- 除外 436A CyberSolutions, Inc.｜⛔型不一致(既に支持帯以下)
- 鮮度切れ（コード(nom_age)）: 7261(12) 3291(11) 319A(11) 6367(11) 4307(11) 3087(11) 2702(19) 4587(11) 1925(11) 2432(13) 8425(18) 3765(14) 6638(20) 3077(13)
- 常駐観測（提案なし）: 7201 8267 3289 4519
## 5手法銘柄
- 3374 Naigai Tec Corporation｜kenmo_momentum/changepoint🔔｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値1,918｜💰19.2万円｜—｜⚠日程不明 📐進捗 上振れ 59.0%
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値1,192｜💰11.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 63.9%
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値3,075｜💰30.8万円｜—｜⚠日程不明 📐進捗 上振れ 67.5%
- 6570 Kyowa Corporation Co. Ltd.｜granville_rebound/kenmo_momentum｜🚀確変｜🟢値頃｜PASS｜終値3,580｜💰35.8万円｜逆指値3595（上限3630.9） SL3374.6・乖離+0.4%｜✅即時可｜⚠日程不明 📐進捗 上振れ 28.1%
  > 📌【業態】アミューズメント施設運営やゲーム機器の販売。業界、高シェア。長野から全国展開。
  > 📌【いま】終値3,580円・直近5日-1.38%（材料未確認）
  > 📌【調子】🚀確変（13/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER10.91倍・PEG0.122・52週64.0% ／ 💰単元35.8万円
  > 📌【戦略】当日高値超えの逆指値3595円で順張り参戦を検討。上限3630.9円・SL3374.6円目安
- 7480 Suzuden Corporation｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,745｜💰37.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6862 Minato Holdings Inc.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜終値3,090｜💰30.9万円｜—｜⚠日程不明 📐進捗 上振れ 33.9%
- 4238 Miraial Co., Ltd.｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値1,947｜💰19.5万円｜—｜⚠日程不明 📐進捗 遅れ -30.2%
- 5027 AnyMind Group Inc.｜granville_rebound/kenmo_momentum/changepoint/changepoint🔔｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値636｜💰6.4万円｜—｜⚠日程不明 📐進捗 上振れ 11.2%
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,855｜💰38.5万円｜—｜⚠日程不明
- 4434 Serverworks Co., Ltd.｜kenmo_momentum/granville_oshime/kenmo_newhigh｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,350｜💰33.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残14営業日)
- 3475 Good Com Asset Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,050｜💰10.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,498｜💰15.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⏰決算 12/25(残3営業日)
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum/changepoint🔔｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,239｜💰12.4万円｜—｜⚠日程不明 📐進捗 上振れ 44.7%
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値3,640｜💰36.4万円｜—｜📋カルテ窓 01/14(残14営業日)
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,228｜💰22.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残14営業日) 📐進捗 上振れ 34.3%
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,090｜💰30.9万円｜—｜⚠日程不明 📐進捗 上振れ 85.9%
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,653｜💰16.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 37.3%
- 656A Allganize Holdings,Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜PASS｜終値1,282｜💰12.8万円｜逆指値1299（上限1312） SL1220.1・乖離+1.3%｜✅即時可｜⚠日程不明
  > 📌【業態】法人向けオールインワン生成AI・LLMソリューションの開発・提供を手掛ける。
  > 📌【いま】終値1,282円・直近5日+23.03%・📌グループ経営体制の強化に関するお知らせ
  > 📌【調子】🔥絶好調（10/13）
  > 📌【水準】⚪妥当（4.0/7）— PER26.65倍・PEG0.204・52週68.8% ／ 💰単元12.8万円
  > 📌【戦略】当日高値超えの逆指値1299円で順張り参戦を検討。上限1312円・SL1220.1円目安
- 212A FIT EASY Inc.｜kenmo_momentum/stf_kakuhen｜🔥絶好調｜⚪妥当｜PASS｜終値3,575｜💰35.8万円｜⛔提案なし(材料後出し)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
  > 📌【業態】サービス業（フィットネスクラブ・アミューズメント・スポーツ関連）
  > 📌【いま】終値3,575円・直近5日+19.53%・📌代表取締役の異動（追加）に関するお知らせ
  > 📌【調子】🔥絶好調（10/13）
  > 📌【水準】⚪妥当（3.0/7）— PER16.67倍・PEG0.364・52週99.7% ／ 💰単元35.8万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 4286 CL Holdings Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜PASS｜終値2,037｜💰20.4万円｜逆指値2046（上限2066.5） SL1922.3・乖離+0.4%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】販促グッズ企画など、マーケティング活動を支援。食品、飲料、流通向けが主体。
  > 📌【いま】終値2,037円・直近5日+2.36%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— 税引前代替
  > 📌【水準】⚪妥当（3.0/7）— PER14.59倍・PEG0.216・52週97.0% ／ 💰単元20.4万円
  > 📌【戦略】当日高値超えの逆指値2046円で順張り参戦を検討。上限2066.5円・SL1922.3円目安
- 147A SORACOM,INC.｜kenmo_momentum/granville_tenkan｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値1,114｜💰11.1万円｜—｜⚠日程不明 📐進捗 上振れ 17.7%
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値522｜💰5.2万円｜—｜⚠日程不明 📐進捗 遅れ -80.0%
- 7318 SERENDIP HOLDINGS Co. Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜PASS｜終値900｜💰9.0万円｜逆指値912（上限921.1） SL856.3・乖離+1.3%｜⏸位置不適(52週 9.5%)｜⚠日程不明
  > 📌【業態】中小企業をM&Aによる事業承継や再生コンサル。傘下の車部品、FA機の比重大。
  > 📌【いま】終値900円・直近5日+3.33%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）
  > 📌【水準】💎割安（7.0/7）— PER7.69倍・PEG0.211・52週9.5% ／ 💰単元9.0万円
  > 📌【戦略】当日高値超えの逆指値912円で順張り参戦を検討。上限921.1円・SL856.3円目安
- 9211 f-code Inc.｜kenmo_momentum/changepoint/changepoint🔔｜🔥絶好調｜💎割安｜PASS｜終値1,180｜💰11.8万円｜逆指値1187（上限1198.9） SL1114.8・乖離+0.6%｜⏸位置不適(52週 27.6%)｜⚠日程不明
  > 📌【業態】DX戦略設計・実行支援や顧客獲得のためのマーケティング支援。M&Aで拡大。
  > 📌【いま】終値1,180円・直近5日+12.06%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— ⚠減速
  > 📌【水準】💎割安（7.0/7）— PER7.63倍・PEG0.182・52週27.6% ／ 💰単元11.8万円
  > 📌【戦略】当日高値超えの逆指値1187円で順張り参戦を検討。上限1198.9円・SL1114.8円目安
- 286A EUCALIA Inc.｜changepoint/changepoint🔔/kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値777｜💰7.8万円｜—｜⚠日程不明 📐進捗 遅れ -62.7%
- 6071 IBJ, Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値922｜💰9.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4377 Ｇ－ワンキャリア｜stf_kakuhen/granville_oshime/kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,672｜💰26.7万円｜—｜⚠日程不明 📐進捗 上振れ 15.9%
- 146A Columbia Works Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値3,205｜💰32.0万円｜—｜⚠日程不明 📐進捗 遅れ -32.2%
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,816｜💰18.2万円｜—｜⚠日程不明
- 4771 F&M Co., Ltd.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,410｜💰34.1万円｜—｜⚠日程不明 📐進捗 上振れ 68.0%
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値591｜💰5.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 1435 robot home Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値181｜💰1.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 24.8%
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値840｜💰8.4万円｜—｜⚠日程不明
- 5892 yutori,Inc.｜kenmo_momentum｜⚡好調｜💎割安｜PASS｜終値2,194｜💰21.9万円｜逆指値2216（上限2238.2） SL2082.1・乖離+1.0%｜⏸位置不適(52週 25.2%)｜⚠日程不明 📐進捗 上振れ 46.3%
  > 📌【業態】若者向け衣料品や雑貨などブランドの企画・卸売。EC販売が主軸。ZOZO傘下。
  > 📌【いま】終値2,194円・直近5日+9.70%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠進捗遅れ
  > 📌【水準】💎割安（6.0/7）— PER15.08倍・PEG0.502・52週25.2% ／ 💰単元21.9万円
  > 📌【戦略】当日高値超えの逆指値2216円で順張り参戦を検討。上限2238.2円・SL2082.1円目安
- 4058 Toyokumo, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,100｜💰21.0万円｜—｜⚠日程不明 📐進捗 上振れ 16.9%
- 6387 SAMCO, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値6,860｜💰68.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 558A SQUEEZE Inc.｜kenmo_momentum｜⚡好調｜🟡やや割高｜PASS｜終値6,890｜💰68.9万円｜逆指値6950（上限7019.5） SL6523.6・乖離+0.9%｜✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（42,640円）
  > 📌【業態】自社ホテル運営や、システム開発・提供、宿泊施設の企画・開発などを手掛ける。
  > 📌【いま】終値6,890円・直近5日+2.23%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】🟡やや割高（2.8/7）— PER44.25倍・PEG1.338・52週91.8% ／ 💰単元68.9万円
  > 📌【戦略】当日高値超えの逆指値6950円で順張り参戦を検討。上限7019.5円・SL6523.6円目安／⚠1単元リスク42,640円（枠超過）
- 7678 ASAKUMA CO.,LTD.｜granville_oshime/kenmo_momentum/kenmo_newhigh｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値4,560｜💰45.6万円｜—｜⚠日程不明 📐進捗 遅れ -19.9%
- 3496 AZOOM CO.,LTD｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値3,825｜💰38.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,334｜💰13.3万円｜—｜⚠日程不明 📐進捗 遅れ -48.1%
- 8151 TOYO Corporation｜kenmo_momentum/changepoint/changepoint🔔🔔｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,952｜💰19.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4477 BASE, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値316｜💰3.2万円｜—｜⚠日程不明
- 7047 PORT INC.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,286｜💰12.9万円｜—｜⚠日程不明 📐進捗 遅れ -47.3% ⚡材料後出し
- 9560 PROGRIT, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,008｜💰10.1万円｜—｜📋カルテ窓 01/14(残14営業日)
- 4441 Tobila Systems, Inc.｜kenmo_momentum/changepoint🔔🔔/changepoint｜⚡好調｜⚪妥当｜PASS｜終値1,522｜💰15.2万円｜⛔提案なし(材料後出し)｜⚠日程不明 ⚡材料後出し
  > 📌【業態】スマホや固定電話向けの迷惑情報フィルタリングサービス。IoTデバイスにプラットホーム提供。
  > 📌【いま】終値1,522円・直近5日+0.93%・📌法人向け詐欺メール・SMS訓練サービス「サギトレ」をアップデート SCS評価制度に向けた新教材など、5項目を追加・拡充
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】⚪妥当（3.0/7）— PER21.56倍・PEG1.242・52週72.8% ／ 💰単元15.2万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 5136 tripla Co.,Ltd.｜changepoint🔔/kenmo_momentum/granville_oshime/changepoint🔔🔔/changepoint/stf_kakuhen/kenmo_newhigh｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,810｜💰28.1万円｜—｜⚠日程不明
- 3798 ULS Group Incorporated｜kenmo_momentum/granville_tenkan｜✅順調｜💎割安｜FAIL_INSEN｜終値528｜💰5.3万円｜—｜⚠日程不明 📐進捗 遅れ -12.6%
- 4743 ITFOR Inc.｜kenmo_momentum/changepoint🔔/changepoint｜✅順調｜💎割安｜FAIL_INSEN｜終値1,590｜💰15.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.4%
- 277A WAO Holdings Inc.｜kenmo_momentum｜✅順調｜🟢値頃｜FAIL_UWAHIGE｜終値1,679｜💰16.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残14営業日) ⚡材料後出し
- 4259 ExaWizards Inc.｜kenmo_momentum｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値552｜💰5.5万円｜—｜⚠日程不明
- 618A KOMPEITO Inc.｜kenmo_momentum｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値1,731｜💰17.3万円｜—｜📋カルテ窓 01/14(残14営業日)
- 3560 ほぼ日｜kenmo_newhigh｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜終値6,490｜💰64.9万円｜—｜📋カルテ窓 01/13(残13営業日)
- 150A JSH Co.,Ltd.｜granville_rebound/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値873｜💰8.7万円｜—｜⚠日程不明
- 1960 Sanyo Engineering & Construction Inc.｜kenmo_newhigh｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,018｜💰20.2万円｜—｜⚠日程不明 📐進捗 上振れ 62.5%
- 4175 ＣＯＬＹ｜kenmo_newhigh｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値2,978｜💰29.8万円｜—｜⚠日程不明
- 7685 BuySell Technologies Co., Ltd.｜choruko_reversal｜🚀確変｜💎割安｜FAIL_INSEN｜終値2,030｜💰20.3万円｜—｜⚠日程不明
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値741｜💰7.4万円｜—｜⚠日程不明
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値5,990｜💰59.9万円｜—｜📋カルテ窓 01/14(残14営業日)
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,690｜💰16.9万円｜—｜⚠日程不明 📐進捗 上振れ 12.4%
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値2,542｜💰25.4万円｜—｜
- 4188 三菱ケミカルグループ｜sr_universe/choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,061.5｜💰10.6万円｜—｜⚠日程不明 📐進捗 遅れ -55.9%
- 7261 Mazda Motor Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜終値1,040｜💰10.4万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明
  > 📌【業態】自動車メーカー中堅。輸出比率高い。独自技術に特徴。トヨタと資本提携。
  > 📌【いま】終値1,040円・直近5日+0.39%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— 🔼加速
  > 📌【水準】💎割安（7.0/7）— PER7.29倍・PEG0.341・52週16.4% ／ 💰単元10.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,300｜💰23.0万円｜—｜⚠日程不明
- 7550 ゼンショーホールディングス｜dm_momentum/choruko_reversal/dm_reversal｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値11,855｜💰118.5万円｜—｜⚠日程不明 🏠内需 🍜外食 ⚡材料後出し
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,996｜💰20.0万円｜—｜⚠日程不明
- 7956 Pigeon Corporation｜choruko_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値2,207.5｜💰22.1万円｜—｜⚠日程不明 📐進捗 上振れ 19.4%
- 3116 Toyota Boshoku Corp.｜choruko_reversal/sr_universe/sr_momentum｜⚡好調｜💎割安｜PASS｜終値2,151｜💰21.5万円｜指値2151（終値指値） SL2037.5｜✅即時可｜⚠日程不明 📐進捗 遅れ -36.8%
  > 📌【業態】トヨタ系。アラコ、タカニチと合併。自動車シートとエアフィルターで国内首位。
  > 📌【いま】終値2,151円・直近5日+2.60%（材料未確認）
  > 📌【調子】⚡好調（6/13）— ⚠進捗遅れ
  > 📌【水準】💎割安（7.0/7）— PER7.54倍・PEG0.357・52週13.9% ／ 💰単元21.5万円
  > 📌【戦略】当日終値2151円の指値で反転を取りにいく。SL2037.5円（直近5日安値）
- 4887 SAWAI GROUP HOLDINGS Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,566｜💰15.7万円｜—｜⚠日程不明 📐進捗 遅れ -57.3%
- 7545 Nishimatsuya Chain Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,761｜💰17.6万円｜—｜⏰決算 12/25(残3営業日) 📐進捗 遅れ -10.2%
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,715｜💰27.1万円｜—｜⚠日程不明 📐進捗 上振れ 14.5%
- 2782 Seria Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,525｜💰35.2万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 20.0%
- 9069 SENKO Group Holdings Co.Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,122｜💰21.2万円｜—｜⚠日程不明
- 9621 CTI Engineering Co., Ltd.｜granville_oshime/choruko_reversal/granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,200｜💰32.0万円｜—｜⚠日程不明
- 4784 GMO internet,Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値330｜💰3.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 16.8%
- 7564 Workman Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,970｜💰49.7万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 21.4%
- 9536 SAIBU GAS HOLDINGS CO. LTD.｜choruko_reversal｜⚡好調｜⚪妥当｜PASS｜終値2,713｜💰27.1万円｜指値2713（終値指値） SL2625｜✅即時可｜⚠日程不明
  > 📌【業態】都市ガス大手。福岡が基盤。家庭用燃料電池販売、太陽光発電、不動産も。
  > 📌【いま】終値2,713円・直近5日-0.84%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER9.77倍・PEG0.508・52週75.2% ／ 💰単元27.1万円
  > 📌【戦略】当日終値2713円の指値で反転を取りにいく。SL2625円（直近5日安値）
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値7,913｜💰79.1万円｜—｜⚠日程不明
- 8022 Mizuno Corporation｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,825｜💰38.2万円｜—｜⚠日程不明
- 8233 Takashimaya Company, Limited｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,987｜💰19.9万円｜—｜⏰決算 12/25(残3営業日)
- 6877 Obara Group Incorporated｜choruko_reversal｜⚡好調｜⏸判定不能（時価総額不整合）｜FAIL_INSEN｜終値6,390｜💰63.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8923 Tosei Corporation｜granville_oshime/choruko_reversal｜✅順調｜💎割安｜FAIL_INSEN｜終値1,662｜💰16.6万円｜—｜📋カルテ窓 01/13(残13営業日)
- 3291 Iida Group Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜PASS｜終値1,917.5｜💰19.2万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明 📐進捗 上振れ 15.2%
  > 📌【業態】低価格の戸建分譲住宅など手掛ける6社が経営統合。全国シェア3割。マンションも。
  > 📌【いま】終値1,917.5円・直近5日+0.50%（材料未確認）
  > 📌【調子】✅順調（4/13）— 税引前代替
  > 📌【水準】🟢値頃（5.6/7）— PER8.09倍・PEG1.310・52週7.0% ／ 💰単元19.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 4272 Nippon Kayaku Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,871｜💰18.7万円｜—｜⚠日程不明 📐進捗 上振れ 13.1% ⚡材料後出し
- 3279 Activia Properties, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値130,700｜💰13.1万円｜—｜📋カルテ窓 01/18(残16営業日)
- 6080 M&A Capital Partners Co. Ltd.｜granville_oshime/choruko_reversal/changepoint🔔/changepoint｜✅順調｜⚪妥当｜FAIL_INSEN｜終値4,270｜💰42.7万円｜—｜⚠日程不明
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値3,605｜💰36.0万円｜—｜⚠日程不明 📐進捗 上振れ 12.4%
- 9024 Seibu Holdings, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜PASS｜終値3,594｜💰35.9万円｜指値3594（終値指値） SL3280｜✅即時可｜⚠日程不明 📐進捗 上振れ 36.3% ⚠1単元でリスク枠超過（31,400円）
  > 📌【業態】東京・埼玉地盤の鉄道とプリンスホテルが主軸。都内の大型開発で不動産活発。
  > 📌【いま】終値3,594円・直近5日-2.52%（材料未確認）
  > 📌【調子】✅順調（4/13）— 🔼進捗先行
  > 📌【水準】🔴過熱（1.4/7）— PER35.17倍・PEG7.395・52週46.2% ／ 💰単元35.9万円
  > 📌【戦略】当日終値3594円の指値で反転を取りにいく。SL3280円（直近5日安値）／⚠1単元リスク31,400円（枠超過）
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_UWAHIGE｜終値1,364｜💰13.6万円｜—｜📋カルテ窓 01/12(残12営業日)
- 6412 Heiwa Holdings Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,947｜💰19.5万円｜—｜⚠日程不明 📐進捗 遅れ -30.0%
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,711｜💰57.1万円｜—｜📋カルテ窓 01/12(残12営業日)
- 3097 The Monogatari Corporation｜granville_oshime/choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,240｜💰52.4万円｜—｜⚠日程不明
- 4776 Cybozu, Inc.｜choruko_reversal/granville_rebound｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値2,460｜💰24.6万円｜—｜⚠日程不明 📐進捗 上振れ 15.0% ⚡材料後出し
- 3099 三越伊勢丹ホールディングス｜dm_reversal/choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値1,631.5｜💰16.3万円｜—｜⚠日程不明 📐進捗 上振れ 12.6%
- 3880 Daio Paper Corporation｜choruko_reversal｜🔻悪化｜⚪妥当｜PASS｜終値989｜💰9.9万円｜指値989（終値指値） SL961｜✅即時可｜⚠日程不明 📐進捗 上振れ 41.6% ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】総合製紙大手。家庭用で首位級。新聞用、板紙に強み。北越コーポの持分会社。
  > 📌【いま】終値989円・直近5日-2.75%（材料未確認）
  > 📌【調子】🔻悪化（2/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（3.0/7）— PER12.71倍・PEG—・52週27.4% ／ 💰単元9.9万円
  > 📌【戦略】当日終値989円の指値で反転を取りにいく。SL961円（直近5日安値）
- 4527 Rohto Pharmaceutical Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値2,526｜💰25.3万円｜—｜⚠日程不明
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜PASS｜終値122,400｜💰12.2万円｜指値122400（終値指値） SL118300｜✅即時可｜📋カルテ窓 01/18(残16営業日)
  > 📌【業態】東京都区内の中規模オフィスビルや住宅などに投資。運用:平和不動産系。
  > 📌【いま】終値122,400円・直近5日+2.17%（材料未確認）
  > 📌【調子】➖横ばい（2/13）
  > 📌【水準】🟡やや割高（2.8/7）— PER28.23倍・PEG10.829・52週17.4% ／ 💰単元12.2万円
  > 📌【戦略】当日終値122400円の指値で反転を取りにいく。SL118300円（直近5日安値）
- 9627 Ain Holdings Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値5,960｜💰59.6万円｜—｜⚠日程不明
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値2,790.5｜💰27.9万円｜—｜⚠日程不明 ⚡材料後出し
- 4751 CyberAgent Incorporated｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値1,252.5｜💰12.5万円｜—｜⚠日程不明
- 6463 TPR Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値1,454｜💰14.5万円｜—｜⚠日程不明
- 9843 ニトリホールディングス｜sr_momentum/dm_momentum/sr_universe/dm_reversal/sr_reversal/choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,286｜💰32.9万円｜—｜⚠日程不明
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,814｜💰28.1万円｜—｜⏰決算 12/28(残4営業日)
- 2433 Hakuhodo Dy Holdings Incorporated｜choruko_reversal/granville_rebound｜⚠減速｜🔴過熱｜PASS｜終値1,270.5｜💰12.7万円｜指値1270.5（終値指値） SL1223｜✅即時可｜⚠日程不明 📐進捗 遅れ -16.2% ⚠業績基調が下向き（⚠減速）
  > 📌【業態】広告業界2位。傘下に博報堂、大広、読売広告社。M&Aで海外展開を加速。
  > 📌【いま】終値1,270.5円・直近5日-2.53%（材料未確認）
  > 📌【調子】⚠減速（1/13）— ⚠進捗遅れ
  > 📌【水準】🔴過熱（1.4/7）— PER17.55倍・PEG8.608・52週55.1% ／ 💰単元12.7万円
  > 📌【戦略】当日終値1270.5円の指値で反転を取りにいく。SL1223円（直近5日安値）
- 3086 J.フロント リテイリング｜dm_reversal/granville_rebound/choruko_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値2,919｜💰29.2万円｜—｜⏰決算 12/25(残3営業日)
- 6460 Sega Sammy Holdings Inc.｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値3,221｜💰32.2万円｜—｜⚠日程不明 📐進捗 上振れ 12.6%
- 9008 Keio Corporation｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値731.2｜💰7.3万円｜—｜⚠日程不明
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal/granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値5,994｜💰59.9万円｜—｜⚠日程不明 📐進捗 遅れ -19.3%
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜終値1,937｜💰19.4万円｜—｜⚠日程不明 📐進捗 遅れ -18.2%
- 7337 Hirogin Holdings, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,977｜💰19.8万円｜—｜⚠日程不明
- 7381 CCI Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値897｜💰9.0万円｜—｜⚠日程不明 📐進捗 遅れ -13.8%
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,302｜💰13.0万円｜—｜⚠日程不明 📐進捗 遅れ -14.5%
- 4506 Sumitomo Pharma Co.Ltd.｜choruko_reversal｜取得不可｜💎割安｜PASS｜終値1,838｜💰18.4万円｜指値1838（終値指値） SL1755｜✅即時可｜⚠日程不明
  > 📌【業態】住友化系の医薬品準大手。精神神経、がん、再生医療の領域で開発に注力。
  > 📌【いま】終値1,838円・直近5日-1.39%（材料未確認）
  > 📌【調子】取得不可（—/13）— ⚠下期依存
  > 📌【水準】💎割安（6.0/7）— PER8.77倍・PEG—・52週31.0% ／ 💰単元18.4万円
  > 📌【戦略】当日終値1838円の指値で反転を取りにいく。SL1755円（直近5日安値）
- 5831 Shizuoka Financial Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値2,816.5｜💰28.2万円｜—｜⚠日程不明
- 8304 Aozora Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,751｜💰27.5万円｜—｜⚠日程不明 📐進捗 上振れ 11.0%
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値2,084.5｜💰20.8万円｜—｜⚠日程不明 📐進捗 上振れ 10.1%
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,248｜💰22.5万円｜—｜⚠日程不明
- 8544 Keiyo Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,869｜💰18.7万円｜—｜⚠日程不明 📐進捗 遅れ -16.0%
- 9166 GENDA Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値452｜💰4.5万円｜—｜⚠日程不明
- 8358 Suruga Bank Ltd.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,307｜💰23.1万円｜—｜⚠日程不明 📐進捗 上振れ 30.7%
- 4324 Dentsu Group Inc.｜choruko_reversal｜取得不可｜🟢値頃｜PASS｜終値3,522｜💰35.2万円｜⛔提案なし(材料後出し)｜⚠日程不明 ⚡材料後出し
  > 📌【業態】広告代理店、国内で圧倒的。事業多角化。英社買収で海外比率5割超。
  > 📌【いま】終値3,522円・直近5日+0.43%・📌連結子会社からの配当金受領に関するお知らせ
  > 📌【調子】取得不可（—/13）
  > 📌【水準】🟢値頃（5.0/7）— PER13.12倍・PEG—・52週59.9% ／ 💰単元35.2万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値837｜💰8.4万円｜—｜⚠日程不明
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値1,191.5｜💰11.9万円｜—｜⚠日程不明
- 319A Next Generation Technology Group, Inc.｜choruko_reversal｜取得不可｜🟡やや割高｜PASS｜終値20,270｜💰202.7万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 📌【業態】製造業・製造関連企業の譲受や譲受企業の経営支援などを手掛ける。
  > 📌【いま】終値20,270円・直近5日+22.77%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】🟡やや割高（2.8/7）— PER—倍・PEG—・52週70.8% ／ 💰単元202.7万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値606.6｜💰6.1万円｜—｜⚠日程不明
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可｜⏸判定不能｜FAIL_INSEN｜終値680｜💰6.8万円｜—｜⚠日程不明
- 8698 Monex Group, Inc.｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値544｜💰5.4万円｜—｜⚠日程不明
- 3131 Shinden Hightex Corp.｜granville_rebound/ai_reversal/stf_kakuhen/granville_oshime/ai_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値7,550｜💰75.5万円｜—｜⚠日程不明 📐進捗 上振れ 32.9%
- 9308 乾汽船｜stf_kakuhen/granville_oshime/changepoint🔔/changepoint｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値2,181｜💰21.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 446A Northsand, Inc.｜granville_oshime/stf_kakuhen｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,210｜💰32.1万円｜—｜⚠日程不明
- 460A Ｇ－ＢＲＡＮＵ｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,347｜💰13.5万円｜—｜⚠日程不明
- 3994 マネーフォワード｜stf_kakuhen/changepoint🔔🔔/changepoint🔔/changepoint/sr_reversal/sr_universe/granville_rebound｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値5,755｜💰57.5万円｜—｜📋カルテ窓 01/14(残14営業日)
- 5218 オハラ｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,082｜💰20.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜PASS｜終値4,200｜💰42.0万円｜逆指値4201（上限4243） SL3948・乖離+0.0%｜⏸位置不適(25MA下 -0.48%)｜⚠日程不明 📐進捗 遅れ -35.4% ⚠市場に劣後 RS20 -7.4pt
  > 📌【業態】医療用器具を製造。カテーテル治療用ガイドワイヤなど。産業用ワイヤも。海外生産。
  > 📌【いま】終値4,200円・直近5日+0.74%（材料未確認）
  > 📌【調子】⚡好調（5/13）— ⚠進捗遅れ
  > 📌【水準】🔴過熱（1.0/7）— PER29.45倍・PEG1.795・52週83.0% ／ 💰単元42.0万円
  > 📌【戦略】当日高値超えの逆指値4201円で順張り参戦を検討。上限4243円・SL3948円目安
- 9434 ソフトバンク｜ai_reversal/stf_kakuhen/sr_universe/granville_tenkan/ai_momentum/sr_momentum/dm_momentum｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値251.4｜💰2.5万円｜—｜⚠日程不明 🤖AI特需 🏢大型・指数寄与/投資通信 🧭SR ②ソフト・情報通信 🏠内需 🚃鉄道・通信・公益
## 🤖AI特需銘柄（SR・内需・アンソロのスキャン由来を含む）
- 波: 📡エネマネ・計量・❄️冷却・空調・🌐光通信・🔬基板・素材・🏢大型・指数寄与（①-S3 ai_scan 2026-12-22）・25MA 上回り率 エネマネ 100.0%・冷却 91.7%・光 90.9%・基板 81.0%
- 1961 三機工業｜ai_momentum｜🔥絶好調｜💎割安｜PASS｜終値2,900｜💰29.0万円｜逆指値2906（上限2935.1） SL2730.7・乖離+0.2%｜✅即時可｜⚠日程不明 📐進捗 上振れ 39.8% 🤖AI特需 ❄️冷却・空調/下流
  > 📌【業態】三井系。設備工事大手。プラントなど総合エンジニアリング。搬送、環境関連に強み。
  > 📌【いま】終値2,900円・直近5日+11.45%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— 🔼進捗先行
  > 📌【水準】💎割安（6.0/7）— PER13.65倍・PEG0.518・52週72.9% ／ 💰単元29.0万円
  > 📌【戦略】当日高値超えの逆指値2906円で順張り参戦を検討。上限2935.1円・SL2730.7円目安
- 1969 Takasago Thermal Engineering Co., Ltd.｜granville_tenkan/ai_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値4,978｜💰49.8万円｜—｜⚠日程不明 📐進捗 遅れ -20.4%
- 4063 信越化学工業｜ai_momentum/ai_reversal/sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,540｜💰55.4万円｜—｜⚠日程不明
- 1980 ダイダン｜ai_momentum｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値4,000｜💰40.0万円｜—｜⚠日程不明 📐進捗 上振れ 52.8% 🤖AI特需 ❄️冷却・空調/下流
- 6505 東洋電機製造｜ai_momentum｜⚡好調｜⚪妥当｜PASS｜終値3,285｜💰32.9万円｜逆指値3295（上限3327.9） SL3092.6・乖離+0.3%｜✅即時可｜📋カルテ窓 01/13(残13営業日) 🤖AI特需 📡エネマネ・計量/下流
  > 📌【業態】駆動装置など鉄道車両用電機品の大手。モーター、インバータで自動車開発支援も。
  > 📌【いま】終値3,285円・直近5日+2.50%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】⚪妥当（4.0/7）— PER10.19倍・PEG0.747・52週99.7% ／ 💰単元32.9万円
  > 📌【戦略】当日高値超えの逆指値3295円で順張り参戦を検討。上限3327.9円・SL3092.6円目安
- 4658 日本空調サービス｜ai_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,724｜💰17.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 17.2%
- 6367 ダイキン工業｜ai_momentum/sr_universe/sr_momentum｜✅順調｜🔴過熱｜PASS｜終値23,720｜💰237.2万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 📌【業態】エアコンで世界トップ級。業務用は国内圧倒。冷凍・冷蔵機器やフッソ化学事業も。
  > 📌【いま】終値23,720円・直近5日+1.28%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】🔴過熱（1.0/7）— PER23.57倍・PEG10.895・52週70.0% ／ 💰単元237.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 1982 Hibiya Engineering,Ltd.｜granville_tenkan/ai_momentum｜➖横ばい｜🔴過熱｜PASS｜終値3,560｜💰35.6万円｜逆指値3575（上限3610.8） SL3355.8・乖離+0.4%｜✅即時可｜⚠日程不明 📐進捗 上振れ 14.1% 🤖AI特需 ❄️冷却・空調/下流
  > 📌【業態】空調工事大手。電気・衛生工事も。NTT向け主力。床下空調システムなどに強み。
  > 📌【いま】終値3,560円・直近5日+7.23%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— ⚠減速
  > 📌【水準】🔴過熱（0.0/7）— PER16.89倍・PEG5.798・52週99.2% ／ 💰単元35.6万円
  > 📌【戦略】当日高値超えの逆指値3575円で順張り参戦を検討。上限3610.8円・SL3355.8円目安
- 6701 NEC｜ai_momentum/an_momentum｜業績データ取得不可(経常益予想非開示)｜🟢値頃｜FAIL_UWAHIGE｜終値5,735｜💰57.4万円｜—｜⚠日程不明
- 9433 KDDI｜sr_universe/ai_momentum/sr_momentum/dm_momentum｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,898｜💰29.0万円｜—｜⚠日程不明
- 6861 キーエンス｜ai_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値15,600｜💰156.0万円｜—｜⚠日程不明
- 9501 東京電力ホールディングス｜sr_universe/ai_momentum/dm_momentum/sr_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値482.3｜💰4.8万円｜—｜⚠日程不明
- 4062 イビデン｜ai_reversal/sr_reversal/an_reversal/sr_universe｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値5,636｜💰56.4万円｜—｜⚠日程不明 📐進捗 遅れ -20.5%
- 6857 アドバンテスト｜ai_reversal/sr_universe/sr_reversal/an_reversal｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値28,885｜💰288.9万円｜—｜⚠日程不明
- 8035 東京エレクトロン｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値8,270｜💰82.7万円｜—｜⚠日程不明
- 7433 伯東｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,552｜💰15.5万円｜—｜⚠日程不明
- 6613 QDレーザ｜ai_reversal｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜終値1,760｜💰17.6万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 11.8%
- 6762 TDK｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,568｜💰25.7万円｜—｜⚠日程不明
- 6981 村田製作所｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値5,476｜💰54.8万円｜—｜⚠日程不明
- 7735 SCREENホールディングス｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値7,363｜💰73.6万円｜—｜⚠日程不明 📐進捗 遅れ -10.4%
- 6758 ソニーグループ｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,258｜💰42.6万円｜—｜⚠日程不明 🤖AI特需 🏢大型・指数寄与/電機SI
- 9960 トーテック｜ai_reversal/granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値4,440｜💰44.4万円｜—｜⚠日程不明 📐進捗 上振れ 11.8%
- 6988 日東電工｜ai_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,612｜💰36.1万円｜—｜⚠日程不明 🤖AI特需 🏢大型・指数寄与/素材部品
- 6501 日立製作所｜ai_reversal/sr_universe/granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,896｜💰59.0万円｜—｜⚠日程不明
- 2802 味の素｜ai_reversal/sr_reversal/dm_reversal/sr_universe｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値4,287｜💰42.9万円｜—｜⚠日程不明
- 9432 NTT｜ai_reversal/sr_universe｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値179.6｜💰1.8万円｜—｜⚠日程不明 📐進捗 遅れ -10.3%
- 6146 ディスコ｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値46,310｜💰463.1万円｜—｜⚠日程不明
- 6723 ルネサスエレクトロニクス｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値2,505｜💰25.1万円｜—｜⚠日程不明
- 9984 ソフトバンクグループ｜ai_reversal/sr_universe｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値4,429｜💰44.3万円｜—｜⚠日程不明
- 5411 JFEホールディングス｜sr_universe/granville_tenkan/sr_momentum｜🔥絶好調｜💎割安｜PASS｜終値1,864.5｜💰18.6万円｜逆指値1867.5（上限1886.2） SL1755・乖離+0.2%｜✅即時可｜⚠日程不明 🧭SR ⑤内需シクリカル
  > 📌【業態】川崎製鉄とNKKが統合。粗鋼生産国内シェア高。商社、エンジニアリング事業なども。
  > 📌【いま】終値1,864.5円・直近5日+1.80%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— 税引前代替
  > 📌【水準】💎割安（6.0/7）— PER9.13倍・PEG0.103・52週40.0% ／ 💰単元18.6万円
  > 📌【戦略】当日高値超えの逆指値1867.5円で順張り参戦を検討。上限1886.2円・SL1755円目安
- 3407 旭化成｜sr_universe/sr_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,608.5｜💰16.1万円｜—｜⚠日程不明 📐進捗 上振れ 15.2%
- 7267 本田技研工業｜sr_universe/sr_reversal/sr_momentum｜🔥絶好調｜⚪妥当｜PASS｜終値1,933.5｜💰19.3万円｜逆指値1934（上限1953.3） SL1817.5・乖離+0.0%｜✅即時可｜⚠日程不明 🧭SR ⑥外需シクリカル
  > 📌【業態】2輪で世界首位、4輪も世界上位。米で高収益。小型ジェット拡大。脱エンジンへ舵。
  > 📌【いま】終値1,933.5円・直近5日+3.98%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— 税引前代替
  > 📌【水準】⚪妥当（4.0/7）— PER15.06倍・PEG0.051・52週98.2% ／ 💰単元19.3万円
  > 📌【戦略】当日高値超えの逆指値1934円で順張り参戦を検討。上限1953.3円・SL1817.5円目安
- 4307 野村総合研究所｜sr_universe/an_momentum/sr_momentum｜🔥絶好調｜⚪妥当｜PASS｜終値7,385｜💰73.8万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明 📐進捗 遅れ -31.2%
  > 📌【業態】システム構築大手。コンサル・開発・運営と一貫。金融、流通に強み。野村証券系。
  > 📌【いま】終値7,385円・直近5日+4.03%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— ⚠進捗遅れ
  > 📌【水準】⚪妥当（3.0/7）— PER33.34倍・PEG0.159・52週93.5% ／ 💰単元73.8万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 7013 IHI｜sr_universe/sr_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値2,757.5｜💰27.6万円｜—｜⚠日程不明 📐進捗 上振れ 10.8% ⚡材料後出し
- 4502 武田薬品工業｜sr_universe/sr_momentum/sr_reversal｜⚡好調｜⚪妥当｜PASS｜終値6,993｜💰69.9万円｜逆指値6994（上限7063.9） SL6573.4・乖離+0.0%｜⏸位置不適(25MA下 -1.71%)｜⚠日程不明 🧭SR ④内需ディフェンシブ ⚠1単元でリスク枠超過（42,060円） ⚠市場に劣後 RS20 -5.1pt
  > 📌【業態】製薬トップ。シャイアー買収で世界大手。医療用医薬品に力。がん新薬開発強化。
  > 📌【いま】終値6,993円・直近5日-1.85%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（3.0/7）— PER53.46倍・PEG0.185・52週82.4% ／ 💰単元69.9万円
  > 📌【戦略】当日高値超えの逆指値6994円で順張り参戦を検討。上限7063.9円・SL6573.4円目安／⚠1単元リスク42,060円（枠超過）
- 7832 バンダイナムコホールディングス｜sr_momentum/sr_universe/sr_reversal｜⚡好調｜🔴過熱｜PASS｜終値7,338｜💰73.4万円｜逆指値7344（上限7417.4） SL6902.4・乖離+0.1%｜✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（44,160円）
  > 📌【業態】総合娯楽企業。玩具で首位級。人気キャラクターやゲーム、映像、娯楽施設など。
  > 📌【いま】終値7,338円・直近5日+1.92%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】🔴過熱（1.0/7）— PER29.06倍・PEG1.673・52週94.5% ／ 💰単元73.4万円
  > 📌【戦略】当日高値超えの逆指値7344円で順張り参戦を検討。上限7417.4円・SL6902.4円目安／⚠1単元リスク44,160円（枠超過）
- 4452 花王｜sr_universe/dm_momentum/sr_momentum/dm_reversal/sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,098｜💰41.0万円｜—｜⚠日程不明 📐進捗 上振れ 10.7% 🧭SR ④内需ディフェンシブ 🏠内需 🥫食品・日用品
- 4684 オービック｜sr_universe/sr_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値6,859｜💰68.6万円｜—｜⚠日程不明
- 1801 大成建設｜sr_universe/sr_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値12,750｜💰127.5万円｜—｜⚠日程不明 📐進捗 上振れ 22.2%
- 4568 第一三共｜granville_tenkan/sr_universe/sr_momentum｜✅順調｜🟡やや割高｜PASS｜終値2,998｜💰30.0万円｜逆指値3010（上限3040.1） SL2828.5・乖離+0.4%｜✅即時可｜⚠日程不明 📐進捗 遅れ -18.0%
  > 📌【業態】国内製薬大手。循環器と感染症に強み。がん新薬で英アストラゼネカと提携。
  > 📌【いま】終値2,998円・直近5日+2.64%（材料未確認）
  > 📌【調子】✅順調（4/13）— ⚠進捗遅れ
  > 📌【水準】🟡やや割高（2.0/7）— PER21.76倍・PEG1.529・52週49.2% ／ 💰単元30.0万円
  > 📌【戦略】当日高値超えの逆指値3010円で順張り参戦を検討。上限3040.1円・SL2828.5円目安
- 7203 トヨタ自動車｜sr_universe/sr_reversal/sr_momentum｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値3,573｜💰35.7万円｜—｜⚠日程不明 📐進捗 上振れ 31.8% 🧭SR ⑥外需シクリカル
- 9020 東日本旅客鉄道｜sr_universe/dm_reversal/sr_reversal/dm_momentum/sr_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,058｜💰40.6万円｜—｜⚠日程不明
- 8802 三菱地所｜sr_universe/dm_momentum/sr_momentum｜✅順調｜🟡やや割高｜PASS｜終値4,328｜💰43.3万円｜逆指値4349（上限4392.5） SL4087.1・乖離+0.5%｜✅即時可｜⚠日程不明 📐進捗 上振れ 69.2% 🧭SR ⑤内需シクリカル 🏠内需 🏠住宅・不動産
  > 📌【業態】総合不動産の双璧で三菱グループ中核。丸の内・大手町で再開発やリノベ展開。
  > 📌【いま】終値4,328円・直近5日+4.39%（材料未確認）
  > 📌【調子】✅順調（3/13）— 🔼進捗先行
  > 📌【水準】🟡やや割高（2.0/7）— PER21.08倍・PEG1.804・52週46.3% ／ 💰単元43.3万円
  > 📌【戦略】当日高値超えの逆指値4349円で順張り参戦を検討。上限4392.5円・SL4087.1円目安
- 9983 ファーストリテイリング｜sr_universe/dm_momentum/sr_momentum/sr_reversal/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値77,250｜💰772.5万円｜—｜📋カルテ窓 01/14(残14営業日)
- 9202 ANAホールディングス｜sr_universe/sr_reversal/sr_momentum｜🔻悪化｜🔴過熱｜PASS｜終値3,589｜💰35.9万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 上振れ 26.0% 🧭SR ⑧テーマ（空運・高配当・REIT・防衛） ⚡材料後出し ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】国内線、国際線で首位。アジア近距離路線に強み。傘下にピーチ、ウイングス。
  > 📌【いま】終値3,589円・直近5日+3.73%・📌株式会社リージョナルプラスウイングスの株式交換による完全子会社化の日程変更に関するお知らせ
  > 📌【調子】🔻悪化（3/13）— 🔼進捗先行
  > 📌【水準】🔴過熱（0.0/7）— PER15.51倍・PEG—・52週100.0% ／ 💰単元35.9万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 8801 三井不動産｜granville_tenkan/sr_universe/sr_momentum/dm_momentum｜➖横ばい｜⚪妥当｜PASS｜終値1,624.5｜💰16.2万円｜逆指値1625（上限1641.2） SL1527・乖離+0.0%｜⏸位置不適(52週 29.6%)｜⚠日程不明 📐進捗 遅れ -16.9% 🧭SR ⑤内需シクリカル 🏠内需 🏠住宅・不動産
  > 📌【業態】総合不動産、最大手。ビル賃貸が主力。街づくり主体に分譲、ホテル、商施設。
  > 📌【いま】終値1,624.5円・直近5日+3.37%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— ⚠進捗遅れ
  > 📌【水準】⚪妥当（3.0/7）— PER15.34倍・PEG28.592・52週29.6% ／ 💰単元16.2万円
  > 📌【戦略】当日高値超えの逆指値1625円で順張り参戦を検討。上限1641.2円・SL1527円目安
- 9201 日本航空｜sr_universe/sr_momentum｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜終値3,751｜💰37.5万円｜—｜⚠日程不明
- 1812 鹿島建設｜sr_universe/sr_momentum｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜終値5,102｜💰51.0万円｜—｜⚠日程不明 📐進捗 上振れ 25.0%
- 8952 ジャパンリアルエステイト投資法人｜sr_universe/sr_momentum｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜終値112,700｜💰11.3万円｜—｜⚠日程不明
- 4716 日本オラクル｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値11,095｜💰111.0万円｜—｜📉決算反応日 12/22 ⚡材料後出し
- 8309 三井住友トラストグループ｜sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,620｜💰16.2万円｜—｜⚠日程不明
- 8766 東京海上ホールディングス｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⏸判定不能｜PASS｜終値580｜💰5.8万円｜逆指値582.1（上限587.9） SL547.1・乖離+0.4%｜⏸位置不適(25MA下 -0.34%)｜⚠日程不明 🧭SR ③金融
  > 📌【業態】損保で首位級。東京海上日動を主体に生保、金融。海外保険事業を拡大。
  > 📌【いま】終値580円・直近5日+6.70%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER19.53倍・PEG—・52週85.3% ／ 💰単元5.8万円
  > 📌【戦略】当日高値超えの逆指値582.1円で順張り参戦を検討。上限587.9円・SL547.1円目安
- 5401 日本製鉄｜sr_universe/granville_tenkan/sr_reversal｜🔥絶好調｜🟢値頃｜PASS｜終値695｜💰7.0万円｜指値695（終値指値） SL664｜✅即時可｜⚠日程不明
  > 📌【業態】粗鋼生産世界大手・国内首位。技術・高級鋼板に強み。25年USスチール買収。
  > 📌【いま】終値695円・直近5日+2.09%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— 税引前代替
  > 📌【水準】🟢値頃（5.0/7）— PER8.25倍・PEG—・52週87.5% ／ 💰単元7.0万円
  > 📌【戦略】当日終値695円の指値で反転を取りにいく。SL664円（直近5日安値）
- 6963 ローム｜sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,112｜💰31.1万円｜—｜⚠日程不明 📐進捗 遅れ -54.3%
- 4005 住友化学｜granville_tenkan/sr_reversal/sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜終値471.9｜💰4.7万円｜—｜⚠日程不明
- 5367 Nikkato Corporation｜granville_rebound/sr_reversal/sr_universe｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,075｜💰10.8万円｜—｜⚠日程不明 📐進捗 上振れ 52.0%
- 4661 オリエンタルランド｜sr_universe/dm_reversal/sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値3,544｜💰35.4万円｜—｜⚠日程不明 📐進捗 上振れ 18.5%
- 1605 INPEX｜sr_reversal/sr_universe｜⚠減速｜💎割安｜FAIL_INSEN｜終値3,326｜💰33.3万円｜—｜⚠日程不明
- 8795 T&Dホールディングス｜sr_universe/granville_tenkan/sr_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値4,689｜💰46.9万円｜—｜⚠日程不明 📐進捗 上振れ 23.8%
- 3382 セブン&アイ・ホールディングス｜sr_universe/dm_reversal/sr_reversal｜⚠減速｜🔴過熱｜PASS｜終値2,223｜💰22.2万円｜指値2223（終値指値） SL2149.5｜✅即時可｜📋カルテ窓 01/07(残10営業日) 📐進捗 上振れ 21.4% ⚠業績基調が下向き（⚠減速）
  > 📌【業態】流通大手。日米セブンイレブンが中核。百貨店売却。スーパー、金融も連結外へ。
  > 📌【いま】終値2,223円・直近5日+0.41%（材料未確認）
  > 📌【調子】⚠減速（3/13）— 減収
  > 📌【水準】🔴過熱（1.0/7）— PER18.13倍・PEG5.436・52週68.0% ／ 💰単元22.2万円
  > 📌【戦略】当日終値2223円の指値で反転を取りにいく。SL2149.5円（直近5日安値）
- 2914 日本たばこ産業｜sr_reversal/dm_reversal/sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜終値5,928｜💰59.3万円｜—｜⚠日程不明
- 4478 freee K.K.｜changepoint/changepoint🔔/changepoint🔔🔔/sr_reversal/sr_universe/granville_rebound｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,772｜💰27.7万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 4689 LINEヤフー｜sr_universe/sr_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値535.1｜💰5.4万円｜—｜⚠日程不明
- 8058 三菱商事｜sr_universe/sr_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値5,135｜💰51.4万円｜—｜⚠日程不明
- 3391 Tsuruha Holdings Inc.｜granville_tenkan/dm_reversal/dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,395.5｜💰24.0万円｜—｜📋カルテ窓 01/08(残11営業日)
- 4680 ラウンドワン｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値1,497.5｜💰15.0万円｜—｜⚠日程不明
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値3,799｜💰38.0万円｜—｜⚠日程不明 🏠内需 🍜外食
- 9861 吉野家ホールディングス｜dm_momentum/granville_oshime/dm_reversal｜⚡好調｜🔴過熱｜PASS｜終値4,970｜💰49.7万円｜逆指値4989（上限5038.9） SL4688.7・乖離+0.4%｜⏸位置不適(25MA下 -0.26%)｜⚠日程不明 🏠内需 🍜外食 ⚠1単元でリスク枠超過（30,030円）
  > 📌【業態】牛丼屋老舗。収益柱「吉野家」と「はなまるうどん」を全国展開。ラーメン店も。
  > 📌【いま】終値4,970円・直近5日+1.95%（材料未確認）
  > 📌【調子】⚡好調（6/13）
  > 📌【水準】🔴過熱（0.0/7）— PER53.38倍・PEG2.943・52週88.5% ／ 💰単元49.7万円
  > 📌【戦略】当日高値超えの逆指値4989円で順張り参戦を検討。上限5038.9円・SL4688.7円目安／⚠1単元リスク30,030円（枠超過）
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,726｜💰17.3万円｜—｜⚠日程不明 📐進捗 上振れ 60.4%
- 8804 東京建物｜dm_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,539｜💰35.4万円｜—｜⚠日程不明 🏠内需 🏠住宅・不動産
- 3028 アルペン｜dm_momentum/dm_reversal｜⚡好調｜⚪妥当｜PASS｜終値2,672｜💰26.7万円｜逆指値2676（上限2702.8） SL2514.5・乖離+0.1%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 🏠内需 👕専門店・100均・家電・HC
  > 📌【業態】スポーツ専門店最大手。スポーツ、ゴルフ、アウトドア用品店を全国展開。フィットネス事業も。
  > 📌【いま】終値2,672円・直近5日-1.15%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】⚪妥当（3.0/7）— PER16.16倍・PEG0.891・52週92.6% ／ 💰単元26.7万円
  > 📌【戦略】当日高値超えの逆指値2676円で順張り参戦を検討。上限2702.8円・SL2514.5円目安
- 2809 キユーピー｜dm_momentum/dm_reversal｜⚡好調｜🔴過熱｜PASS｜終値4,740｜💰47.4万円｜逆指値4746（上限4793.5） SL4460.3・乖離+0.1%｜⏸位置不適(25MA下 -2.13%)｜📋カルテ窓 01/14(残14営業日) ⚠市場に劣後 RS20 -5.8pt
  > 📌【業態】マヨネーズ・ドレッシング最大手。サラダ・惣菜も。医・介護食やファインケミカルにも展開。
  > 📌【いま】終値4,740円・直近5日-2.77%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】🔴過熱（0.0/7）— PER25.09倍・PEG3.593・52週76.7% ／ 💰単元47.4万円
  > 📌【戦略】当日高値超えの逆指値4746円で順張り参戦を検討。上限4793.5円・SL4460.3円目安
- 1878 大東建託｜dm_momentum｜✅順調｜⚪妥当｜PASS｜終値3,461｜💰34.6万円｜逆指値3462（上限3496.6） SL3253.3・乖離+0.0%｜✅即時可｜⚠日程不明 🏠内需 🏠住宅・不動産
  > 📌【業態】地主に建物賃貸事業を提案。建設・賃貸仲介・管理・家賃保証など一貫。
  > 📌【いま】終値3,461円・直近5日+2.09%（材料未確認）
  > 📌【調子】✅順調（4/13）— ⚠減速
  > 📌【水準】⚪妥当（3.0/7）— PER10.37倍・PEG1.634・52週58.5% ／ 💰単元34.6万円
  > 📌【戦略】当日高値超えの逆指値3462円で順張り参戦を検討。上限3496.6円・SL3253.3円目安
- 3092 ZOZO｜dm_reversal/dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,134｜💰11.3万円｜—｜⚠日程不明
- 8113 ユニ・チャーム｜dm_reversal/dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,046.5｜💰10.5万円｜—｜⚠日程不明
- 3087 ドトール・日レスホールディングス｜dm_momentum｜✅順調｜🔴過熱｜PASS｜終値4,275｜💰42.8万円｜⛔提案なし(指名鮮度切れ 11営業日)｜📋カルテ窓 01/14(残14営業日) 📐進捗 上振れ 20.6%
  > 📌【業態】ドトールと日本レストランが統合。コーヒーやパスタ店に強み。新業態のチェーン化加速。
  > 📌【いま】終値4,275円・直近5日+0.59%（材料未確認）
  > 📌【調子】✅順調（4/13）— 🔼進捗先行
  > 📌【水準】🔴過熱（0.0/7）— PER23.34倍・PEG3.770・52週94.0% ／ 💰単元42.8万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 8252 Marui Group Co., Ltd.｜granville_tenkan/dm_momentum｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,925.5｜💰29.3万円｜—｜⚠日程不明 📐進捗 上振れ 11.9%
- 2229 カルビー｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜PASS｜終値3,419｜💰34.2万円｜逆指値3423（上限3457.2） SL3216.7・乖離+0.1%｜✅即時可｜⚠日程不明
  > 📌【業態】スナック菓子首位。ポテトチップス主力、えびせん、シリアル製品も。海外でEコマース拡大。
  > 📌【いま】終値3,419円・直近5日-0.75%（材料未確認）
  > 📌【調子】✅順調（3/13）
  > 📌【水準】🔴過熱（0.0/7）— PER23.78倍・PEG—・52週90.8% ／ 💰単元34.2万円
  > 📌【戦略】当日高値超えの逆指値3423円で順張り参戦を検討。上限3457.2円・SL3216.7円目安
- 2269 明治ホールディングス｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,787｜💰47.9万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品
- 2587 サントリー食品インターナショナル｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,186｜💰51.9万円｜—｜⚠日程不明
- 2670 エービーシー・マート｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,232｜💰32.3万円｜—｜
- 2702 日本マクドナルドホールディングス｜dm_momentum｜⚠減速｜🔴過熱｜PASS｜終値9,935｜💰99.3万円｜⛔提案なし(指名鮮度切れ 19営業日)｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
  > 📌【業態】世界的ハンバーガーチェーンで外食国内首位級。大都市圏中心に直営店を展開。
  > 📌【いま】終値9,935円・直近5日+1.76%（材料未確認）
  > 📌【調子】⚠減速（3/13）— ⚠減速
  > 📌【水準】🔴過熱（0.0/7）— PER36.19倍・PEG3.457・52週87.0% ／ 💰単元99.3万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 19営業日)）
- 2801 キッコーマン｜dm_momentum/dm_reversal/granville_tenkan｜✅順調｜🔴過熱｜PASS｜終値1,788｜💰17.9万円｜逆指値1789（上限1806.9） SL1681.2・乖離+0.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 14.0%
  > 📌【業態】醤油で首位。酒類や食品も展開。北米事業が収益。アジアでデルモンテ商標権。
  > 📌【いま】終値1,788円・直近5日-0.78%（材料未確認）
  > 📌【調子】✅順調（3/13）— 🔼進捗先行
  > 📌【水準】🔴過熱（0.0/7）— PER26.61倍・PEG19.778・52週75.0% ／ 💰単元17.9万円
  > 📌【戦略】当日高値超えの逆指値1789円で順張り参戦を検討。上限1806.9円・SL1681.2円目安
- 9616 共立メンテナンス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,313｜💰43.1万円｜—｜⚠日程不明
- 9531 東京ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値7,128｜💰71.3万円｜—｜⚠日程不明
- 9532 大阪ガス｜dm_momentum/dm_reversal｜➖横ばい｜🔴過熱｜PASS｜終値6,138｜💰61.4万円｜逆指値6152（上限6213.5） SL5781.9・乖離+0.2%｜✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（37,010円）
  > 📌【業態】京阪地盤の都市ガス2位。電力・エネルギー注力。コージェネ推進。水素・アンモニアに技術。
  > 📌【いま】終値6,138円・直近5日+2.27%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 🔼加速
  > 📌【水準】🔴過熱（1.4/7）— PER15.88倍・PEG—・52週56.7% ／ 💰単元61.4万円
  > 📌【戦略】当日高値超えの逆指値6152円で順張り参戦を検討。上限6213.5円・SL5781.9円目安／⚠1単元リスク37,010円（枠超過）
- 2875 東洋水産｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値11,260｜💰112.6万円｜—｜⚠日程不明 📐進捗 上振れ 15.7%
- 9021 西日本旅客鉄道｜dm_reversal/dm_momentum｜➖横ばい｜🔴過熱｜PASS｜終値3,316｜💰33.2万円｜逆指値3317（上限3350.2） SL3117・乖離+0.0%｜✅即時可｜⚠日程不明
  > 📌【業態】北陸、近畿、中国に鉄道を展開。関西圏、山陽新幹線と北陸新幹線が主力。
  > 📌【いま】終値3,316円・直近5日+0.64%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— ⚠減速
  > 📌【水準】🔴過熱（1.0/7）— PER12.68倍・PEG—・52週80.3% ／ 💰単元33.2万円
  > 📌【戦略】当日高値超えの逆指値3317円で順張り参戦を検討。上限3350.2円・SL3117円目安
- 2810 ハウス食品グループ本社｜dm_momentum/dm_reversal｜➖横ばい｜🔴過熱｜PASS｜終値4,788｜💰47.9万円｜逆指値4805（上限4853.1） SL4515.8・乖離+0.4%｜⏸位置不適(25MA下 -1.07%)｜⚠日程不明 🏠内需 🥫食品・日用品 ⚠市場に劣後 RS20 -6.3pt
  > 📌【業態】カレー、シチュー用ルウでトップ。飲料、健康食品も。乳酸菌事業を拡大。米国で豆腐。
  > 📌【いま】終値4,788円・直近5日+3.17%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 🔼加速
  > 📌【水準】🔴過熱（0.0/7）— PER24.44倍・PEG—・52週85.9% ／ 💰単元47.9万円
  > 📌【戦略】当日高値超えの逆指値4805円で順張り参戦を検討。上限4853.1円・SL4515.8円目安
- 4912 ライオン｜dm_momentum｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値2,378.5｜💰23.8万円｜—｜⚠日程不明
- 7649 Sugi Holdings Co.,Ltd.｜granville_tenkan/dm_momentum｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値1,410｜💰14.1万円｜—｜📋カルテ窓 01/07(残10営業日)
- 9948 アークス｜dm_momentum/dm_reversal｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値3,460｜💰34.6万円｜—｜📋カルテ窓 01/07(残10営業日)
- 8276 平和堂｜dm_momentum｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜終値2,541｜💰25.4万円｜—｜⏰決算 12/24(残2営業日) 📐進捗 遅れ -18.3%
- 9042 Hankyu Hanshin Holdings, Inc.｜granville_tenkan/dm_momentum｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値5,189｜💰51.9万円｜—｜⚠日程不明 🏠内需 🚃鉄道・通信・公益
- 9602 東宝｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値1,893｜💰18.9万円｜—｜📋カルテ窓 01/14(残14営業日) 📐進捗 遅れ -18.8%
- 7419 Nojima Co.,Ltd.｜granville_tenkan/dm_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,287｜💰12.9万円｜—｜⚠日程不明 📐進捗 上振れ 31.8% 🏠内需 👕専門店・100均・家電・HC
- 2730 Edion Corporation｜granville_tenkan/granville_oshime/dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,514｜💰25.1万円｜—｜⚠日程不明 📐進捗 上振れ 15.4%
- 3091 ブロンコビリー｜dm_reversal｜⚡好調｜⚪妥当｜PASS｜終値2,874｜💰28.7万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 🏠内需 🍜外食
  > 📌【業態】名古屋地盤に高級ステーキ店チェーン展開。炭焼き等、高付加価値提供。関東進出。
  > 📌【いま】終値2,874円・直近5日-1.17%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】⚪妥当（3.0/7）— PER32.92倍・PEG1.001・52週67.8% ／ 💰単元28.7万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3397 トリドールホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜PASS｜終値5,180｜💰51.8万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 📐進捗 遅れ -38.3% 🏠内需 🍜外食
  > 📌【業態】低価格うどん店「丸亀製麺」全国展開。海外は多業態でグローバルに出店拡大。
  > 📌【いま】終値5,180円・直近5日+0.29%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠進捗遅れ
  > 📌【水準】🟡やや割高（2.0/7）— PER65.08倍・PEG0.891・52週75.5% ／ 💰単元51.8万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 7581 サイゼリヤ｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値8,090｜💰80.9万円｜—｜📋カルテ窓 01/13(残13営業日) ⚡材料後出し
- 2502 アサヒグループホールディングス｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,791｜💰17.9万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品 ⚡材料後出し
- 3003 ヒューリック｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,978｜💰19.8万円｜—｜⚠日程不明
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,303｜💰23.0万円｜—｜⚠日程不明
- 2503 キリンホールディングス｜dm_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値3,015｜💰30.1万円｜—｜⚠日程不明
- 4927 ポーラ・オルビスホールディングス｜dm_reversal/granville_oshime/granville_tenkan｜⚡好調｜🔴過熱｜PASS｜終値1,412.5｜💰14.1万円｜指値1412.5（終値指値） SL1395｜✅即時可｜⚠日程不明 📐進捗 上振れ 24.9%
  > 📌【業態】化粧品大手。ポーラとオルビスが2大ブランド。ポーラエステ併設店展開。医療商材も。
  > 📌【いま】終値1,412.5円・直近5日-2.92%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼進捗先行
  > 📌【水準】🔴過熱（1.0/7）— PER31.88倍・PEG3.939・52週67.6% ／ 💰単元14.1万円
  > 📌【戦略】当日終値1412.5円の指値で反転を取りにいく。SL1395円（直近5日安値）
- 417A BLUE ZONES HOLDINGS CO. LTD.｜granville_tenkan/dm_reversal｜✅順調｜🟡やや割高｜PASS｜終値1,962.5｜💰19.6万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 🏠内需 🛒食品スーパー
  > 📌【業態】埼玉地盤の食品スーパー中堅。提案型売り場作りに定評。持株会社に移行。
  > 📌【いま】終値1,962.5円・直近5日-2.53%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】🟡やや割高（2.0/7）— PER16.59倍・PEG9.513・52週75.8% ／ 💰単元19.6万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8227 しまむら｜dm_reversal｜✅順調｜⚪妥当｜PASS｜終値3,355｜💰33.5万円｜⛔型不一致(既に支持帯以下)｜⏰決算 12/24(残2営業日) 🏠内需 👕専門店・100均・家電・HC
  > 📌【業態】低価格のファッション衣料店を全国展開。少量多品種に強み。ベビー向けが成長。
  > 📌【いま】終値3,355円・直近5日-2.56%（材料未確認）
  > 📌【調子】✅順調（3/13）
  > 📌【水準】⚪妥当（4.2/7）— PER14.72倍・PEG1.819・52週3.0% ／ 💰単元33.5万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3563 FOOD & LIFE COMPANIES｜dm_reversal｜✅順調｜⚪妥当｜PASS｜終値4,923｜💰49.2万円｜⛔提案なし(材料後出し)｜⚠日程不明 🏠内需 🍜外食 ⚡材料後出し
  > 📌【業態】「スシロー」ブランドで回転すしチェーン首位。「京樽」を子会社化。韓国・アジアに進出。
  > 📌【いま】終値4,923円・直近5日+0.94%・📌従業員に対するストックオプションの付与に関するお知らせ
  > 📌【調子】✅順調（3/13）— ⚠減速
  > 📌【水準】⚪妥当（4.0/7）— PER28.69倍・PEG—・52週44.0% ／ 💰単元49.2万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 9887 松屋フーズホールディングス｜dm_reversal｜🔻悪化｜🟡やや割高｜PASS｜終値5,380｜💰53.8万円｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 🏠内需 🍜外食 ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】「牛めし」「とんかつ」店を首都圏中心に全国展開。鮨やカレー、ラーメン業態も。
  > 📌【いま】終値5,380円・直近5日-0.19%（材料未確認）
  > 📌【調子】🔻悪化（3/13）
  > 📌【水準】🟡やや割高（2.8/7）— PER55.41倍・PEG—・52週39.4% ／ 💰単元53.8万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3050 DCMホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値1,575｜💰15.8万円｜—｜📋カルテ窓 01/08(残11営業日)
- 9041 近鉄グループホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,493｜💰34.9万円｜—｜⚠日程不明 📐進捗 上振れ 21.2%
- 8218 コメリ｜dm_reversal/granville_oshime｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値3,870｜💰38.7万円｜—｜⚠日程不明
- 9022 東海旅客鉄道｜dm_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値4,483｜💰44.8万円｜—｜⚠日程不明 📐進捗 上振れ 12.3%
- 2002 日清製粉グループ本社｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値2,364｜💰23.6万円｜—｜⚠日程不明
- 3088 マツキヨココカラ＆カンパニー｜dm_reversal｜➖横ばい｜🔴過熱｜PASS｜終値2,822.5｜💰28.2万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 🏠内需 💊ドラッグ・調剤
  > 📌【業態】都市型ドラッグストアの代表格。化粧品に強み。PB注力。ココカラファインと経営統合。
  > 📌【いま】終値2,822.5円・直近5日-1.33%（材料未確認）
  > 📌【調子】➖横ばい（2/13）
  > 📌【水準】🔴過熱（1.0/7）— PER18.74倍・PEG10.237・52週74.2% ／ 💰単元28.2万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 7630 壱番屋｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値1,240｜💰12.4万円｜—｜⏰決算 12/25(残3営業日) 🏠内需 🍜外食
- 3048 Bic Camera Inc.｜granville_oshime/dm_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値1,709｜💰17.1万円｜—｜📋カルテ窓 01/13(残13営業日)
- 9936 Ohsho Food Service Corp.｜granville_tenkan/dm_reversal｜⚠減速｜🔴過熱｜PASS｜終値2,910｜💰29.1万円｜指値2910（終値指値） SL2878｜✅即時可｜⚠日程不明 📐進捗 遅れ -29.0% ⚠業績基調が下向き（⚠減速）
  > 📌【業態】関西地盤で中華店「餃子の王将」をチェーン展開。のれん分けでFC店も。
  > 📌【いま】終値2,910円・直近5日-1.26%（材料未確認）
  > 📌【調子】⚠減速（1/13）— ⚠減速
  > 📌【水準】🔴過熱（1.0/7）— PER26.10倍・PEG—・52週45.7% ／ 💰単元29.1万円
  > 📌【戦略】当日終値2910円の指値で反転を取りにいく。SL2878円（直近5日安値）
- 8194 ライフコーポレーション｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,704｜💰27.0万円｜—｜📋カルテ窓 01/12(残12営業日)
- 4704 トレンドマイクロ｜an_momentum/an_reversal｜✅順調｜🔴過熱｜PASS｜終値8,103｜💰81.0万円｜逆指値8141（上限8222.4） SL7651.6・乖離+0.5%｜✅即時可｜⚠日程不明 📐進捗 上振れ 12.0% ⚠1単元でリスク枠超過（48,940円）
  > 📌【業態】法人用ウイルス対策ソフトで国内首位。世界でも高シェア。「ウイルスバスター」が主力。
  > 📌【いま】終値8,103円・直近5日+5.22%（材料未確認）
  > 📌【調子】✅順調（3/13）— 🔼進捗先行
  > 📌【水準】🔴過熱（0.0/7）— PER34.29倍・PEG—・52週81.1% ／ 💰単元81.0万円
  > 📌【戦略】当日高値超えの逆指値8141円で順張り参戦を検討。上限8222.4円・SL7651.6円目安／⚠1単元リスク48,940円（枠超過）
## グランビル銘柄
- 7995 Valqua Ltd.｜granville_tenkan｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値6,320｜💰63.2万円｜—｜⚠日程不明
- 3205 Daidoh Limited｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値753｜💰7.5万円｜—｜⚠日程不明
- 6315 Towa Corporation｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,323｜💰23.2万円｜—｜⚠日程不明
- 4027 Tayca Corporation｜granville_tenkan/granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,346｜💰23.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 63.0%
- 4587 Peptidream Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜PASS｜終値1,045｜💰10.4万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明 📐進捗 遅れ -40.6%
  > 📌【業態】創薬ベンチャー。ペプチドの医薬品を大手と共同開発。放射性医薬品事業買収。
  > 📌【いま】終値1,045円・直近5日+22.65%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— ⚠進捗遅れ
  > 📌【水準】💎割安（7.0/7）— PER44.85倍・PEG0.248・52週23.4% ／ 💰単元10.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 4406 New Japan Chemical Co., Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値244｜💰2.4万円｜—｜⚠日程不明 📐進捗 上振れ 13.9%
- 2678 ASKUL Corporation｜granville_tenkan｜🔥絶好調｜⚪妥当｜PASS｜終値1,269｜💰12.7万円｜逆指値1270（上限1282.7） SL1192.9・乖離+0.1%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】LINEヤフー傘下。オフィス用品宅配サービス先駆。個人向けEC運営。物流事業も。
  > 📌【いま】終値1,269円・直近5日+3.34%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— ⚠進捗遅れ
  > 📌【水準】⚪妥当（4.0/7）— PER28.45倍・PEG0.214・52週56.8% ／ 💰単元12.7万円
  > 📌【戦略】当日高値超えの逆指値1270円で順張り参戦を検討。上限1282.7円・SL1192.9円目安
- 6013 Takuma Co., Ltd.｜granville_tenkan｜🔥絶好調｜⚪妥当｜PASS｜終値3,505｜💰35.0万円｜逆指値3510（上限3545.1） SL3294.7・乖離+0.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 48.5%
  > 📌【業態】ボイラー中心に環境設備を展開。官公需への依存度大。バイオマス発電プラントも。
  > 📌【いま】終値3,505円・直近5日+8.68%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER14.70倍・PEG0.507・52週80.6% ／ 💰単元35.0万円
  > 📌【戦略】当日高値超えの逆指値3510円で順張り参戦を検討。上限3545.1円・SL3294.7円目安
- 4100 Toda Kogyo Corp.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,732｜💰17.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6482 Yushin Company｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値738｜💰7.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8012 Nagase & Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,233.5｜💰12.3万円｜—｜⚠日程不明 📐進捗 上振れ 26.1%
- 8697 Japan Exchange Group, Inc.｜changepoint🔔/changepoint/granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,254｜💰22.5万円｜—｜⚠日程不明 📐進捗 上振れ 24.0%
- 1945 Tokyo Energy & Systems Inc.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値2,055｜💰20.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4023 Kureha Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜PASS｜終値4,270｜💰42.7万円｜逆指値4280（上限4322.8） SL4018.5・乖離+0.2%｜✅即時可｜⚠日程不明
  > 📌【業態】化学中堅。樹脂品、高機能材、医・農薬、脱プラスチック材注力。フッ素樹脂に強み。
  > 📌【いま】終値4,270円・直近5日+2.15%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.6/7）— PER18.14倍・PEG0.106・52週54.5% ／ 💰単元42.7万円
  > 📌【戦略】当日高値超えの逆指値4280円で順張り参戦を検討。上限4322.8円・SL4018.5円目安
- 141A TRIAL Holdings.Inc.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,795｜💰38.0万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚡材料後出し
- 7944 Roland Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値4,050｜💰40.5万円｜—｜⚠日程不明 📐進捗 上振れ 17.4%
- 9075 Fukuyama Transporting Co., Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値6,730｜💰67.3万円｜—｜⚠日程不明 📐進捗 上振れ 10.4%
- 8803 Heiwa Real Estate Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,393｜💰23.9万円｜—｜⚠日程不明 📐進捗 上振れ 24.6%
- 1941 CHUDENKO CORPORATION｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値5,510｜💰55.1万円｜—｜⚠日程不明
- 6473 JTEKT Corporation｜granville_tenkan｜⚠減速｜🟢値頃｜FAIL_UWAHIGE｜終値2,235｜💰22.4万円｜—｜⚠日程不明
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,040｜💰30.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3569 Seiren Co.,Ltd.｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,560｜💰35.6万円｜—｜⚠日程不明
- 6371 Tsubakimoto Chain Co.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,692｜💰26.9万円｜—｜⚠日程不明 📐進捗 上振れ 18.4%
- 9828 Genki Global Dining Concepts Corp｜granville_tenkan｜⚡好調｜⚪妥当｜PASS｜終値3,240｜💰32.4万円｜⛔提案なし(材料後出し)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
  > 📌【業態】「魚べい」「元気寿司」が主力。中国、東南アジアなどでFC展開。親会社は神明。
  > 📌【いま】終値3,240円・直近5日+0.31%・📌資金の借入れ（借換え）および 財務上の特約が付された金銭消費貸借契約の締結に関するお知らせ
  > 📌【調子】⚡好調（6/13）
  > 📌【水準】⚪妥当（3.0/7）— PER17.34倍・PEG1.382・52週60.3% ／ 💰単元32.4万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 3479 TKP Corporation｜granville_oshime/granville_tenkan｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,986｜💰19.9万円｜—｜📋カルテ窓 01/14(残14営業日)
- 3486 Global Link Management Inc.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,992｜💰19.9万円｜—｜⚠日程不明 📐進捗 遅れ -18.2%
- 2206 Ezaki Glico Co., Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値5,115｜💰51.1万円｜—｜⚠日程不明 📐進捗 遅れ -23.3%
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,738｜💰17.4万円｜—｜⚠日程不明 📐進捗 上振れ 14.7%
- 4888 STELLA PHARMA CORPORATION｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値503｜💰5.0万円｜—｜⚠日程不明 📐進捗 遅れ -38.5%
- 8103 Meiwa Corporation｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値954｜💰9.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7716 Nakanishi Inc.｜granville_tenkan/granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値1,645｜💰16.4万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 32.2%
- 9302 MITSUI-SOKO HOLDINGS Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜PASS｜終値3,244｜💰32.4万円｜逆指値3248（上限3280.5） SL3052.2・乖離+0.1%｜⏸位置不適(25MA下 -0.92%／52週 13.3%)｜⚠日程不明
  > 📌【業態】倉庫業大手。総合物流業務に強み。国際サプライチェーン展開。不動産賃貸が収益。
  > 📌【いま】終値3,244円・直近5日-2.26%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】🟡やや割高（2.0/7）— PER18.67倍・PEG3.267・52週13.3% ／ 💰単元32.4万円
  > 📌【戦略】当日高値超えの逆指値3248円で順張り参戦を検討。上限3280.5円・SL3052.2円目安
- 1417 MIRAIT ONE Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値3,647｜💰36.5万円｜—｜⚠日程不明 📐進捗 上振れ 59.5%
- 6284 日精エー・エス・ビー機械｜changepoint🔔/granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値8,730｜💰87.3万円｜—｜⚠日程不明
- 5013 Yushiro Inc.｜granville_tenkan｜✅順調｜⚪妥当｜PASS｜終値3,195｜💰31.9万円｜逆指値3210（上限3242.1） SL3012.7・乖離+0.5%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】金属工作用油剤最大手。日系自動車メーカーで圧倒的。航空機、ビルメンテナンス用も。
  > 📌【いま】終値3,195円・直近5日+1.91%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】⚪妥当（3.0/7）— PER8.42倍・PEG3.700・52週54.8% ／ 💰単元31.9万円
  > 📌【戦略】当日高値超えの逆指値3210円で順張り参戦を検討。上限3242.1円・SL3012.7円目安
- 1820 Nishimatsu Construction Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値6,124｜💰61.2万円｜—｜⚠日程不明 📐進捗 上振れ 66.1%
- 9890 Makiya Co., Ltd.｜granville_tenkan｜✅順調｜⏸判定不能（時価総額不整合）｜FAIL_UWAHIGE｜終値1,437｜💰14.4万円｜—｜⚠日程不明
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan/sr_universe｜🔻悪化｜⚪妥当｜PASS｜終値2,345.5｜💰23.5万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明 📐進捗 上振れ 33.0% ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】住宅大手。戸建て、マンション、都市開発など。賃貸住宅・商業・物流施設を展開。
  > 📌【いま】終値2,345.5円・直近5日+1.27%（材料未確認）
  > 📌【調子】🔻悪化（3/13）— 🔼加速
  > 📌【水準】⚪妥当（4.0/7）— PER10.13倍・PEG—・52週35.4% ／ 💰単元23.5万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜PASS｜終値2,430｜💰24.3万円｜逆指値2439（上限2463.4） SL2291.7・乖離+0.4%｜✅即時可｜⚠日程不明
  > 📌【業態】独立系自動車シート大手。ホンダ、日産向け主力。国内拠点集約。世界に展開。
  > 📌【いま】終値2,430円・直近5日+3.18%（材料未確認）
  > 📌【調子】✅順調（3/13）
  > 📌【水準】⚪妥当（4.0/7）— PER2.70倍・PEG0.957・52週84.6% ／ 💰単元24.3万円
  > 📌【戦略】当日高値超えの逆指値2439円で順張り参戦を検討。上限2463.4円・SL2291.7円目安
- 1928 積水ハウス｜granville_tenkan/sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値3,231｜💰32.3万円｜—｜⚠日程不明 📐進捗 上振れ 10.8%
- 7988 Nifco Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値2,579.5｜💰25.8万円｜—｜⚠日程不明 📐進捗 上振れ 13.3%
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,007｜💰10.1万円｜—｜⚠日程不明 ⚡材料後出し
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値916.6｜💰9.2万円｜—｜⚠日程不明 📐進捗 遅れ -34.8%
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値2,010｜💰20.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -18.7%
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値2,529.5｜💰25.3万円｜—｜⚠日程不明 📐進捗 上振れ 18.6%
- 1860 Toda Corporation｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,544｜💰15.4万円｜—｜⚠日程不明 📐進捗 上振れ 64.9%
- 9031 Nishi-Nippon Railroad Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜終値3,051｜💰30.5万円｜—｜⚠日程不明 📐進捗 上振れ 38.4%
- 4041 Nippon Soda Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,000｜💰40.0万円｜—｜⚠日程不明 📐進捗 上振れ 18.8%
- 7745 A&D HOLON Holdings Company. Limited｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_INSEN｜終値2,940｜💰29.4万円｜—｜⚠日程不明
- 7984 Kokuyo Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値882.5｜💰8.8万円｜—｜⚠日程不明 📐進捗 上振れ 16.2%
- 8273 Izumi Co., Ltd.｜granville_tenkan｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜終値987｜💰9.9万円｜—｜📋カルテ窓 01/12(残12営業日)
- 6328 Ebara Jitsugyo Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,430｜💰24.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 2267 Yakult Honsha Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜PASS｜終値2,770｜💰27.7万円｜逆指値2772（上限2799.7） SL2605.2・乖離+0.1%｜⏸位置不適(25MA下 -1.76%)｜⚠日程不明 ⚠業績基調が下向き（⚠減速） ⚠市場に劣後 RS20 -6.2pt
  > 📌【業態】乳酸菌飲料最大手。独自の販売員網に強み。医薬品推進。海外収益が柱。
  > 📌【いま】終値2,770円・直近5日-3.42%（材料未確認）
  > 📌【調子】⚠減速（1/13）
  > 📌【水準】🔴過熱（1.0/7）— PER16.74倍・PEG—・52週53.7% ／ 💰単元27.7万円
  > 📌【戦略】当日高値超えの逆指値2772円で順張り参戦を検討。上限2799.7円・SL2605.2円目安
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値2,921｜💰29.2万円｜—｜⚠日程不明
- 8253 Credit Saison Co., Ltd.｜granville_tenkan｜取得不可｜💎割安｜FAIL_UWAHIGE｜終値4,883｜💰48.8万円｜—｜⚠日程不明
- 2432 DeNA Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜PASS｜終値2,609｜💰26.1万円｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明
  > 📌【業態】交流サイト「モバゲー」運営。ゲーム課金が収益の柱。AI、医療関連など多角化展開。
  > 📌【いま】終値2,609円・直近5日-2.65%（材料未確認）
  > 📌【調子】取得不可（—/13）— 税引前代替
  > 📌【水準】🟢値頃（5.6/7）— PER—倍・PEG—・52週53.8% ／ 💰単元26.1万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜🟢値頃｜PASS｜終値1,418｜💰14.2万円｜⛔提案なし(指名鮮度切れ 18営業日)｜⚠日程不明 📐進捗 上振れ 38.6%
  > 📌【業態】みずほFGの総合リース大手。設備機器などに強み。持分に丸紅、リコーリース。
  > 📌【いま】終値1,418円・直近5日+2.83%（材料未確認）
  > 📌【調子】業績データ取得不可(売上予想非開示)（—/13）— ⚠減速
  > 📌【水準】🟢値頃（5.6/7）— PER6.73倍・PEG0.622・52週60.6% ／ 💰単元14.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 18営業日)）
- 5101 Yokohama Rubber Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値7,630｜💰76.3万円｜—｜⚠日程不明
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜PASS｜終値2,779｜💰27.8万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 📌【業態】スマホゲーム大手。「パズル&ドラゴンズ」が収益の柱。PCオンライン・家庭用ゲームも。
  > 📌【いま】終値2,779円・直近5日+2.43%（材料未確認）
  > 📌【調子】業績データ取得不可(売上予想非開示)（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週97.9% ／ 💰単元27.8万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 4914 Takasago International Corporation｜granville_tenkan｜－未評価｜－未評価｜FAIL_INSEN｜終値1,333｜💰13.3万円｜—｜⚠日程不明
- 4611 Dai Nippon Toryo Company, Limited｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,764｜💰17.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 14.1%
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,180｜💰31.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 23.9%
- 9344 Axis Consulting Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜PASS｜終値1,583｜💰15.8万円｜指値1475 SL1468.3・乖離-6.8%｜✅即時可｜⚠日程不明 📐進捗 上振れ 37.9%
  > 📌【業態】ハイエンド領域マネージャーの人材紹介やスキルシェアの複合サービス提供を手掛ける。
  > 📌【いま】終値1,583円・直近5日+12.75%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.2/7）— PER15.77倍・PEG0.277・52週90.8% ／ 💰単元15.8万円
  > 📌【戦略】1475円までの押し目を指値で待つ。SL1468.3円（25日線基準）
- 3053 Pepper Food Service Co., Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値214｜💰2.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3864 Mitsubishi Paper Mills, Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,325｜💰13.2万円｜—｜⚠日程不明
- 7846 PILOT Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,046｜💰20.5万円｜—｜⚠日程不明 📐進捗 上振れ 16.6%
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値4,270｜💰42.7万円｜—｜⚠日程不明 📐進捗 上振れ 36.2%
- 4919 Milbon Co., Ltd.｜granville_oshime｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値3,785｜💰37.9万円｜—｜⚠日程不明 📐進捗 上振れ 35.7%
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜終値3,065｜💰30.6万円｜—｜⚠日程不明
- 6730 Axell Corporation｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,533｜💰15.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -16.7%
- 4544 H.U.Group Holdings, Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値4,302｜💰43.0万円｜—｜⚠日程不明
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜PASS｜終値339.2｜💰3.4万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】セブンイレブン店舗内などにATMを全国展開。キャッシュレス化に備え非銀行と提携。
  > 📌【いま】終値339.2円・直近5日-0.50%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】⚪妥当（3.0/7）— PER17.22倍・PEG0.663・52週76.9% ／ 💰単元3.4万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 456A Human Made Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値2,108｜💰21.1万円｜—｜⚠日程不明 📐進捗 上振れ 11.7%
- 4417 Global Security Experts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値8,430｜💰84.3万円｜—｜⚠日程不明 ⚡材料後出し
- 1762 Takamatsu Construction Group Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値4,510｜💰45.1万円｜—｜⚠日程不明 📐進捗 上振れ 94.5%
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,070｜💰20.7万円｜—｜⚠日程不明 📐進捗 上振れ 32.3%
- 7976 Mitsubishi Pencil Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,320｜💰33.2万円｜—｜⚠日程不明 📐進捗 上振れ 20.0%
- 6238 FURYU CORP.｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜終値1,735｜💰17.4万円｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -10.1%
  > 📌【業態】プリントシール機、開発・販売で圧倒的。関連の消耗品や有料アプリ会員が拡大。
  > 📌【いま】終値1,735円・直近5日+3.71%（材料未確認）
  > 📌【調子】⚡好調（6/13）— ⚠進捗遅れ
  > 📌【水準】🟡やや割高（2.0/7）— PER18.38倍・PEG0.869・52週80.3% ／ 💰単元17.4万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 7085 Curves Holdings Co., Ltd.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値1,029｜💰10.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/12(残12営業日)
- 2805 S&B Foods Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS_DOJI｜終値7,140｜💰71.4万円｜逆指値7240（上限7312.4） SL6800・乖離+1.4%｜⏳確認足待ち｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 24.6% ⚠1単元でリスク枠超過（44,000円）
  > 📌【業態】香辛料最大手。スパイスでシェア過半。カレーなど即席食品やパスタソースにも強み。
  > 📌【いま】終値7,140円・直近5日-8.11%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 🔼進捗先行
  > 📌【水準】🔴過熱（1.0/7）— PER19.84倍・PEG2.185・52週79.4% ／ 💰単元71.4万円
  > 📌【戦略】当日高値超えの逆指値7240円で順張り参戦を検討。上限7312.4円・SL6800円目安／⚠1単元リスク44,000円（枠超過）
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値743｜💰7.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値1,013｜💰10.1万円｜指値956 SL938.8・乖離-5.6%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 10.6%
  > 📌【業態】アーティストの有料ファンサイト運営と電子チケットが主力。関連EC事業・コンテンツ配信も。
  > 📌【いま】終値1,013円・直近5日+3.16%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】🔴過熱（1.4/7）— PER20.22倍・PEG1.934・52週99.3% ／ 💰単元10.1万円
  > 📌【戦略】956円までの押し目を指値で待つ。SL938.8円（25日線基準）
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値2,095｜💰20.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 338A ZenmuTech,Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値4,690｜💰46.9万円｜指値3850 SL3834.3・乖離-17.9%｜⏳待機: 到達まで乖離-17.9%｜⚠日程不明 📐進捗 遅れ -25.4%
  > 📌【業態】暗号技術を応用したセキュリティ技術開発・販売など情報漏洩対策を手掛ける。
  > 📌【いま】終値4,690円・直近5日+17.10%（材料未確認）
  > 📌【調子】⚡好調（5/13）— ⚠進捗遅れ
  > 📌【水準】🔴過熱（1.0/7）— PER42.33倍・PEG3.386・52週70.9% ／ 💰単元46.9万円
  > 📌【戦略】3850円までの押し目を指値で待つ。SL3834.3円（25日線基準）
- 4972 Soken Chemical & Engineering Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値5,730｜💰57.3万円｜—｜⚠日程不明
- 8200 Ringer Hut Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値2,574｜💰25.7万円｜⛔型不一致(既に支持帯以下)｜📋カルテ窓 01/14(残14営業日) 📐進捗 上振れ 11.9%
  > 📌【業態】長崎ちゃんぽん「リンガーハット」が主力で全国にチェーン展開。とんかつ「浜勝」も。
  > 📌【いま】終値2,574円・直近5日-0.16%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】🔴過熱（1.0/7）— PER55.59倍・PEG2.010・52週81.2% ／ 💰単元25.7万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8153 Mos Food Services, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値4,755｜💰47.5万円｜—｜⚠日程不明
- 8179 Royal Holdings Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値1,747｜💰17.5万円｜指値1699 SL1690.9・乖離-2.7%｜✅即時可｜⚠日程不明 📐進捗 遅れ -10.8%
  > 📌【業態】外食老舗。「ロイヤルホスト」・「てんや」展開。主力のホテル運営や機内食など多角化。
  > 📌【いま】終値1,747円・直近5日+1.28%（材料未確認）
  > 📌【調子】⚡好調（5/13）— ⚠減速
  > 📌【水準】🔴過熱（0.0/7）— PER30.22倍・PEG2.710・52週95.3% ／ 💰単元17.5万円
  > 📌【戦略】1699円までの押し目を指値で待つ。SL1690.9円（25日線基準）
- 9470 Gakken Holdings Co., Ltd.｜granville_oshime｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,069｜💰10.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4418 Japan Data Science Consortium Co Ltd.｜granville_rebound/granville_oshime/changepoint/changepoint🔔🔔｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値1,210｜💰12.1万円｜—｜⚠日程不明 📐進捗 上振れ 74.9% ⚡材料後出し
- 436A CyberSolutions, Inc.｜granville_oshime｜✅順調｜⚪妥当｜PASS｜終値1,620｜💰16.2万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】法人向けクラウドメールサービス等コミュニケーションツールやサイバーセキュリティ事業を展開。
  > 📌【いま】終値1,620円・直近5日+5.68%（材料未確認）
  > 📌【調子】✅順調（4/13）— 税引前代替
  > 📌【水準】⚪妥当（3.0/7）— PER21.49倍・PEG1.066・52週51.5% ／ 💰単元16.2万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 2820 Yamami Co.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値8,100｜💰81.0万円｜—｜⚠日程不明
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,880｜💰58.8万円｜—｜⚠日程不明
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime/granville_rebound｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,315｜💰43.1万円｜—｜⚠日程不明
- 3762 TechMatrix Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,280｜💰32.8万円｜—｜⚠日程不明
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,745｜💰37.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/13(残13営業日) 📐進捗 上振れ 31.8%
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜PASS｜終値5,800｜💰58.0万円｜指値5740 SL5714.8・乖離-1.0%｜✅即時可｜⚠日程不明 📐進捗 上振れ 24.4%
  > 📌【業態】食品軽包装資材商社。食品加工業向け中心。東北・北関東地盤。M&Aで拡大。
  > 📌【いま】終値5,800円・直近5日-3.17%（材料未確認）
  > 📌【調子】✅順調（4/13）— 🔼加速
  > 📌【水準】🔴過熱（0.0/7）— PER28.03倍・PEG6.926・52週89.3% ／ 💰単元58.0万円
  > 📌【戦略】5740円までの押し目を指値で待つ。SL5714.8円（25日線基準）
- 7128 UNISOL Holdings Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,960｜💰29.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 15.7%
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値1,998｜💰20.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8255 Axial Retailing, Inc.｜granville_oshime｜➖横ばい｜🟡やや割高｜PASS_DOJI｜終値1,391｜💰13.9万円｜逆指値1402（上限1416） SL1376・乖離+0.8%｜⏳確認足待ち｜⚠日程不明 📐進捗 上振れ 16.7% ⚠市場に劣後 RS20 -11.3pt
  > 📌【業態】新潟地盤の食品スーパー。群馬フレッセイを統合。袋詰めなど独自サービスに特色。
  > 📌【いま】終値1,391円・直近5日-5.95%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— ⚠減速
  > 📌【水準】🟡やや割高（2.0/7）— PER15.10倍・PEG—・52週66.9% ／ 💰単元13.9万円
  > 📌【戦略】当日高値超えの逆指値1402円で順張り参戦を検討。上限1416円・SL1376円目安
- 2004 Showa Sangyo Co., Ltd.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値3,960｜💰39.6万円｜—｜⚠日程不明
- 8163 SRS HOLDINGS CO.,LTD.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値2,048｜💰20.5万円｜—｜⚠日程不明 📐進捗 遅れ -24.8%
- 3182 Oisix Inc.｜granville_oshime｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値1,759｜💰17.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3401 Teijin Limited｜granville_oshime｜業績データ取得不可(経常益予想非開示)｜🟢値頃｜FAIL_INSEN｜終値1,745.5｜💰17.5万円｜—｜⚠日程不明
- 3932 Akatsuki, Inc.｜granville_oshime｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値1,612｜💰16.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,245｜💰22.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7616 Colowide Co., Ltd.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値2,433.5｜💰24.3万円｜—｜⚠日程不明
- 2207 MEITO CO. LTD.｜granville_oshime｜－未評価｜－未評価｜FAIL_UWAHIGE｜終値3,945｜💰39.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7360 ONDECK Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値873｜💰8.7万円｜—｜📋カルテ窓 01/13(残13営業日) 📐進捗 遅れ -17.6%
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,019｜💰10.2万円｜—｜📋カルテ窓 01/14(残14営業日)
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値220｜💰2.2万円｜—｜⚠日程不明 📐進捗 遅れ -10.9%
- 4431 Smaregi, Inc.｜granville_rebound/changepoint🔔🔔｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,055｜💰30.6万円｜—｜⚠日程不明 📐進捗 上振れ 10.7%
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値429｜💰4.3万円｜—｜📋カルテ窓 01/13(残13営業日) 📐進捗 上振れ 12.1%
- 6184 Kamakura Shinsho, Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜終値559｜💰5.6万円｜指値559（終値指値） SL534｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】ネットで葬儀や仏壇、お墓を中心としたサイト運営。出版も。介護、相続サイト拡大。
  > 📌【いま】終値559円・直近5日+1.82%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠下期依存
  > 📌【水準】⚪妥当（4.0/7）— PER20.94倍・PEG0.465・52週56.4% ／ 💰単元5.6万円
  > 📌【戦略】当日終値559円の指値で反転を取りにいく。SL534円（直近5日安値）
- 7083 AHC Group Inc｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,022｜💰10.2万円｜—｜📋カルテ窓 01/15(残15営業日) 📐進捗 遅れ -19.7%
- 6638 Mimaki Engineering Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜終値2,017｜💰20.2万円｜⛔提案なし(指名鮮度切れ 20営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 20.3%
  > 📌【業態】広告・看板向け大型プリンター製造。世界首位級。産業、衣料向け強み。FA参入。
  > 📌【いま】終値2,017円・直近5日+5.05%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER8.72倍・PEG0.870・52週55.2% ／ 💰単元20.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 4052 Ficha Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値570｜💰5.7万円｜—｜⚠日程不明 📐進捗 上振れ 32.0%
- 4840 TriIs Incorporated｜granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜終値748｜💰7.5万円｜—｜⚠日程不明
- 3843 FreeBit Co., Ltd.｜granville_rebound｜✅順調｜⚪妥当｜PASS｜終値1,864｜💰18.6万円｜指値1864（終値指値） SL1760｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】ネット接続にインフラ提供サービス。ドコモと提携、MVNOトーン運営。企業DX支援も展開。
  > 📌【いま】終値1,864円・直近5日-7.45%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】⚪妥当（3.0/7）— PER9.04倍・PEG1.808・52週68.6% ／ 💰単元18.6万円
  > 📌【戦略】当日終値1864円の指値で反転を取りにいく。SL1760円（直近5日安値）
- 4849 en Inc.｜granville_rebound｜⚠減速｜⏸判定不能（時価総額不整合）｜FAIL_INSEN｜終値1,652｜💰16.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 99.1%
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値1,300｜💰13.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3845 I-Freek Mobile Inc.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜終値269｜💰2.7万円｜—｜⚠日程不明 📐進捗 遅れ -10.6%
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可｜💎割安｜FAIL_INSEN｜終値298｜💰3.0万円｜—｜⚠日程不明
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算)｜🟢値頃｜PASS｜終値1,038｜💰10.4万円｜⛔提案なし(指名鮮度切れ 13営業日)｜📋カルテ窓 01/13(残13営業日)
  > 📌【業態】外食チェーン。北関東地盤に、個室型レストラン「忍家」など展開。シティクリエイションHD傘下。
  > 📌【いま】終値1,038円・直近5日+1.76%（材料未確認）
  > 📌【調子】判定保留(変則決算)（—/13）
  > 📌【水準】🟢値頃（5.6/7）— PER11.42倍・PEG0.049・52週52.9% ／ 💰単元10.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 8541 Ehime Bank, Ltd.｜granville_rebound｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,500｜💰25.0万円｜—｜⚠日程不明 📐進捗 上振れ 58.2%
## 変化点銘柄
- 265A Hmcomm Inc.｜changepoint🔔🔔｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値585｜💰5.8万円｜—｜⚠日程不明 📐進捗 上振れ 13.2% 🔒実弾封印中(PL3紙ログ収集中)
- 7695 Reform Technology, Inc.｜changepoint🔔/changepoint/changepoint🔔🔔｜🚀確変｜⚪妥当｜PASS｜終値896｜💰9.0万円｜指値896（発火日終値・追撃禁止） SL840｜✅即時可｜⚠日程不明 📐進捗 上振れ 11.2% 🔒実弾封印中(PL3紙ログ収集中)
  > 📌【業態】住宅設備機器と工事をセットでネット販売。見積もり、注文をネットで低価格化。
  > 📌【いま】終値896円・直近5日+5.91%（材料未確認）
  > 📌【調子】🚀確変（11/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（3.0/7）— PER20.27倍・PEG0.088・52週78.5% ／ 💰単元9.0万円
  > 📌【戦略】発火日終値896円の指値。追撃禁止・SL840円。🔒実弾封印中（PL3紙ログ収集中）
- 6254 Nomura Micro Science Co., Ltd.｜changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,339｜💰23.4万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4180 Ａｐｐｉｅｒ｜changepoint/changepoint🔔｜🔥絶好調｜⚪妥当｜PASS｜終値1,398｜💰14.0万円｜指値1398（発火日終値・追撃禁止） SL1222｜✅即時可｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
  > 📌【業態】企業の販促など経営課題の解決を支援するAI搭載のプラットフォームを提供。
  > 📌【いま】終値1,398円・直近5日+9.22%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— ⚠減速
  > 📌【水準】⚪妥当（4.0/7）— PER28.59倍・PEG0.300・52週71.0% ／ 💰単元14.0万円
  > 📌【戦略】発火日終値1398円の指値。追撃禁止・SL1222円。🔒実弾封印中（PL3紙ログ収集中）
- 4187 Osaka Organic Chemical Industry Ltd.｜changepoint🔔🔔/changepoint｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値5,030｜💰50.3万円｜—｜📋カルテ窓 01/07(残10営業日) 🔒実弾封印中(PL3紙ログ収集中)
- 4368 Fuso Chemical Co.,Ltd.｜changepoint🔔/changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,842｜💰28.4万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 6136 OSG CORP｜changepoint🔔/changepoint｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,397｜💰34.0万円｜—｜📋カルテ窓 01/13(残13営業日) 🔒実弾封印中(PL3紙ログ収集中)
- 8084 Ryoden Corporation｜changepoint🔔/changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,286｜💰22.9万円｜—｜⚠日程不明 📐進捗 上振れ 34.7% 🔒実弾封印中(PL3紙ログ収集中)
- 9218 メンタルヘルステクノロジーズ｜changepoint🔔｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値787｜💰7.9万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 5590 NETSTARS Co.,Ltd.｜changepoint🔔｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値654｜💰6.5万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 593A Tier IV, Inc.｜changepoint🔔🔔/changepoint/changepoint🔔｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,704｜💰17.0万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4498 Cybertrust Japan Co., Ltd.｜changepoint🔔🔔｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値3,070｜💰30.7万円｜—｜⚠日程不明 📐進捗 上振れ 21.7% 🔒実弾封印中(PL3紙ログ収集中)
- 218A Liberaware Co., Ltd.｜changepoint/changepoint🔔🔔｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値804｜💰8.0万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4071 Plus Alpha Consulting Co.,Ltd.｜changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,930｜💰19.3万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 339A プログレス・テクノロジーズ グループ｜changepoint🔔｜➖横ばい｜⚪妥当｜PASS｜終値710｜💰7.1万円｜指値710（発火日終値・追撃禁止） SL671｜✅即時可｜📋カルテ窓 01/14(残14営業日) 🔒実弾封印中(PL3紙ログ収集中)
  > 📌【業態】大手製造業向けにデジタルツイン技術導入のコンサルティングなどを手掛ける。
  > 📌【いま】終値710円・直近5日+4.26%（材料未確認）
  > 📌【調子】➖横ばい（2/13）
  > 📌【水準】⚪妥当（4.0/7）— PER5.38倍・PEG—・52週4.2% ／ 💰単元7.1万円
  > 📌【戦略】発火日終値710円の指値。追撃禁止・SL671円。🔒実弾封印中（PL3紙ログ収集中）
- 546A Miraini Holdings Co., Ltd.｜changepoint🔔/changepoint🔔🔔｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜終値2,179｜💰21.8万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4375 Safie Inc.｜changepoint🔔/changepoint/changepoint🔔🔔｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値758｜💰7.6万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 3993 PKSHA Technology Inc.｜changepoint🔔/changepoint｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,922｜💰29.2万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中) ⚡材料後出し
## 📡常駐観測（sr_universe のみ）
- 5020 ENEOSホールディングス｜sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,205.5｜💰12.1万円｜—｜⚠日程不明 📐進捗 上振れ 65.3%
- 6594 ニデック｜sr_universe｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,129｜💰21.3万円｜—｜⚠日程不明
- 5802 住友電気工業｜sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,541.5｜💰15.4万円｜—｜⚠日程不明 📐進捗 上振れ 19.3%
- 7201 日産自動車｜sr_universe｜⚡好調｜🟢値頃｜PASS｜終値252.3｜💰2.5万円｜📡常駐観測（提案なし）｜⚠日程不明
  > 📌【業態】自動車大手。仏ルノー、三菱自と連合でグローバル展開。経営再建中。
  > 📌【いま】終値252.3円・直近5日+1.94%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】🟢値頃（5.0/7）— PER44.26倍・PEG—・52週11.0% ／ 💰単元2.5万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 7011 三菱重工業｜sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,464｜💰34.6万円｜—｜⚠日程不明 📐進捗 上振れ 11.2%
- 8830 住友不動産｜sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,688｜💰36.9万円｜—｜⚠日程不明
- 8267 イオン｜sr_universe｜⚡好調｜⚪妥当｜PASS｜終値1,138｜💰11.4万円｜📡常駐観測（提案なし）｜📋カルテ窓 01/13(残13営業日) 📐進捗 遅れ -10.8%
  > 📌【業態】総合小売大手。国内流通で首位。総合、食品スーパーが核、傘下に不動産・金融。
  > 📌【いま】終値1,138円・直近5日-2.86%（材料未確認）
  > 📌【調子】⚡好調（5/13）— ⚠進捗遅れ
  > 📌【水準】⚪妥当（3.0/7）— PER43.11倍・PEG2.230・52週2.8% ／ 💰単元11.4万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 5713 住友金属鉱山｜sr_universe｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値6,008｜💰60.1万円｜—｜⚠日程不明
- 9603 エイチ・アイ・エス｜sr_universe｜✅順調｜💎割安｜FAIL_INSEN｜終値911｜💰9.1万円｜—｜⚠日程不明
- 6301 小松製作所｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜終値6,109｜💰61.1万円｜—｜⚠日程不明
- 7012 川崎重工業｜sr_universe｜✅順調｜💎割安｜FAIL_UWAHIGE｜終値1,927.5｜💰19.3万円｜—｜⚠日程不明 📐進捗 上振れ 52.4%
- 6920 レーザーテック｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜終値39,250｜💰392.5万円｜—｜⚠日程不明 📐進捗 遅れ -21.7%
- 3289 東急不動産ホールディングス｜sr_universe｜➖横ばい｜🟢値頃｜PASS｜終値1,231｜💰12.3万円｜📡常駐観測（提案なし）｜⚠日程不明 📐進捗 遅れ -14.4%
  > 📌【業態】総合不動産大手。首都圏で住宅事業。商業ビルが収益源。リゾート開発、再エネ等。
  > 📌【いま】終値1,231円・直近5日+3.01%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— ⚠減速
  > 📌【水準】🟢値頃（5.0/7）— PER8.79倍・PEG0.985・52週17.0% ／ 💰単元12.3万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 8951 日本ビルファンド投資法人｜sr_universe｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値127,300｜💰12.7万円｜—｜⚠日程不明
- 7182 ゆうちょ銀行｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,802.5｜💰28.0万円｜—｜⚠日程不明
- 4519 中外製薬｜sr_universe｜取得不可｜⚪妥当｜PASS｜終値7,322｜💰73.2万円｜📡常駐観測（提案なし）｜⚠日程不明
  > 📌【業態】医薬品大手。ロシュ傘下で、タミフルなど拡大。抗がん、関節リウマチ剤が主力。
  > 📌【いま】終値7,322円・直近5日+2.29%（材料未確認）
  > 📌【調子】取得不可（—/13）— 🔼加速
  > 📌【水準】⚪妥当（3.0/7）— PER—倍・PEG—・52週28.5% ／ 💰単元73.2万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 7741 HOYA｜sr_universe｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_INSEN｜終値24,955｜💰249.6万円｜—｜⚠日程不明
- 8031 三井物産｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値4,775｜💰47.8万円｜—｜⚠日程不明
- 8306 三菱UFJフィナンシャル・グループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値3,042｜💰30.4万円｜—｜⚠日程不明
- 8316 三井住友フィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値2,971.5｜💰29.7万円｜—｜⚠日程不明
- 8411 みずほフィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値7,556｜💰75.6万円｜—｜⚠日程不明
- 8591 オリックス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値5,309｜💰53.1万円｜—｜⚠日程不明
- 8601 大和証券グループ本社｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,697｜💰17.0万円｜—｜⚠日程不明
- 8604 野村ホールディングス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,409｜💰14.1万円｜—｜⚠日程不明
## その他（分類不明）
- 該当なし
## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 141A TRIAL Holdings.Inc.｜FAIL_INSEN｜15:30 第三者割当による第20回新株予約権の行使価額等の確定に関するお知らせ
- 212A FIT EASY Inc.｜PASS｜15:30 代表取締役の異動（追加）に関するお知らせ
- 2502 アサヒグループホールディングス｜FAIL_UWAHIGE｜17:00 （開示事項の変更）Diageo社の東アフリカ事業の株式取得日程に関するお知らせ
- 277A WAO Holdings Inc.｜FAIL_UWAHIGE｜15:30 海外子会社設立に関するお知らせ
- 3038 Kobe Bussan Co., Ltd.｜FAIL_UWAHIGE｜15:30 連結子会社間の合併（簡易合併・略式合併）及び商号変更に関するお知らせ
- 3496 AZOOM CO.,LTD｜FAIL_INSEN｜15:32 コーポレート・ガバナンスに関する報告書 2026/12/22
- 3563 FOOD & LIFE COMPANIES｜PASS｜16:00 従業員に対するストックオプションの付与に関するお知らせ
- 3993 PKSHA Technology Inc.｜FAIL_INSEN｜17:30 （変更）法定事前開示書類（合併）（株式会社PKSHA Associates、株式会社PKSHA Infinity）
- 4272 Nippon Kayaku Co., Ltd.｜FAIL_INSEN｜17:00 2027年3月期第3四半期決算短信の開示延期に関するお知らせ
- 4324 Dentsu Group Inc.｜PASS｜15:45 連結子会社からの配当金受領に関するお知らせ
- 4417 Global Security Experts Inc.｜FAIL_INSEN｜15:30 オムロン デジタル株式会社との業務提携に関するお知らせ
- 4418 Japan Data Science Consortium Co Ltd.｜FAIL_INSEN｜17:00 臨時株主総会開催日及び付議議案の決定に関するお知らせ
- 4441 Tobila Systems, Inc.｜PASS｜15:30 法人向け詐欺メール・SMS訓練サービス「サギトレ」をアップデート SCS評価制度に向けた新教材など、5項目を追加・拡充
- 4716 日本オラクル｜FAIL_UWAHIGE｜15:30 2027年5月期第2四半期決算短信〔日本基準〕(非連結)
- 4776 Cybozu, Inc.｜FAIL_INSEN｜15:30 2026年11月度 月次売上高推移のお知らせ
- 7013 IHI｜FAIL_UWAHIGE｜15:30 主要株主の異動に関するお知らせ
- 7047 PORT INC.｜FAIL_INSEN｜16:30 株式会社エネリンクの株式取得（連結子会社化）及び資金の借入に関するお知らせ
- 7550 ゼンショーホールディングス｜FAIL_UWAHIGE｜10:55 当社連結子会社(株式会社ココスジャパン)における不正アクセスによる個人情報漏えいに関するお詫びとお知らせ
- 7581 サイゼリヤ｜FAIL_INSEN｜15:30 譲渡制限付株式報酬としての自己株式の処分の払込完了に関するお知らせ
- 9202 ANAホールディングス｜PASS｜15:30 株式会社リージョナルプラスウイングスの株式交換による完全子会社化の日程変更に関するお知らせ
- 9823 Mammy Mart Holdings Corporation｜FAIL_INSEN｜15:30 支配株主等に関する事項について
- 9828 Genki Global Dining Concepts Corp｜PASS｜17:00 資金の借入れ（借換え）および 財務上の特約が付された金銭消費貸借契約の締結に関するお知らせ
## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&page=1〜35（12/21 20:41 以降〜本日実行時点の掲載分 518件）・フォールバックなし・①-9へ引き渡し 1件
- 📊 4716 日本オラクル｜12-22 15:30｜2027年5月期第2四半期決算短信〔日本基準〕(非連結)
- 👥 7013 ＩＨＩ｜12-22 15:30｜主要株主の異動に関するお知らせ
- 📦 4417 Ｇセキュリ｜12-22 15:30｜オムロン デジタル株式会社との業務提携に関するお知らせ
- 📌 9166 ＧＥＮＤＡ｜12-22 08:30｜「鋼の錬金術師」のぬいぐるみ景品を北米拠点にて展開開始
- 📌 656A オルガナイズ｜12-22 08:30｜Notice Regarding the Strengthening of the Group Management Structure
- 📌 656A オルガナイズ｜12-22 08:30｜グループ経営体制の強化に関するお知らせ
- 📌 4071 ＰＡコンサル｜12-22 08:59｜タレントパレット、社員のスキル情報の質と鮮度を高める「AIスキル判定機能」 の提供を開始
- 📌 4933 Ｉｎｅ｜12-22 09:45｜（訂正）「臨時株主総会招集のための基準日設定に関するお知らせ」の一部訂正について
- 📌 4343 イオンファン｜12-22 10:30｜NHK Eテレ『みいつけた！』のプライズが当社オリジナルで登場！「おしゃべりマスコット２」など 12月25日（金）よりモリーーファンタジー・PALOにて展開
- 📌 4343 イオンファン｜12-22 10:30｜愛知県名古屋市ありさちゃんの夢「エレクトーンの楽しさをみんなに伝えたい！」が実現 憧れのエレクトーンプレイヤー山崎雅也さんと夢の共演
- 📌 7550 ゼンショＨＤ｜12-22 10:55｜当社連結子会社(株式会社ココスジャパン)における不正アクセスによる個人情報漏えいに関するお詫びとお知らせ
- 📌 9627 アインＨＤ｜12-22 11:00｜にいがたSTOP高血圧プロジェクトへの参画について
- 📌 146A コロンビア｜12-22 11:30｜Concept Kとの協業により既存マンションを中長期滞在向けレジデンスへ転換「KYO RESIDENCE 白金」開発に関するお知らせ
- 📌 4343 イオンファン｜12-22 11:30｜『モンチッチ』と『ベビチッチ』の限定プライズが登場！「モンチッチ＆ベビチッチ コスメシリーズ」を12月25日（金）よりモーリーファンタジー・PALOにて展開
- 📌 147A ソラコム｜12-22 12:00｜IR Agentsによる取材記事公開のお知らせ
- 📌 8544 京葉銀｜12-22 14:00｜(Progress of Disclosure Matters) Notice Concerning the Acquisition of Additional Shares of Consolidated Subsidiaries
- 📌 8544 京葉銀｜12-22 14:00｜（開示事項の経過）連結子会社の株式の追加取得による完全子会社化に関する譲渡契約締結のお知らせ
- 📌 6877 ＯＢＡＲＡＧ｜12-22 14:06｜コーポレート・ガバナンスに関する報告書 2026/12/22
- 📌 4716 日本オラクル｜12-22 15:30｜Supplemental Information/2nd Quarter(Interim Period),Fiscal Year Ending May 2027(FY27) Business Results
- 📌 4716 日本オラクル｜12-22 15:30｜Flash Report for the 2nd Quarter (Interim Period) of Fiscal Year Ending May 31, 2027
- 📌 4716 日本オラクル｜12-22 15:30｜Summary of Financial Results for the 2nd Quarter (Interim Period) 2027
- 📌 4716 日本オラクル｜12-22 15:30｜2027年5月期(FY27)第2四半期　業績補足資料
- 📌 9202 ＡＮＡＨＤ｜12-22 15:30｜Notice Regarding Change in Schedule for Making RegionalPlus Wings Corp. a Wholly Owned Subsidiary through a Share Exchange
- 📌 9202 ＡＮＡＨＤ｜12-22 15:30｜株式会社リージョナルプラスウイングスの株式交換による完全子会社化の日程変更に関するお知らせ
- 📌 7013 ＩＨＩ｜12-22 15:30｜Notice Concerning Change of Major Shareholder
- 📌 141A トライアル｜12-22 15:30｜Notice Regarding Determination of the Exercise Price and Other Terms of the 20th Series Share Acquisition Rights Through a Third-Party Allotment
- 📌 141A トライアル｜12-22 15:30｜Notice Regarding Determination of the Date of and Matters to Be Submitted to the Extraordinary General Meeting
- 📌 141A トライアル｜12-22 15:30｜第三者割当による第20回新株予約権の行使価額等の確定に関するお知らせ
- 📌 141A トライアル｜12-22 15:30｜臨時株主総会開催日及び付議議案の決定に関するお知らせ
- 📌 212A ＦＥＡＳＹ｜12-22 15:30｜Notice Regarding Change (Addition) of Representative Director
- 📌 212A ＦＥＡＳＹ｜12-22 15:30｜代表取締役の異動（追加）に関するお知らせ
- 📌 7581 サイゼリヤ｜12-22 15:30｜Announcement of the Completion of Payment regarding the Disposal of Treasury Stock as Restricted Stock Units
- 📌 7581 サイゼリヤ｜12-22 15:30｜譲渡制限付株式報酬としての自己株式の処分の払込完了に関するお知らせ
- 📌 3038 神戸物産｜12-22 15:30｜連結子会社間の合併（簡易合併・略式合併）及び商号変更に関するお知らせ
- 📌 3038 神戸物産｜12-22 15:30｜2026年11月度　月次IRニュース
- 📌 3038 神戸物産｜12-22 15:30｜Announcement Concerning Absorption-type Merger between Consolidated Subsidiaries (Simplified Merger and Short-Form Merger) and Change of Trade Name
- 📌 3038 神戸物産｜12-22 15:30｜Monthly Performance for November 2026
- 📌 4776 サイボウズ｜12-22 15:30｜Notice of Monthly Sales Trends for November 2026
- 📌 4776 サイボウズ｜12-22 15:30｜2026年11月度 月次売上高推移のお知らせ
- 📌 9823 マミーマート｜12-22 15:30｜支配株主等に関する事項について
- 📌 4441 トビラシステ｜12-22 15:30｜法人向け詐欺メール・SMS訓練サービス「サギトレ」をアップデート SCS評価制度に向けた新教材など、5項目を追加・拡充
- 📌 3563 Ｆ＆ＬＣ｜12-22 15:30｜Our View, Policy, Etc. Concerning Reduction of Investment Unit
- 📌 3563 Ｆ＆ＬＣ｜12-22 15:30｜投資単位の引下げに関する考え方及び方針等について
- 📌 277A ＷＡＯＨＤ｜12-22 15:30｜Notice Regarding Establishment of an Overseas Subsidiary
- 📌 277A ＷＡＯＨＤ｜12-22 15:30｜海外子会社設立に関するお知らせ
- 📌 3496 アズーム｜12-22 15:30｜Notice Concerning Receipt of Dividends from Consolidated Subsidiaries
- 📌 3496 アズーム｜12-22 15:30｜連結子会社からの配当金受領に関するお知らせ
- 📌 3496 アズーム｜12-22 15:32｜コーポレート・ガバナンスに関する報告書 2026/12/22
- 📌 7550 ゼンショＨＤ｜12-22 15:40｜Apology and Notice Concerning Leakage of Personal Information Due to Unauthorized Access at Consolidated Subsidiary (Coco’s Japan Co., Ltd.)
- 📌 4324 電通グループ｜12-22 15:45｜Notice Regarding Receipt of Dividends from Consolidated Subsidiaries
- 📌 4324 電通グループ｜12-22 15:45｜連結子会社からの配当金受領に関するお知らせ
- 📌 3563 Ｆ＆ＬＣ｜12-22 16:00｜Granting of Stock Options for Employees
- 📌 3563 Ｆ＆ＬＣ｜12-22 16:00｜従業員に対するストックオプションの付与に関するお知らせ
- 📌 7047 ポート｜12-22 16:30｜株式会社エネリンクの株式取得（連結子会社化）及び資金の借入に関する補足説明資料
- 📌 7047 ポート｜12-22 16:30｜株式会社エネリンクの株式取得（連結子会社化）及び資金の借入に関するお知らせ
- 📌 4272 日化薬｜12-22 17:00｜Notice of Postponement of Disclosure of Financial Results for the Third Quarter of the Fiscal Year Ending March 31, 2027
- 📌 4272 日化薬｜12-22 17:00｜2027年3月期第3四半期決算短信の開示延期に関するお知らせ
- 📌 4418 ＪＤＳＣ｜12-22 17:00｜臨時株主総会開催日及び付議議案の決定に関するお知らせ
- 📌 2502 アサヒ｜12-22 17:00｜(Change in Disclosed Matters) Notice Regarding Closing of Share Acquisition of Diageo plc’s Businesses in East Africa
- 📌 2502 アサヒ｜12-22 17:00｜（開示事項の変更）Diageo社の東アフリカ事業の株式取得日程に関するお知らせ
- 📌 9828 ゲンキＧＤＣ｜12-22 17:00｜資金の借入れ（借換え）および 財務上の特約が付された金銭消費貸借契約の締結に関するお知らせ
- 📌 3993 パークシャ｜12-22 17:30｜（変更）法定事前開示書類（合併）（株式会社PKSHA Associates、株式会社PKSHA Infinity）
## 総当りゲート
- **5手法・スキャン**（254）
  - PASS 58: 6570 656A 212A 4286 7318 9211 5892 558A 4441 7261 3116 9536 3291 9024 3880 8966 2433 4506 4324 319A 7747 1961 6505 6367 1982 5411 7267 4307 4502 7832 4568 8802 9202 8801 8766 5401 3382 9861 3028 2809 1878 3087 2229 2702 2801 9532 9021 2810 3091 3397 4927 417A 8227 3563 9887 3088 9936 4704
  - FAIL_UWAHIGE 73: 6167 3475 135A 6418 6071 146A 9556 4771 1435 7678 7409 4477 5136 277A 4259 618A 1960 4175 5741 3186 7550 4887 9069 4784 3279 2726 4527 9627 3038 4751 6463 3086 6460 9008 7821 4755 9434 1969 1980 6701 9501 9960 9432 6723 7013 4684 1801 7203 9020 9201 1812 8952 4716 3391 3197 8804 8252 2269 9616 9531 2875 4912 7649 9948 8276 9042 2502 3003 9064 3050 9041 9022 2002
  - FAIL_INSEN 123: 3374 6998 7480 6862 4238 5027 421A 4434 6264 8704 3915 5537 147A 3675 286A 4377 4053 3556 4058 6387 3496 8151 7047 9560 3798 4743 3560 150A 7685 8346 3498 4188 8386 8393 7956 7545 8919 2782 9621 7564 3769 8022 8233 6877 8923 4272 6080 9336 6412 3349 3097 4776 3099 9843 2685 4967 7337 7381 7389 5831 8304 8359 8399 8544 9166 8358 8600 7173 8616 8698 3131 9308 446A 460A 3994 5218 4063 4658 9433 6861 4062 6857 8035 7433 6613 6762 6981 7735 6758 6988 6501 2802 6146 9984 3407 4452 9983 8309 6963 4005 5367 4661 1605 8795 2914 4478 4689 8058 4680 8282 3092 8113 2587 2670 9602 7419 2730 7581 2503 8218 7630 3048 8194
- **グランビル**（125）
  - PASS 26: 4587 2678 6013 4023 9828 9302 5013 1925 7239 2267 2432 8425 3765 9344 8410 6238 3661 338A 8200 8179 436A 7504 6184 6638 3843 3077
  - PASS_DOJI 2: 2805 8255
  - FAIL_UWAHIGE 46: 4100 6482 8697 1945 7944 9075 8803 1941 6473 2429 6371 3486 2206 4888 1417 1820 9890 1928 3231 1860 9031 8273 2001 8253 5101 4611 3864 4544 1762 4228 6533 8153 2820 3399 4343 2004 8163 3182 3932 7616 2207 3753 3377 7083 4840 3845
  - FAIL_INSEN 51: 7995 3205 6315 4027 4406 8012 141A 3569 3479 9882 8103 7716 6284 7988 9823 5461 9003 4041 7745 7984 6328 4914 4994 3053 7846 8173 4919 153A 6730 456A 4417 2602 7976 7085 4972 9470 4418 9678 3762 7128 6196 3401 4933 7360 4616 4431 4052 4849 8070 4192 8541
- **変化点**（18）
  - PASS 3: 7695 4180 339A
  - FAIL_UWAHIGE 5: 5590 593A 4498 218A 4375
  - FAIL_INSEN 10: 265A 6254 4187 4368 6136 8084 9218 4071 546A 3993
- **常駐観測**（24）
  - PASS 4: 7201 8267 3289 4519
  - FAIL_UWAHIGE 7: 6594 7011 8830 7012 8951 8316 8411
  - FAIL_INSEN 13: 5020 5802 5713 9603 6301 6920 7182 7741 8031 8306 8591 8601 8604
- 除籍（first_seen から30暦日超・SBIグループ登録解除候補）0件
## 機械詳細
- 評価 421（pool 421＋前夜提案のみ 0）・SKIP 0・log 追記 1件
- 判定: PASS 91／PASS_DOJI 2／FAIL_UWAHIGE 131／FAIL_INSEN 197／SKIP 0・1306 取得 可（12/21 のみ補完・TOPIX 20日 +4.14%・5日 +3.49%）
- 候補収集: {'kenmo_momentum': 18, 'kenmo_newhigh': 2, 'choruko_reversal': 26, 'stf_kakuhen': 5, 'tenbagger_x': 0, 'watch_bottoming': 0, 'value_gap': 0, 'ai_momentum': 5, 'ai_reversal': 2, 'sr_momentum': 7, 'sr_reversal': 3, 'dm_momentum': 7, 'dm_reversal': 16, 'an_momentum': 0, 'an_reversal': 0, 'granville_tenkan': 10, 'granville_oshime': 10, 'granville_rebound': 0, 'changepoint': 6}・新規 16・除籍 0・30日超の再指名で first_seen 再設定 0・未マージPR由来 0（直近24時間の他ブランチはすべて main に反映済み）・熟成由来 0件
- 常駐観測のみの銘柄の last_seen は前夜までと同じく更新していない（更新すると指名の鮮度と nominations の意味が変わるため）
- ヘッドライン: PASS 全 93 件に付与（抜粋なし）・通知抜粋 10件（ラウンドロビン method3/ai3/granville2/changepoint2/不明0）
- gate_history: gate_history/2026-12-22.json 新規作成（verdicts 421／nominations 107（新規 16／再指名 91））
- grades.json 1299銘柄/789KB・業種別PER中央値 30業種（母数不足 5）・spm 付与 1239件
- method_score 保持 92件／null 329件
- kabutan 新規取得: 決算ページ 100件・トップページ 16件（静的層 1・業態 15・業種埋め戻し 0）・50件上限の打ち切り 0
- profile_cache 総数 1274・本夜追加 15・業種未付与の残り 1件・業態「未取得」で出た件数 0
- earnings_log 総数 535／本夜追記 1／リターン補完 8／日足が無く補完不可 280・gyoseki history 退避 1
- pool_bars.json 423銘柄/356KB（1306 含む）
- 鮮度ゲート: 鮮度切れ除外 14件・nom_age分布 0-2:181/3-10:121/11+:119・last_seen欠損 0件
- 記録の凍結: verdicts 421＝評価 421・業種 付与済み421／未付与0
- トレンド文脈: ctx 合致60／不一致122／レンジ211／判定不能28・PASS のうち ctx 合致 16件・形態が付いた銘柄 200件
- 3日ルール: 判定3銘柄・streak≥3 0・streak=2 1・判定不可0
- 開示の分類別件数: {'📊': 1, '👥': 1, '📦': 1, '📌': 59}・⚡材料後出し 22件
- 権利情報: rights_cache 総数 669・本夜 配当更新 43件／優待取得 0件（優待ページが取得拒否のため 1件で打ち切り）・不明のまま
- 次回決算日: 付与 241件（一覧 138/個別 103）／未発表 1061件・前年同期発表日 付与 880件・earnings_calendar.json 1302銘柄/208KB（目安200KB超・前夜も205KB。過去発表日の本数は減らしていない）
- 📑指数: ix 付与 プール66件（out57/in9）・提案8件
- STEP 4.8 週末ブリーフ: スキップ（week_open=false）
- master.json 変更行数: +10856/-9537
