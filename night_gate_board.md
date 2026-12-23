# 夜間ゲート 2026-12-23
## サマリー
- 評価 434 / PASS 54（PASS_DOJI 0）/ 発注可能提案 32件・選抜 6件 / 市場: 軟調（2026-12-23）
- 実行モード: 通常（本日 2026-12-23 水 営業日）/ base_day 2026-12-23 / week_open false（翌営業日 2026-12-24 木）
- 📆 翌営業日 12/24: なし（T+2 12/25: なし）
- 📑指数: 低減対象 提案8件／PASS9件／プール61件・新規採用 9件（index_flags 2026-10-07 公表分）・次の低減日 01/29 第2/8（あと24営業日・10営業日超先のため予告なし）
- 候補収集: 手法・枠・スキャン 102件・新規指名 31・除籍 0
- 変化点の枝の停止: 変化点だけの銘柄 18件をプールから外し、ほかの手法も持つ 17件は変化点の印だけを外した
- 業績グレード: 再計算 1436 次回決算日経過（🔥絶好調→🔥絶好調 10/13）・7740 100日以上前（✅順調→⚡好調 5/13）。値頃感は PASS/PASS_DOJI を当日終値で再計算（results のみ）
- 日足の補足: TOPIX 基準（1306）の 12/21 の足が取得元で欠損していたため、前夜の記録値で補って相対強弱を計算（他銘柄に欠損なし）
## 検証結果
- V1: ✅ proposals 32＝results entry_price 32＝通知の提案 32・模擬行 0（停止中）
- V2: ✅ PASS+DOJI 54＝提案 32＋除外 17＋常駐観測 5・order_status null 0件
- V3: ✅ code重複 0件
- V4: ✅ 既存 static 変更 0件（新規 0件）
- V5: ✅ 変更キー ['earnings_log', 'gyoseki_cache', 'night_gate', 'pipeline', 'profile_cache', 'rights_cache']・night_gate 内 ['pool', 'results', 'log', 'recalc_queue']・pipeline は runs.night_gate のみ
- V6: ✅ 絵文字不整合 0件
- V9: ✅ gate_history/2026-12-23.json 新規作成・verdicts/nominations 除き night_gate_today.json と完全一致
- V10: ✅ base_day すべて 2026-12-23（模擬テンプレは停止中のため除く）
- V11: ✅ master.json +11228/-10510（W=2 往復一致・.new 経由で差し替え）・上限70,000行以内
- V12: ✅ proposals と results の順序一致（STEP 5.2(1) のキー。模擬テンプレは停止中）
- V13: ✅ grades 1305銘柄/793KB ≤800KB・20キー/型/nx一致/業種中央値再計算 True・ix 260
- V14: ✅ 出所不明/写し違い 0・保持 88件 {'kenmo_momentum': 16, 'stf_kakuhen': 4, 'kenmo_newhigh': 2, 'granville_tenkan': 4, 'choruko_reversal': 30, 'sr_reversal': 5, 'ai_momentum': 1, 'ai_reversal': 3, 'dm_reversal': 16, 'granville_oshime': 6, 'granville_rebound': 1}／null 346件
- V15: ✅ PASS 54件中 54件付与・5キー・組み立て不具合 0件（業績グレードの値そのものが「取得不可」のもの 6件）
- V16: ✅ 📊 当夜 0件・本夜追記 0・history最大 3・earnings_log 535件
- V17: ✅ pool_bars 454銘柄・先読みゼロ・保有3銘柄すべて収録・3日ルール 判定 3件
- V18: ✅ 鮮度切れ 12件すべて nom_age>10・誤除外0・全件 nom_age 保持
- V19: ✅ verdicts 437＝評価 437（プール 434＋前夜提案のみ 3）・12要素/ctx（判定不能 26件）・nominations 98＝last_seen==base_day・profile 既存書換 0
- V20: ✅ 1306銘柄・nx非null 235（一覧 137/個別 98）・hist有 1243・pxd 884・208KB・出典文字列なし
- V21: ✅ recent_pass 506銘柄・出所あり・当夜提案全件含む・保有情報不使用（保有のみ銘柄の混入 0件）
- V22: ✅ PASS_DOJI 0件 規則どおり・⏸位置不適 4件の条件成立/誤通過0・トラップ整合・RS20 付与 434/434・RSタグ整合
- 選抜: ✅ 提案 32件のうち 6件（見ている銘柄 2・上位 4: {'momentum': 2, 'reversal': 2}）・外す枝だけの提案 4件は一覧に残り上位に入っていない・提案件数は選抜の前後で同じ
- 変化点: ✅ 変化点ウォッチからの収集 0件・プールから外した 18件・branch から外した 17件・changepoint 型の提案 0件
- V7: ✅ 必須セクション存在（week_open=false のため📅今週のカタリストは対象外）
- V8: 停止中（模擬テンプレの生成停止）
- 公開物: ✅ 保有のみ銘柄のコード混入 0件・保有語 0件
## 保有アラート
- 保有3銘柄・アラート10件（詳細は通知）
## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 506・日程不明（❓）453・🚨1／📉1／⏰6／📋39（保有情報は使っていない）
- 🚨決算直前 12/24(残1営業日) 8276 平和堂｜最後の提案 12/14（momentum 2668・✅即時可）｜当夜 FAIL_UWAHIGE
- 📉決算反応日 12/22 4716 日本オラクル｜最後の提案 12/17（momentum 10875・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/25(残2営業日) 3086 J.フロント リテイリング｜最後の提案 12/23（reversal 2930.5・✅即時可）｜当夜 PASS
- ⏰決算 12/25(残2営業日) 8233 Takashimaya Company, Limited｜最後の提案 12/21（reversal 1977.5・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/25(残2営業日) 7545 Nishimatsuya Chain Co., Ltd.｜最後の提案 12/18（reversal 1759・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/25(残2営業日) 6264 Marumae Co., Ltd.｜最後の提案 12/17（momentum 1516・⏸位置不適(52週 25.8%)）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/28(残3営業日) 2685 AND ST HD Co.Ltd.｜最後の提案 12/14（reversal 2963・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/25(残2営業日) 7630 壱番屋｜最後の提案 12/07（momentum 1242・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/12(残11営業日) 3349 COSMOS Pharmaceutical Corporation｜最後の提案 12/23（reversal 5730・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/13(残12営業日) 3560 ほぼ日｜最後の提案 12/23（momentum 6870・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/13(残12営業日) 6505 東洋電機製造｜最後の提案 12/23（momentum 3380・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/12(残11営業日) 8273 Izumi Co., Ltd.｜最後の提案 12/23（momentum 999・⏸位置不適(25MA下 -0.02%)）｜当夜 PASS
- 📋カルテ窓 01/14(残13営業日) 2809 キユーピー｜最後の提案 12/22（momentum 4746・⏸位置不適(25MA下 -2.13%)）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 339A プログレス・テクノロジーズ グループ｜最後の提案 12/22（changepoint 710・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/18(残15営業日) 8966 HEIWA REAL ESTATE REIT Inc.｜最後の提案 12/22（reversal 122400・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 135A VRAIN Solution,Inc.｜最後の提案 12/21（momentum 3675・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/08(残10営業日) 3050 DCMホールディングス｜最後の提案 12/21（reversal 1577・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 3994 マネーフォワード｜最後の提案 12/21（momentum 6200・⏸位置不適(25MA下 -4.1%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残12営業日) 6136 OSG CORP｜最後の提案 12/21（changepoint 3445・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/12(残11営業日) 8194 ライフコーポレーション｜最後の提案 12/21（reversal 2704・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残13営業日) 9560 PROGRIT, Inc.｜最後の提案 12/21（momentum 1021・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 9983 ファーストリテイリング｜最後の提案 12/21（momentum 77780・⏸位置不適(25MA下 -4.1%)）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/12(残11営業日) 2726 PAL GROUP Holdings Co., Ltd.｜最後の提案 12/18（reversal 1350・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 3087 ドトール・日レスホールディングス｜最後の提案 12/18（momentum 4265・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/18(残15営業日) 3279 Activia Properties, Inc.｜最後の提案 12/18（reversal 127700・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 3479 TKP Corporation｜最後の提案 12/18（momentum 2032・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 4434 Serverworks Co., Ltd.｜最後の提案 12/18（momentum 3305・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 9602 東宝｜最後の提案 12/18（momentum 1877・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 3915 TerraSky Co., Ltd.｜最後の提案 12/17（momentum 2151・⏸位置不適(52週 29.5%)）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残12営業日) 4343 AEON Fantasy Co.,LTD.｜最後の提案 12/17（oshime 3160・⏳待機: 到達まで乖離-9.3%）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 618A KOMPEITO Inc.｜最後の提案 12/17（momentum 1754・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残12営業日) 7581 サイゼリヤ｜最後の提案 12/17（reversal 8280・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 4616 Kawakami Paint Mfg.Co.,Ltd.｜最後の提案 12/15（reversal 1000・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残12営業日) 3048 Bic Camera Inc.｜最後の提案 12/14（reversal 1748.5・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残13営業日) 3498 Kasumigaseki Capital Co., Ltd.｜最後の提案 12/14（reversal 6180・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残12営業日) 7360 ONDECK Co., Ltd.｜最後の提案 12/14（reversal 874・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残12営業日) 3377 BIKE-O & Co., Ltd.｜最後の提案 12/11（reversal 434・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/08(残10営業日) 3391 Tsuruha Holdings Inc.｜最後の提案 12/11（reversal 2520・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残13営業日) 3697 SHIFT, Inc.｜最後の提案 12/10（oshime 1143・⏳待機: 到達まで乖離-9.9%）｜当夜 評価外
- 📋カルテ窓 01/12(残11営業日) 7713 Sigma Koki Co., Ltd.｜最後の提案 12/09（reversal 2762・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/13(残12営業日) 6432 Takeuchi Mfg.Co., Ltd.｜最後の提案 12/08（reversal 7040・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/14(残13営業日) 6474 Nachi-Fujikoshi Corp.｜最後の提案 12/08（reversal 984・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/14(残13営業日) 3547 UNISIA HOLDINGS CO.｜最後の提案 12/04（oshime 1931・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/12(残11営業日) 7516 コーナン商事｜最後の提案 12/04（reversal 4900・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/13(残12営業日) 3077 Horiifoodservice Co., Ltd.｜最後の提案 12/03（reversal 1010・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/13(残12営業日) 5246 ＥＬＥＭＥＮＴＳ｜最後の提案 12/03（momentum 894・⏸位置不適(25MA下 -0.37%)）｜当夜 評価外
- 📋カルテ窓 01/15(残14営業日) 7083 AHC Group Inc｜最後の提案 12/03（reversal 1080・✅即時可）｜当夜 FAIL_INSEN
- ⏰❓未発表（直近 10/08 発表済み・前年は次回を 01/07 に発表。前年実績では近い・会社の日程は未確認） 9861 吉野家ホールディングス｜最後の提案 12/22（momentum 4989・⏸位置不適(25MA下 -0.26%)）｜当夜 FAIL_INSEN
## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-12-22 の提案 59件 → 約定 41・不約定 18・判定不能 0（判定日 12/23 の足）
- 約定 6570 Kyowa Corporation Co. Ltd.｜momentum 3595 → 約定 3595・終値 3720.0（+3.48%）
- 約定 656A Allganize Holdings,Inc.｜momentum 1299 → 約定 1299・終値 1316.0（+1.31%）
- 約定 4286 CL Holdings Inc.｜momentum 2046 → 約定 2046・終値 2111.0（+3.18%）
- 約定 9536 SAIBU GAS HOLDINGS CO. LTD.｜reversal 2713 → 約定 2713・終値 2727.0（+0.52%）
- 約定 9024 Seibu Holdings, Inc.｜reversal 3594 → 約定 3594・終値 3558.0（-1.00%）
- 約定 8966 HEIWA REAL ESTATE REIT Inc.｜reversal 122400 → 約定 122400・終値 122100.0（-0.25%）
- 約定 2433 Hakuhodo Dy Holdings Incorporated｜reversal 1270.5 → 約定 1266.0・終値 1257.0（-0.71%）
- 約定 4506 Sumitomo Pharma Co.Ltd.｜reversal 1838 → 約定 1838・終値 1836.0（-0.11%）
- 約定 7747 アサヒインテック｜momentum 4201 → 約定 4201・終値 4158.0（-1.02%）
- 約定 6505 東洋電機製造｜momentum 3295 → 約定 3295・終値 3370.0（+2.28%）
- 約定 5411 JFEホールディングス｜momentum 1867.5 → 約定 1886.0・終値 1871.5（-0.77%）
- 約定 7267 本田技研工業｜momentum 1934 → 約定 1936.5・終値 1935.5（-0.05%）
- 約定 4502 武田薬品工業｜momentum 6994 → 約定 6999.0・終値 6920.0（-1.13%）
- 約定 7832 バンダイナムコホールディングス｜momentum 7344 → 約定 7394.0・終値 7233.0（-2.18%）
- 約定 4568 第一三共｜momentum 3010 → 約定 3037.0・終値 3010.0（-0.89%）
- 約定 8801 三井不動産｜momentum 1625 → 約定 1627.0・終値 1620.5（-0.40%）
- 約定 8766 東京海上ホールディングス｜momentum 582.1 → 約定 582.1・終値 579.4（-0.46%）
- 約定 5401 日本製鉄｜reversal 695 → 約定 695・終値 694.8（-0.03%）
- 約定 9861 吉野家ホールディングス｜momentum 4989 → 約定 4990.0・終値 4940.0（-1.00%）
- 約定 3028 アルペン｜momentum 2676 → 約定 2680.0・終値 2651.0（-1.08%）
- 約定 2809 キユーピー｜momentum 4746 → 約定 4750.0・終値 4696.0（-1.14%）
- 約定 1878 大東建託｜momentum 3462 → 約定 3462・終値 3427.0（-1.01%）
- 約定 2229 カルビー｜momentum 3423 → 約定 3425.0・終値 3405.0（-0.58%）
- 約定 9532 大阪ガス｜momentum 6152 → 約定 6162.0・終値 6200.0（+0.62%）
- 約定 9021 西日本旅客鉄道｜momentum 3317 → 約定 3329.0・終値 3290.0（-1.17%）
- 約定 2810 ハウス食品グループ本社｜momentum 4805 → 約定 4836.0・終値 4771.0（-1.34%）
- 約定 4927 ポーラ・オルビスホールディングス｜reversal 1412.5 → 約定 1412.5・終値 1405.0（-0.53%）
- 約定 9936 Ohsho Food Service Corp.｜reversal 2910 → 約定 2910・終値 2897.0（-0.45%）
- 約定 4704 トレンドマイクロ｜momentum 8141 → 約定 8141・終値 8018.0（-1.51%）
- 約定 6013 Takuma Co., Ltd.｜momentum 3510 → 約定 3510・終値 3475.0（-1.00%）
- 約定 4023 Kureha Corporation｜momentum 4280 → 約定 4280・終値 4300.0（+0.47%）
- 約定 9302 MITSUI-SOKO HOLDINGS Co., Ltd.｜momentum 3248 → 約定 3250.0・終値 3244.0（-0.18%）
- 約定 7239 TACHI-S Co., Ltd.｜momentum 2439 → 約定 2440.0・終値 2423.0（-0.70%）
- 約定 2267 Yakult Honsha Co., Ltd.｜momentum 2772 → 約定 2783.5・終値 2767.0（-0.59%）
- 約定 2805 S&B Foods Inc.｜momentum 7240 → 約定 7240・終値 7020.0（-3.04%）
- 約定 7504 Kohsoku Corporation｜oshime 5740 → 約定 5740・終値 5670.0（-1.22%）
- 約定 8255 Axial Retailing, Inc.｜momentum 1402 → 約定 1402・終値 1406.0（+0.29%）
- 約定 6184 Kamakura Shinsho, Ltd.｜reversal 559 → 約定 556.0・終値 557.0（+0.18%）
- 約定 7695 Reform Technology, Inc.｜changepoint 896 → 約定 896・終値 900.0（+0.45%）
- 約定 4180 Ａｐｐｉｅｒ｜changepoint 1398 → 約定 1385.0・終値 1390.0（+0.36%）
- 約定 339A プログレス・テクノロジーズ グループ｜changepoint 710 → 約定 710・終値 696.0（-1.97%）
- 不約定: 7318 9211 5892 558A 3116 3880 1961 1982 8802 3382 2801 2678 5013 9344 3661 338A 8179 3843
## 模擬テンプレ
停止中（2026年12月23日 から。提案の一覧は night_gate_today.json の proposals と、選抜の印 pick を参照）
## PASS内訳
- PASS 54件 = 提案 32件（✅即時可28／⏳待機・確認足待ち0／⏸位置不適4／⏸トラップ疑い0） + 常駐観測（提案なし）5件 + 除外 17件（型不一致5（うち十字線0）/材料後出し0/鮮度切れ12/その他0）
- 除外 6758 ソニーグループ｜⛔型不一致(既に支持帯以下)
- 除外 2730 Edion Corporation｜⛔型不一致(既に支持帯以下)
- 除外 3091 ブロンコビリー｜⛔型不一致(既に支持帯以下)
- 除外 8173 Joshin Corporation｜⛔型不一致(既に支持帯以下)
- 除外 7616 Colowide Co., Ltd.｜⛔型不一致(既に支持帯以下)
- 鮮度切れ（コード(nom_age)）: 3675(16) 7685(12) 3186(13) 7261(13) 8616(13) 5367(12) 8282(16) 3765(15) 3753(15) 3377(18) 6638(21) 3077(14)
- 常駐観測（提案なし）: 7201 7011 6301 7012 8604
- 前夜の提案にだけ載っていた銘柄（変化点の枝の停止でプール外）3件は、足の判定を履歴にだけ残し、提案にはしない: 7695(PASS) 4180(FAIL_UWAHIGE) 339A(FAIL_INSEN)
## 5手法銘柄
- 3374 Naigai Tec Corporation｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値1,911｜💰19.1万円｜—｜⚠日程不明 📐進捗 上振れ 59.0%
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値1,204｜💰12.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 63.9%
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値3,195｜💰31.9万円｜—｜⚠日程不明 📐進捗 上振れ 67.5%
- 6570 Kyowa Corporation Co. Ltd.｜granville_rebound/kenmo_momentum｜🚀確変｜🟢値頃｜PASS｜終値3,720｜💰37.2万円｜逆指値3730（上限3767.3） SL3501.5・乖離+0.3%｜✅即時可｜⚠日程不明 📐進捗 上振れ 28.1%｜☑選抜（上位）
  > 📌【業態】アミューズメント施設運営やゲーム機器の販売。業界、高シェア。長野から全国展開。
  > 📌【いま】終値3,720円・直近5日+11.04%（材料未確認）
  > 📌【調子】🚀確変（13/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER11.33倍・PEG0.126・52週67.7% ／ 💰単元37.2万円
  > 📌【戦略】当日高値超えの逆指値3730円で順張り参戦を検討。上限3767.3円・SL3501.5円目安
- 7480 Suzuden Corporation｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜終値3,790｜💰37.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6862 Minato Holdings Inc.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_UWAHIGE｜終値3,095｜💰30.9万円｜—｜⚠日程不明 📐進捗 上振れ 33.9%
- 4238 Miraial Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値1,951｜💰19.5万円｜—｜⚠日程不明 📐進捗 遅れ -30.2%
- 5027 AnyMind Group Inc.｜granville_rebound/kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値635｜💰6.3万円｜—｜⚠日程不明 📐進捗 上振れ 11.2%
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🚀確変｜⚪妥当｜PASS｜終値3,950｜💰39.5万円｜逆指値3975（上限4014.8） SL3731.8・乖離+0.6%｜✅即時可｜⚠日程不明
  > 📌【業態】サービス業（人材紹介・転職支援・コンサルティング関連）
  > 📌【いま】終値3,950円・直近5日+20.43%（材料未確認）
  > 📌【調子】🚀確変（11/13）
  > 📌【水準】⚪妥当（3.0/7）— PER16.82倍・PEG0.230・52週77.4% ／ 💰単元39.5万円
  > 📌【戦略】当日高値超えの逆指値3975円で順張り参戦を検討。上限4014.8円・SL3731.8円目安
- 4434 Serverworks Co., Ltd.｜kenmo_momentum/granville_oshime/kenmo_newhigh｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,215｜💰32.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残13営業日)
- 1436 GreenEnergy & Company｜kenmo_momentum｜🔥絶好調｜💎割安｜PASS｜終値1,090｜💰10.9万円｜逆指値1102（上限1113） SL1034.9・乖離+1.1%｜⏸位置不適(52週 23.7%)｜⚠日程不明
  > 📌【業態】太陽光発電設備が標準の戸建販売。クリーンエネルギー発電・投資事業が主力に。
  > 📌【いま】終値1,090円・直近5日+6.13%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）
  > 📌【水準】💎割安（7.0/7）— PER14.05倍・PEG0.278・52週23.7% ／ 💰単元10.9万円
  > 📌【戦略】当日高値超えの逆指値1102円で順張り参戦を検討。上限1113円・SL1034.9円目安
- 3475 Good Com Asset Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,033｜💰10.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,485｜💰14.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⏰決算 12/25(残2営業日)
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,244｜💰12.4万円｜—｜⚠日程不明 📐進捗 上振れ 44.7%
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,183｜💰21.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残13営業日) 📐進捗 上振れ 34.3%
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,535｜💰35.4万円｜—｜📋カルテ窓 01/14(残13営業日)
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,060｜💰30.6万円｜—｜⚠日程不明 📐進捗 上振れ 85.9%
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,629｜💰16.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 37.3%
- 656A Allganize Holdings,Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,316｜💰13.2万円｜—｜⚠日程不明
- 212A FIT EASY Inc.｜kenmo_momentum/stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,475｜💰34.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4286 CL Holdings Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,111｜💰21.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 147A SORACOM,INC.｜kenmo_momentum/granville_tenkan｜🔥絶好調｜🟡やや割高｜PASS｜終値1,121｜💰11.2万円｜逆指値1122（上限1133.2） SL1053.7・乖離+0.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 17.7%
  > 📌【業態】KDDI系。スマホSIMカードを基にしたIoTプラットフォーム「SORACOM」の開発・提供。
  > 📌【いま】終値1,121円・直近5日+4.77%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— 🔼進捗先行
  > 📌【水準】🟡やや割高（2.0/7）— PER64.43倍・PEG1.704・52週55.5% ／ 💰単元11.2万円
  > 📌【戦略】当日高値超えの逆指値1122円で順張り参戦を検討。上限1133.2円・SL1053.7円目安
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜PASS｜終値525｜💰5.2万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 📐進捗 遅れ -80.0%
  > 📌【業態】ネットの市場調査からDX・マーケティング事業が主力に。世界市場へも展開。
  > 📌【いま】終値525円・直近5日-1.32%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— ⚠進捗遅れ
  > 📌【水準】💎割安（7.0/7）— PER7.47倍・PEG0.196・52週13.3% ／ 💰単元5.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 7318 SERENDIP HOLDINGS Co. Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値895｜💰8.9万円｜—｜⚠日程不明
- 9211 f-code Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,145｜💰11.4万円｜—｜⚠日程不明
- 286A EUCALIA Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値781｜💰7.8万円｜—｜⚠日程不明 📐進捗 遅れ -62.7%
- 6071 IBJ, Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値913｜💰9.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4377 Ｇ－ワンキャリア｜stf_kakuhen/granville_oshime/kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,642｜💰26.4万円｜—｜⚠日程不明 📐進捗 上振れ 15.9%
- 146A Columbia Works Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値3,170｜💰31.7万円｜—｜⚠日程不明 📐進捗 遅れ -32.2% ⚡材料後出し
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,768｜💰17.7万円｜—｜⚠日程不明
- 4771 F&M Co., Ltd.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,445｜💰34.5万円｜—｜⚠日程不明 📐進捗 上振れ 68.0%
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値583｜💰5.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 1435 robot home Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値178｜💰1.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 24.8%
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値841｜💰8.4万円｜—｜⚠日程不明
- 5892 yutori,Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,100｜💰21.0万円｜—｜⚠日程不明 📐進捗 上振れ 46.3%
- 4058 Toyokumo, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,050｜💰20.5万円｜—｜⚠日程不明 📐進捗 上振れ 16.9%
- 6387 SAMCO, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値6,740｜💰67.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 558A SQUEEZE Inc.｜kenmo_momentum｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値6,780｜💰67.8万円｜—｜⚠日程不明
- 7678 ASAKUMA CO.,LTD.｜granville_oshime/kenmo_momentum/kenmo_newhigh｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値4,595｜💰46.0万円｜—｜⚠日程不明 📐進捗 遅れ -19.9%
- 3496 AZOOM CO.,LTD｜kenmo_momentum｜⚡好調｜🟢値頃｜PASS｜終値4,105｜💰41.0万円｜逆指値4145（上限4186.4） SL3891.6・乖離+1.0%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】ビル駐車場のサブリースを展開。月極駐車場ポータルサイト「CarParking」運営も。
  > 📌【いま】終値4,105円・直近5日+11.10%・📌2026年定時株主総会決議ご通知
  > 📌【調子】⚡好調（6/13）
  > 📌【水準】🟢値頃（5.0/7）— PER18.42倍・PEG0.595・52週32.4% ／ 💰単元41.0万円
  > 📌【戦略】当日高値超えの逆指値4145円で順張り参戦を検討。上限4186.4円・SL3891.6円目安
- 8151 TOYO Corporation｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,946｜💰19.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 4477 BASE, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値315｜💰3.1万円｜—｜⚠日程不明
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,337｜💰13.4万円｜—｜⚠日程不明 📐進捗 遅れ -48.1%
- 7047 PORT INC.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,255｜💰12.6万円｜—｜⚠日程不明 📐進捗 遅れ -47.3%
- 277A WAO Holdings Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,617｜💰16.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残13営業日) 📐進捗 遅れ -20.7%
- 9560 PROGRIT, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値996｜💰10.0万円｜—｜📋カルテ窓 01/14(残13営業日) ⚡材料後出し
- 4441 Tobila Systems, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,508｜💰15.1万円｜—｜⚠日程不明 ⚡材料後出し
- 5136 tripla Co.,Ltd.｜kenmo_momentum/granville_oshime/stf_kakuhen/kenmo_newhigh｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,860｜💰28.6万円｜—｜⚠日程不明 ⚡材料後出し
- 3798 ULS Group Incorporated｜kenmo_momentum/granville_tenkan｜✅順調｜💎割安｜FAIL_INSEN｜終値522｜💰5.2万円｜—｜⚠日程不明 📐進捗 遅れ -12.6%
- 4743 ITFOR Inc.｜kenmo_momentum｜✅順調｜💎割安｜PASS｜終値1,600｜💰16.0万円｜逆指値1601（上限1617） SL1504・乖離+0.1%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.4%
  > 📌【業態】未取得（次回以降に取得）
  > 📌【いま】終値1,600円・直近5日+2.17%（材料未確認）
  > 📌【調子】✅順調（4/13）— ⚠進捗遅れ・⚠下期依存
  > 📌【水準】💎割安（6.0/7）— PER12.48倍・PEG0.598・52週30.7% ／ 💰単元16.0万円
  > 📌【戦略】当日高値超えの逆指値1601円で順張り参戦を検討。上限1617円・SL1504円目安
- 4259 ExaWizards Inc.｜kenmo_momentum｜取得不可｜⚪妥当｜FAIL_INSEN｜終値539｜💰5.4万円｜—｜⚠日程不明
- 618A KOMPEITO Inc.｜kenmo_momentum｜取得不可｜⚪妥当｜FAIL_INSEN｜終値1,678｜💰16.8万円｜—｜📋カルテ窓 01/14(残13営業日)
- 150A JSH Co.,Ltd.｜granville_rebound/kenmo_newhigh｜🔥絶好調｜⚪妥当｜PASS｜終値880｜💰8.8万円｜逆指値881（上限889.8） SL827.2・乖離+0.1%｜✅即時可｜⚠日程不明
  > 📌【業態】障がい者雇用支援の農園や訪問看護・診療サービスなどを手掛ける。
  > 📌【いま】終値880円・直近5日+19.24%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— ⚠進捗遅れ・🔼加速
  > 📌【水準】⚪妥当（4.0/7）— PER15.41倍・PEG0.028・52週94.8% ／ 💰単元8.8万円
  > 📌【戦略】当日高値超えの逆指値881円で順張り参戦を検討。上限889.8円・SL827.2円目安
- 3560 ほぼ日｜kenmo_newhigh｜🔥絶好調｜🔴過熱｜PASS｜終値6,860｜💰68.6万円｜逆指値6870（上限6938.7） SL6448.4・乖離+0.1%｜✅即時可｜📋カルテ窓 01/13(残12営業日) ⚠織り込み済みの可能性 ⚠1単元でリスク枠超過（42,160円）
  > 📌【業態】コピーライター糸井重里氏主宰「ほぼ日刊イトイ新聞」サイトが発展。企画商品を販売。
  > 📌【いま】終値6,860円・直近5日+19.10%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— ⚠進捗遅れ
  > 📌【水準】🔴過熱（0.0/7）— PER19.42倍・PEG6.116・52週100.0% ／ 💰単元68.6万円
  > 📌【戦略】当日高値超えの逆指値6870円で順張り参戦を検討。上限6938.7円・SL6448.4円目安／⚠1単元リスク42,160円（枠超過）
- 1960 Sanyo Engineering & Construction Inc.｜kenmo_newhigh｜⚡好調｜⚪妥当｜PASS｜終値2,086｜💰20.9万円｜逆指値2091（上限2111.9） SL1964.6・乖離+0.2%｜✅即時可｜⚠日程不明 📐進捗 上振れ 62.5%｜☑選抜（見ている銘柄）
  > 📌【業態】独立系の電気工事大手。電力・民間・公共に展開。海外工事でも実績。
  > 📌【いま】終値2,086円・直近5日+15.44%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 質注意・⚠下期依存・🔼加速・🔼進捗先行
  > 📌【水準】⚪妥当（3.0/7）— PER10.33倍・PEG0.764・52週99.5% ／ 💰単元20.9万円
  > 📌【戦略】当日高値超えの逆指値2091円で順張り参戦を検討。上限2111.9円・SL1964.6円目安
- 4175 ＣＯＬＹ｜kenmo_newhigh｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値2,993｜💰29.9万円｜—｜⚠日程不明
- 7685 BuySell Technologies Co., Ltd.｜choruko_reversal｜🚀確変｜💎割安｜PASS｜終値2,018｜💰20.2万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明
  > 📌【業態】出張買取を中心に多様なリユース商材の買取や販売。高額品などシニア向け強み。
  > 📌【いま】終値2,018円・直近5日+8.03%（材料未確認）
  > 📌【調子】🚀確変（11/13）
  > 📌【水準】💎割安（7.0/7）— PER12.74倍・PEG0.161・52週9.1% ／ 💰単元20.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値735｜💰7.3万円｜—｜⚠日程不明
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値5,920｜💰59.2万円｜—｜📋カルテ窓 01/14(残13営業日) ⚡材料後出し
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,680｜💰16.8万円｜—｜⚠日程不明 📐進捗 上振れ 12.4%
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜終値2,553｜💰25.5万円｜⛔提案なし(指名鮮度切れ 13営業日)｜
  > 📌【業態】中古車販売大手。東海から全国展開。車種別専門店や輸入新車販売店も。
  > 📌【いま】終値2,553円・直近5日+6.24%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）
  > 📌【水準】💎割安（6.0/7）— PER11.71倍・PEG0.309・52週13.1% ／ 💰単元25.5万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 4188 三菱ケミカルグループ｜sr_universe/choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,061｜💰10.6万円｜—｜⚠日程不明 📐進捗 遅れ -55.9%
- 7261 Mazda Motor Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜終値1,061.5｜💰10.6万円｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明
  > 📌【業態】自動車メーカー中堅。輸出比率高い。独自技術に特徴。トヨタと資本提携。
  > 📌【いま】終値1,061.5円・直近5日+6.18%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— 🔼加速
  > 📌【水準】💎割安（7.0/7）— PER7.44倍・PEG0.348・52週21.5% ／ 💰単元10.6万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,270｜💰22.7万円｜—｜⚠日程不明
- 8388 Awa Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,431｜💰14.3万円｜—｜⚠日程不明
- 8392 Oita Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,025｜💰20.2万円｜—｜⚠日程不明
- 8524 North Pacific Bank, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,011｜💰10.1万円｜—｜⚠日程不明
- 7550 ゼンショーホールディングス｜dm_momentum/choruko_reversal/dm_reversal｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値11,835｜💰118.3万円｜—｜⚠日程不明
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,961｜💰19.6万円｜—｜⚠日程不明
- 8344 Yamagata Bank, Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,305｜💰33.0万円｜—｜⚠日程不明 📐進捗 上振れ 19.2%
- 7956 Pigeon Corporation｜choruko_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値2,193｜💰21.9万円｜—｜⚠日程不明 📐進捗 上振れ 19.4%
- 3116 Toyota Boshoku Corp.｜choruko_reversal/sr_universe/sr_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,159｜💰21.6万円｜—｜⚠日程不明 📐進捗 遅れ -36.8%
- 4887 SAWAI GROUP HOLDINGS Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜PASS｜終値1,622｜💰16.2万円｜指値1622（終値指値） SL1493｜✅即時可｜⚠日程不明 📐進捗 遅れ -57.3%
  > 📌【業態】後発医薬品大手。生活習慣病治療剤、抗がん剤に強み。特許分析調査も。
  > 📌【いま】終値1,622円・直近5日+9.01%（材料未確認）
  > 📌【調子】⚡好調（6/13）— ⚠減速・⚠進捗遅れ
  > 📌【水準】💎割安（7.0/7）— PER13.70倍・PEG0.295・52週16.5% ／ 💰単元16.2万円
  > 📌【戦略】当日終値1622円の指値で反転を取りにいく。SL1493円（直近5日安値）
- 7545 Nishimatsuya Chain Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,760｜💰17.6万円｜—｜⏰決算 12/25(残2営業日) 📐進捗 遅れ -10.2%
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,667｜💰26.7万円｜—｜⚠日程不明 📐進捗 上振れ 14.5%
- 2782 Seria Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,545｜💰35.5万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 19.9%
- 9069 SENKO Group Holdings Co.Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,125｜💰21.2万円｜—｜⚠日程不明
- 9621 CTI Engineering Co., Ltd.｜granville_oshime/choruko_reversal/granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,185｜💰31.9万円｜—｜⚠日程不明
- 7740 Tamron Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜PASS｜終値1,163｜💰11.6万円｜指値1163（終値指値） SL1127｜✅即時可｜⚠日程不明｜☑選抜（上位）
  > 📌【業態】レンズ専業大手。一眼カメラ用交換レンズで世界的。OEMも展開。監視カメラ用強化。
  > 📌【いま】終値1,163円・直近5日-13.27%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】🟢値頃（5.0/7）— PER13.71倍・PEG1.272・52週33.0% ／ 💰単元11.6万円
  > 📌【戦略】当日終値1163円の指値で反転を取りにいく。SL1127円（直近5日安値）
- 9536 SAIBU GAS HOLDINGS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,727｜💰27.3万円｜—｜⚠日程不明
- 4784 GMO internet,Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜PASS｜終値333｜💰3.3万円｜指値333（終値指値） SL302｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 16.8%
  > 📌【業態】GMOグループ再編でネットインフラ事業が主力に。ネット広告代理やネットメディアも継続。
  > 📌【いま】終値333円・直近5日+7.77%（材料未確認）
  > 📌【調子】⚡好調（5/13）— ⚠減速・🔼進捗先行
  > 📌【水準】⚪妥当（4.2/7）— PER17.16倍・PEG1.897・52週3.8% ／ 💰単元3.3万円
  > 📌【戦略】当日終値333円の指値で反転を取りにいく。SL302円（直近5日安値）
- 7564 Workman Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,950｜💰49.5万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 21.4%
- 7350 Okinawa Financial Group, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値6,000｜💰60.0万円｜—｜⚠日程不明
- 8022 Mizuno Corporation｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,785｜💰37.9万円｜—｜⚠日程不明
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値7,860｜💰78.6万円｜—｜⚠日程不明
- 8233 Takashimaya Company, Limited｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,969.5｜💰19.7万円｜—｜⏰決算 12/25(残2営業日)
- 6877 Obara Group Incorporated｜choruko_reversal｜⚡好調｜⏸判定不能（時価総額不整合）｜FAIL_INSEN｜終値6,280｜💰62.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8923 Tosei Corporation｜granville_oshime/choruko_reversal｜✅順調｜💎割安｜FAIL_INSEN｜終値1,565｜💰15.7万円｜—｜📋カルテ窓 01/13(残12営業日)
- 3291 Iida Group Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,921.5｜💰19.2万円｜—｜⚠日程不明 📐進捗 上振れ 15.2%
- 4272 Nippon Kayaku Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,867｜💰18.7万円｜—｜⚠日程不明 📐進捗 上振れ 13.1%
- 6080 M&A Capital Partners Co. Ltd.｜granville_oshime/choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜終値4,180｜💰41.8万円｜—｜⚠日程不明
- 3279 Activia Properties, Inc.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値130,500｜💰13.1万円｜—｜📋カルテ窓 01/18(残15営業日)
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜PASS｜終値3,680｜💰36.8万円｜指値3680（終値指値） SL3580｜✅即時可｜⚠日程不明 📐進捗 上振れ 12.4%
  > 📌【業態】一般・産業廃棄物の収集・運搬や金属など資源のリサイクル、最終処分まで。
  > 📌【いま】終値3,680円・直近5日+2.51%（材料未確認）
  > 📌【調子】✅順調（4/13）— 質注意・🔼加速・🔼進捗先行
  > 📌【水準】🟡やや割高（2.0/7）— PER22.41倍・PEG7.468・52週22.5% ／ 💰単元36.8万円
  > 📌【戦略】当日終値3680円の指値で反転を取りにいく。SL3580円（直近5日安値）
- 9024 Seibu Holdings, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,558｜💰35.6万円｜—｜⚠日程不明 📐進捗 上振れ 36.3%
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,362｜💰13.6万円｜—｜📋カルテ窓 01/12(残11営業日)
- 6412 Heiwa Holdings Inc.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,957｜💰19.6万円｜—｜⚠日程不明 📐進捗 遅れ -30.0%
- 4776 Cybozu, Inc.｜choruko_reversal/granville_rebound｜✅順調｜⚪妥当｜FAIL_INSEN｜終値2,440｜💰24.4万円｜—｜⚠日程不明 📐進捗 上振れ 15.0%
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜PASS｜終値5,730｜💰57.3万円｜指値5730（終値指値） SL5658｜✅即時可｜📋カルテ窓 01/12(残11営業日)
  > 📌【業態】九州地盤にドラッグストアを展開。郊外型大型店、食品や低価格戦略が強み。
  > 📌【いま】終値5,730円・直近5日-1.24%（材料未確認）
  > 📌【調子】✅順調（3/13）— 質注意
  > 📌【水準】🟡やや割高（2.8/7）— PER14.79倍・PEG6.076・52週4.9% ／ 💰単元57.3万円
  > 📌【戦略】当日終値5730円の指値で反転を取りにいく。SL5658円（直近5日安値）
- 3097 The Monogatari Corporation｜granville_oshime/choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,150｜💰51.5万円｜—｜⚠日程不明
- 9010 Fuji Kyuko Co., Ltd.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,588｜💰25.9万円｜—｜⚠日程不明
- 3099 三越伊勢丹ホールディングス｜dm_reversal/choruko_reversal｜➖横ばい｜⚪妥当｜PASS｜終値1,644｜💰16.4万円｜指値1644（終値指値） SL1605.5｜✅即時可｜⚠日程不明 📐進捗 上振れ 12.6% 🏠内需 🏬総合小売・百貨店｜☑選抜（上位）
  > 📌【業態】未取得（次回以降に取得）
  > 📌【いま】終値1,644円・直近5日-0.84%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 質注意・🔼進捗先行
  > 📌【水準】⚪妥当（3.0/7）— PER17.32倍・PEG36.319・52週52.8% ／ 💰単元16.4万円
  > 📌【戦略】当日終値1644円の指値で反転を取りにいく。SL1605.5円（直近5日安値）
- 3880 Daio Paper Corporation｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値995｜💰9.9万円｜—｜⚠日程不明 📐進捗 上振れ 41.6%
- 4527 Rohto Pharmaceutical Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値2,491｜💰24.9万円｜—｜⚠日程不明
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値122,100｜💰12.2万円｜—｜📋カルテ窓 01/18(残15営業日)
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値2,722｜💰27.2万円｜—｜⚠日程不明
- 4751 CyberAgent Incorporated｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値1,249｜💰12.5万円｜—｜⚠日程不明
- 6463 TPR Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値1,463｜💰14.6万円｜—｜⚠日程不明
- 9627 Ain Holdings Inc.｜choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値5,960｜💰59.6万円｜—｜⚠日程不明
- 9843 ニトリホールディングス｜sr_momentum/dm_momentum/sr_universe/dm_reversal/sr_reversal/choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,258｜💰32.6万円｜—｜⚠日程不明
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,814｜💰28.1万円｜—｜⏰決算 12/28(残3営業日)
- 8111 Goldwin Inc.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,017.5｜💰20.2万円｜—｜⚠日程不明
- 9869 Kato Sangyo Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値6,230｜💰62.3万円｜—｜⚠日程不明
- 2433 Hakuhodo Dy Holdings Incorporated｜choruko_reversal/granville_rebound｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値1,257｜💰12.6万円｜—｜⚠日程不明 📐進捗 遅れ -16.2%
- 3086 J.フロント リテイリング｜dm_reversal/granville_rebound/choruko_reversal｜⚠減速｜🔴過熱｜PASS｜終値2,930.5｜💰29.3万円｜指値2930.5（終値指値） SL2842.5｜✅即時可｜⏰決算 12/25(残2営業日) ⚠業績基調が下向き（⚠減速） 🏠内需 🏬総合小売・百貨店
  > 📌【業態】大丸、松坂屋が統合。大手百貨店グループ。テナント導入推進。パルコ、GINZA-SIXも。
  > 📌【いま】終値2,930.5円・直近5日+2.57%（材料未確認）
  > 📌【調子】⚠減速（1/13）— 税引前代替・質注意・⚠減速
  > 📌【水準】🔴過熱（1.0/7）— PER24.69倍・PEG—・52週55.3% ／ 💰単元29.3万円
  > 📌【戦略】当日終値2930.5円の指値で反転を取りにいく。SL2842.5円（直近5日安値）
- 6460 Sega Sammy Holdings Inc.｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値3,189｜💰31.9万円｜—｜⚠日程不明 📐進捗 上振れ 12.6%
- 9008 Keio Corporation｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値732.3｜💰7.3万円｜—｜⚠日程不明
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal/granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値5,907｜💰59.1万円｜—｜⚠日程不明 📐進捗 遅れ -19.3%
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値1,923｜💰19.2万円｜—｜⚠日程不明 📐進捗 遅れ -18.2%
- 7381 CCI Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値883｜💰8.8万円｜—｜⚠日程不明 📐進捗 遅れ -13.8%
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,266｜💰12.7万円｜—｜⚠日程不明 📐進捗 遅れ -14.5%
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜終値1,125｜💰11.2万円｜—｜⚠日程不明 📐進捗 上振れ 25.2%
- 4506 Sumitomo Pharma Co.Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,836｜💰18.4万円｜—｜⚠日程不明
- 5831 Shizuoka Financial Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値2,804.5｜💰28.0万円｜—｜⚠日程不明
- 7322 San ju San Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,442｜💰14.4万円｜—｜⚠日程不明
- 8304 Aozora Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,741｜💰27.4万円｜—｜⚠日程不明 📐進捗 上振れ 11.0%
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値2,054.5｜💰20.5万円｜—｜⚠日程不明 📐進捗 上振れ 10.1%
- 8360 Yamanashi Chuo Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値999｜💰10.0万円｜—｜⚠日程不明
- 8361 Ogaki Kyoritsu Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,259｜💰12.6万円｜—｜⚠日程不明
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,224｜💰22.2万円｜—｜⚠日程不明
- 8544 Keiyo Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,843｜💰18.4万円｜—｜⚠日程不明 📐進捗 遅れ -16.0%
- 7337 Hirogin Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値1,970｜💰19.7万円｜—｜⚠日程不明
- 8358 Suruga Bank Ltd.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,274｜💰22.7万円｜—｜⚠日程不明 📐進捗 上振れ 30.7%
- 4324 Dentsu Group Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値3,466｜💰34.7万円｜—｜⚠日程不明
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値823｜💰8.2万円｜—｜⚠日程不明
- 9166 GENDA Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値436｜💰4.4万円｜—｜⚠日程不明
- 8541 Ehime Bank, Ltd.｜granville_rebound/choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,494｜💰24.9万円｜—｜⚠日程不明 📐進捗 上振れ 58.2%
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値1,183｜💰11.8万円｜—｜⚠日程不明
- 7380 Juroku Financial Group,Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜⚪妥当｜FAIL_INSEN｜終値1,893｜💰18.9万円｜—｜⚠日程不明
- 319A Next Generation Technology Group, Inc.｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_UWAHIGE｜終値20,230｜💰202.3万円｜—｜⚠日程不明 ⚡材料後出し
- 7184 First Bank of Toyama Ltd.｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜終値2,470｜💰24.7万円｜—｜⚠日程不明
- 8387 Shikoku Bank Ltd.｜choruko_reversal｜取得不可｜🔴過熱｜FAIL_INSEN｜終値2,785｜💰27.9万円｜—｜⚠日程不明
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値603.6｜💰6.0万円｜—｜⚠日程不明
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可｜⏸判定不能｜PASS｜終値683｜💰6.8万円｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明
  > 📌【業態】中部地区地盤の証券準大手。対面営業が主体。有力地銀と提携推進。
  > 📌【いま】終値683円・直近5日+1.94%（材料未確認）
  > 📌【調子】業績データ取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週9.6% ／ 💰単元6.8万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 8698 Monex Group, Inc.｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値545｜💰5.5万円｜—｜⚠日程不明
- 9706 Japan Airport Terminal Co., Ltd.｜choruko_reversal｜－未評価｜－未評価（次回①-9で算定）｜FAIL_INSEN｜終値6,150｜💰—｜—｜⚠日程不明
- 3131 Shinden Hightex Corp.｜granville_rebound/ai_reversal/stf_kakuhen/granville_oshime/ai_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値7,520｜💰75.2万円｜—｜⚠日程不明 📐進捗 上振れ 32.9%
- 9308 乾汽船｜stf_kakuhen/granville_oshime｜🚀確変｜⚪妥当｜PASS｜終値2,229｜💰22.3万円｜逆指値2231（上限2253.3） SL2096.2・乖離+0.1%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】外航海運、倉庫、不動産事業が主力。陸海一貫物流が強み。経営基盤強力。
  > 📌【いま】終値2,229円・直近5日+5.09%（材料未確認）
  > 📌【調子】🚀確変（11/13）— ⚠進捗遅れ・⚠下期依存
  > 📌【水準】⚪妥当（4.0/7）— PER12.61倍・PEG0.051・52週78.7% ／ 💰単元22.3万円
  > 📌【戦略】当日高値超えの逆指値2231円で順張り参戦を検討。上限2253.3円・SL2096.2円目安
- 446A Northsand, Inc.｜granville_oshime/stf_kakuhen｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,125｜💰31.2万円｜—｜⚠日程不明
- 460A Ｇ－ＢＲＡＮＵ｜stf_kakuhen｜🔥絶好調｜⚪妥当｜PASS｜終値1,351｜💰13.5万円｜逆指値1352（上限1365.5） SL1269.9・乖離+0.1%｜✅即時可｜⚠日程不明｜☑選抜（上位）
  > 📌【業態】中小建設事業者に特化した各種ITサービス提供。建設マッチング、統合型ツール等。
  > 📌【いま】終値1,351円・直近5日-6.12%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）
  > 📌【水準】⚪妥当（4.0/7）— PER14.88倍・PEG0.383・52週86.1% ／ 💰単元13.5万円
  > 📌【戦略】当日高値超えの逆指値1352円で順張り参戦を検討。上限1365.5円・SL1269.9円目安
- 3994 マネーフォワード｜stf_kakuhen/sr_reversal/sr_universe/granville_rebound｜🔥絶好調｜🟡やや割高｜FAIL_UWAHIGE｜終値5,714｜💰57.1万円｜—｜📋カルテ窓 01/14(残13営業日) ⚡材料後出し
- 5218 オハラ｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,083｜💰20.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,158｜💰41.6万円｜—｜⚠日程不明 📐進捗 遅れ -35.4%
- 9434 ソフトバンク｜ai_reversal/stf_kakuhen/sr_universe/granville_tenkan/ai_momentum/sr_momentum/dm_momentum｜取得不可｜⚪妥当｜FAIL_INSEN｜終値250.9｜💰2.5万円｜—｜⚠日程不明
## 🤖AI特需銘柄（SR・内需・アンソロのスキャン由来を含む）
- 波: 📡エネマネ・計量・❄️冷却・空調・🌐光通信・🔬基板・素材・🏢大型・指数寄与（①-S3 ai_scan 2026-12-23）・25MA 上回り率 エネマネ 100.0%・冷却 75.0%・光 90.9%・基板 71.4%
- 1961 三機工業｜ai_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,885｜💰28.9万円｜—｜⚠日程不明 📐進捗 上振れ 39.8%
- 1969 Takasago Thermal Engineering Co., Ltd.｜granville_tenkan/ai_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値4,988｜💰49.9万円｜—｜⚠日程不明 📐進捗 遅れ -20.4%
- 4063 信越化学工業｜ai_momentum/ai_reversal/sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値5,513｜💰55.1万円｜—｜⚠日程不明
- 1980 ダイダン｜ai_momentum｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,995｜💰40.0万円｜—｜⚠日程不明 📐進捗 上振れ 52.8%
- 6505 東洋電機製造｜ai_momentum｜⚡好調｜⚪妥当｜PASS｜終値3,370｜💰33.7万円｜逆指値3380（上限3413.8） SL3172.5・乖離+0.3%｜✅即時可｜📋カルテ窓 01/13(残12営業日) 🤖AI特需 📡エネマネ・計量/下流
  > 📌【業態】駆動装置など鉄道車両用電機品の大手。モーター、インバータで自動車開発支援も。
  > 📌【いま】終値3,370円・直近5日+4.17%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】⚪妥当（3.0/7）— PER10.45倍・PEG0.767・52週99.7% ／ 💰単元33.7万円
  > 📌【戦略】当日高値超えの逆指値3380円で順張り参戦を検討。上限3413.8円・SL3172.5円目安
- 4658 日本空調サービス｜ai_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,719｜💰17.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 17.2%
- 6367 ダイキン工業｜ai_momentum/sr_universe/sr_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値23,440｜💰234.4万円｜—｜⚠日程不明
- 1982 Hibiya Engineering,Ltd.｜granville_tenkan/ai_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,550｜💰35.5万円｜—｜⚠日程不明 📐進捗 上振れ 14.1%
- 9433 KDDI｜sr_universe/ai_momentum/sr_momentum/dm_momentum｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,868｜💰28.7万円｜—｜⚠日程不明
- 6701 NEC｜ai_momentum/an_momentum｜業績データ取得不可(経常益予想非開示)｜🟡やや割高｜FAIL_INSEN｜終値5,711｜💰57.1万円｜—｜⚠日程不明
- 6861 キーエンス｜ai_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値15,295｜💰152.9万円｜—｜⚠日程不明
- 9501 東京電力ホールディングス｜sr_universe/ai_momentum/dm_momentum/sr_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜PASS｜終値482.6｜💰4.8万円｜逆指値486.5（上限491.4） SL457.2・乖離+0.8%｜⏸位置不適(52週 22.7%)｜⚠日程不明 🤖AI特需 🏢大型・指数寄与/電力重電 🧭SR ④内需ディフェンシブ 🏠内需 🚃鉄道・通信・公益
  > 📌【業態】福島原発事故の賠償、廃炉の負担重く。一時公的管理下に。発送電分離。
  > 📌【いま】終値482.6円・直近5日+2.68%・📌原子力損害賠償・廃炉等支援機構からの資金の交付について
  > 📌【調子】業績データ取得不可(売上予想非開示)（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週22.7% ／ 💰単元4.8万円
  > 📌【戦略】当日高値超えの逆指値486.5円で順張り参戦を検討。上限491.4円・SL457.2円目安
- 4062 イビデン｜ai_reversal/sr_reversal/an_reversal/sr_universe｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値5,533｜💰55.3万円｜—｜⚠日程不明 📐進捗 遅れ -20.5%
- 6857 アドバンテスト｜ai_reversal/sr_universe/sr_reversal/an_reversal｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値27,155｜💰271.6万円｜—｜⚠日程不明
- 8035 東京エレクトロン｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値8,061｜💰80.6万円｜—｜⚠日程不明
- 7433 伯東｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,545｜💰15.4万円｜—｜⚠日程不明
- 6613 QDレーザ｜ai_reversal｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜終値1,692｜💰16.9万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 11.8%
- 6762 TDK｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,541.5｜💰25.4万円｜—｜⚠日程不明
- 6981 村田製作所｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値5,311｜💰53.1万円｜—｜⚠日程不明
- 7735 SCREENホールディングス｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値7,210｜💰72.1万円｜—｜⚠日程不明 📐進捗 遅れ -10.4%
- 6758 ソニーグループ｜ai_reversal｜⚡好調｜⚪妥当｜PASS｜終値4,262｜💰42.6万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】AV機器世界大手。映画、ゲーム、音楽を展開。画像センサー等デバイス事業拡大。
  > 📌【いま】終値4,262円・直近5日+6.02%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】⚪妥当（3.0/7）— PER18.67倍・PEG0.607・52週80.2% ／ 💰単元42.6万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 9960 トーテック｜ai_reversal/granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,415｜💰44.1万円｜—｜⚠日程不明 📐進捗 上振れ 11.8%
- 6988 日東電工｜ai_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,585｜💰35.9万円｜—｜⚠日程不明
- 6501 日立製作所｜ai_reversal/sr_universe/granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,789｜💰57.9万円｜—｜⚠日程不明
- 2802 味の素｜ai_reversal/sr_reversal/dm_reversal/sr_universe｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値4,260｜💰42.6万円｜—｜⚠日程不明
- 9432 NTT｜ai_reversal/sr_universe｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値179.1｜💰1.8万円｜—｜⚠日程不明 📐進捗 遅れ -10.3%
- 6146 ディスコ｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値45,110｜💰451.1万円｜—｜⚠日程不明
- 6723 ルネサスエレクトロニクス｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値2,506｜💰25.1万円｜—｜⚠日程不明
- 9984 ソフトバンクグループ｜ai_reversal/sr_universe｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値4,429｜💰44.3万円｜—｜⚠日程不明
- 5411 JFEホールディングス｜sr_universe/granville_tenkan/sr_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,871.5｜💰18.7万円｜—｜⚠日程不明
- 3407 旭化成｜sr_universe/sr_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,602｜💰16.0万円｜—｜⚠日程不明 📐進捗 上振れ 15.2%
- 7267 本田技研工業｜sr_universe/sr_reversal/sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,935.5｜💰19.4万円｜—｜⚠日程不明 ⚡材料後出し
- 4307 野村総合研究所｜sr_universe/an_momentum/sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値7,306｜💰73.1万円｜—｜⚠日程不明 📐進捗 遅れ -31.2%
- 7013 IHI｜sr_universe/sr_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,774｜💰27.7万円｜—｜⚠日程不明 📐進捗 上振れ 10.8%
- 4502 武田薬品工業｜sr_universe/sr_momentum/sr_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値6,920｜💰69.2万円｜—｜⚠日程不明
- 7832 バンダイナムコホールディングス｜sr_momentum/sr_universe/sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値7,233｜💰72.3万円｜—｜⚠日程不明
- 4452 花王｜sr_universe/dm_momentum/sr_momentum/dm_reversal/sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,073｜💰40.7万円｜—｜⚠日程不明 📐進捗 上振れ 10.7%
- 4684 オービック｜sr_universe/sr_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値6,796｜💰68.0万円｜—｜⚠日程不明
- 1801 大成建設｜sr_universe/sr_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値12,575｜💰125.8万円｜—｜⚠日程不明 📐進捗 上振れ 22.2%
- 4568 第一三共｜granville_tenkan/sr_universe/sr_momentum｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値3,010｜💰30.1万円｜—｜⚠日程不明 📐進捗 遅れ -18.0%
- 7203 トヨタ自動車｜sr_universe/sr_reversal/sr_momentum｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値3,595｜💰36.0万円｜—｜⚠日程不明 📐進捗 上振れ 31.8%
- 9020 東日本旅客鉄道｜sr_universe/dm_reversal/sr_reversal/dm_momentum/sr_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,057｜💰40.6万円｜—｜⚠日程不明
- 8802 三菱地所｜sr_universe/dm_momentum/sr_momentum｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値4,283｜💰42.8万円｜—｜⚠日程不明 📐進捗 上振れ 69.2%
- 9983 ファーストリテイリング｜sr_universe/dm_momentum/sr_momentum/sr_reversal/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値76,280｜💰762.8万円｜—｜📋カルテ窓 01/14(残13営業日)
- 9202 ANAホールディングス｜sr_universe/sr_reversal/sr_momentum｜🔻悪化｜🔴過熱｜FAIL_INSEN｜終値3,533｜💰35.3万円｜—｜⚠日程不明 📐進捗 上振れ 26.0%
- 8801 三井不動産｜granville_tenkan/sr_universe/sr_momentum/dm_momentum｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値1,620.5｜💰16.2万円｜—｜⚠日程不明 📐進捗 遅れ -16.9%
- 9201 日本航空｜sr_universe/sr_momentum｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値3,686｜💰36.9万円｜—｜⚠日程不明
- 1812 鹿島建設｜sr_universe/sr_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値5,068｜💰50.7万円｜—｜⚠日程不明 📐進捗 上振れ 25.0%
- 8952 ジャパンリアルエステイト投資法人｜sr_universe/sr_momentum｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜終値113,300｜💰11.3万円｜—｜⚠日程不明
- 4716 日本オラクル｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値11,085｜💰110.8万円｜—｜📉決算反応日 12/22
- 8309 三井住友トラストグループ｜sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,612.5｜💰16.1万円｜—｜⚠日程不明
- 8766 東京海上ホールディングス｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値579.4｜💰5.8万円｜—｜⚠日程不明
- 5401 日本製鉄｜sr_universe/granville_tenkan/sr_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値694.8｜💰6.9万円｜—｜⚠日程不明
- 6963 ローム｜sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値3,122｜💰31.2万円｜—｜⚠日程不明 📐進捗 遅れ -54.3% ⚡材料後出し
- 4005 住友化学｜granville_tenkan/sr_reversal/sr_universe｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値474.8｜💰4.7万円｜—｜⚠日程不明
- 5367 Nikkato Corporation｜granville_rebound/sr_reversal/sr_universe｜⚡好調｜🟢値頃｜PASS｜終値1,135｜💰11.3万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明 📐進捗 上振れ 52.0%
  > 📌【業態】工業用セラミックス中堅。耐摩耗・耐熱など高付加価値品に強み。エンジニアリングも。
  > 📌【いま】終値1,135円・直近5日+8.72%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER15.09倍・PEG1.201・52週35.7% ／ 💰単元11.3万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 4661 オリエンタルランド｜sr_universe/dm_reversal/sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値3,504｜💰35.0万円｜—｜⚠日程不明 📐進捗 上振れ 18.5%
- 1605 INPEX｜sr_reversal/sr_universe｜⚠減速｜💎割安｜FAIL_INSEN｜終値3,382｜💰33.8万円｜—｜⚠日程不明
- 3382 セブン&アイ・ホールディングス｜sr_universe/dm_reversal/sr_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値2,240｜💰22.4万円｜—｜📐進捗 上振れ 21.4%
- 8795 T&Dホールディングス｜sr_universe/granville_tenkan/sr_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値4,690｜💰46.9万円｜—｜⚠日程不明 📐進捗 上振れ 23.8%
- 2914 日本たばこ産業｜sr_reversal/dm_reversal/sr_universe｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値5,985｜💰59.9万円｜—｜⚠日程不明
- 4478 freee K.K.｜sr_reversal/sr_universe/granville_rebound｜取得不可｜⚪妥当｜PASS｜終値2,774｜💰27.7万円｜指値2774（終値指値） SL2716｜✅即時可｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 🧭SR ②ソフト・情報通信｜☑選抜（見ている銘柄）
  > 📌【業態】スモールビジネス向けクラウドERPサービスの提供。会計や会社設立、開業支援など。
  > 📌【いま】終値2,774円・直近5日-1.91%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⚪妥当（4.0/7）— PER—倍・PEG—・52週30.8% ／ 💰単元27.7万円
  > 📌【戦略】当日終値2774円の指値で反転を取りにいく。SL2716円（直近5日安値）
- 4689 LINEヤフー｜sr_universe/sr_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値533.3｜💰5.3万円｜—｜⚠日程不明
- 8058 三菱商事｜sr_universe/sr_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値5,107｜💰51.1万円｜—｜⚠日程不明
- 3391 Tsuruha Holdings Inc.｜granville_tenkan/dm_reversal/dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,378｜💰23.8万円｜—｜📋カルテ窓 01/08(残10営業日) ⚡材料後出し
- 4680 ラウンドワン｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値1,490｜💰14.9万円｜—｜⚠日程不明
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値3,775｜💰37.8万円｜—｜⚠日程不明
- 9861 吉野家ホールディングス｜dm_momentum/granville_oshime/dm_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,940｜💰49.4万円｜—｜⚠日程不明
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調｜🟢値頃｜PASS｜終値1,740｜💰17.4万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 📐進捗 上振れ 60.4%
  > 📌【業態】北関東地盤の家電量販大手。デンコードーなど買収で全国。現金値引きに特徴。
  > 📌【いま】終値1,740円・直近5日+0.29%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER13.45倍・PEG1.408・52週26.5% ／ 💰単元17.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 8804 東京建物｜dm_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,505｜💰35.0万円｜—｜⚠日程不明
- 3028 アルペン｜dm_momentum/dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,651｜💰26.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 2809 キユーピー｜dm_momentum/dm_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,696｜💰47.0万円｜—｜📋カルテ窓 01/14(残13営業日)
- 1878 大東建託｜dm_momentum｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,427｜💰34.3万円｜—｜⚠日程不明
- 3092 ZOZO｜dm_reversal/dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,130｜💰11.3万円｜—｜⚠日程不明 ⚡材料後出し
- 8113 ユニ・チャーム｜dm_reversal/dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,047.5｜💰10.5万円｜—｜⚠日程不明
- 3087 ドトール・日レスホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,285｜💰42.9万円｜—｜📋カルテ窓 01/14(残13営業日) 📐進捗 上振れ 20.6%
- 8252 Marui Group Co., Ltd.｜granville_tenkan/dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,930｜💰29.3万円｜—｜⚠日程不明 📐進捗 上振れ 11.9%
- 2229 カルビー｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,405｜💰34.0万円｜—｜⚠日程不明
- 2269 明治ホールディングス｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,772｜💰47.7万円｜—｜⚠日程不明
- 2587 サントリー食品インターナショナル｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,158｜💰51.6万円｜—｜⚠日程不明
- 2670 エービーシー・マート｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,191｜💰31.9万円｜—｜
- 2702 日本マクドナルドホールディングス｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値9,951｜💰99.5万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 2801 キッコーマン｜dm_momentum/dm_reversal/granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,787.5｜💰17.9万円｜—｜⚠日程不明 📐進捗 上振れ 14.0%
- 9616 共立メンテナンス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,239｜💰42.4万円｜—｜⚠日程不明
- 9531 東京ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値7,165｜💰71.7万円｜—｜⚠日程不明
- 9532 大阪ガス｜dm_momentum/dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値6,200｜💰62.0万円｜—｜⚠日程不明
- 2875 東洋水産｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値11,075｜💰110.8万円｜—｜⚠日程不明 📐進捗 上振れ 15.7%
- 9021 西日本旅客鉄道｜dm_reversal/dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,290｜💰32.9万円｜—｜⚠日程不明 ⚡材料後出し
- 2810 ハウス食品グループ本社｜dm_momentum/dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値4,771｜💰47.7万円｜—｜⚠日程不明
- 4912 ライオン｜dm_momentum/dm_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,362｜💰23.6万円｜—｜⚠日程不明
- 7649 Sugi Holdings Co.,Ltd.｜granville_tenkan/dm_momentum｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値1,405｜💰14.1万円｜—｜
- 9948 アークス｜dm_momentum/dm_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値3,465｜💰34.6万円｜—｜
- 8276 平和堂｜dm_momentum｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜終値2,545｜💰25.4万円｜—｜🚨決算直前 12/24(残1営業日) 📐進捗 遅れ -18.3%
- 9042 Hankyu Hanshin Holdings, Inc.｜granville_tenkan/dm_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値4,974｜💰49.7万円｜—｜⚠日程不明 ⚡材料後出し
- 9602 東宝｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値1,888｜💰18.9万円｜—｜📋カルテ窓 01/14(残13営業日) 📐進捗 遅れ -18.8%
- 7419 Nojima Co.,Ltd.｜granville_tenkan/dm_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,286｜💰12.9万円｜—｜⚠日程不明 📐進捗 上振れ 31.8%
- 2730 Edion Corporation｜granville_tenkan/granville_oshime/dm_reversal｜⚡好調｜🟢値頃｜PASS｜終値2,539｜💰25.4万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 📐進捗 上振れ 15.4%
  > 📌【業態】西日本地盤の家電量販大手。リフォーム事業にも注力。ニトリHDと資本業務提携。
  > 📌【いま】終値2,539円・直近5日-1.01%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER11.72倍・PEG0.312・52週74.9% ／ 💰単元25.4万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3091 ブロンコビリー｜dm_reversal｜⚡好調｜⚪妥当｜PASS｜終値2,885｜💰28.9万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】名古屋地盤に高級ステーキ店チェーン展開。炭焼き等、高付加価値提供。関東進出。
  > 📌【いま】終値2,885円・直近5日+1.73%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】⚪妥当（3.0/7）— PER33.05倍・PEG1.005・52週68.6% ／ 💰単元28.9万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3397 トリドールホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値5,123｜💰51.2万円｜—｜⚠日程不明 📐進捗 遅れ -38.3%
- 7581 サイゼリヤ｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値7,990｜💰79.9万円｜—｜📋カルテ窓 01/13(残12営業日)
- 2502 アサヒグループホールディングス｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,772.5｜💰17.7万円｜—｜⚠日程不明
- 3003 ヒューリック｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,957｜💰19.6万円｜—｜⚠日程不明
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値2,308.5｜💰23.1万円｜—｜⚠日程不明
- 2503 キリンホールディングス｜dm_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値2,985｜💰29.9万円｜—｜⚠日程不明
- 4927 ポーラ・オルビスホールディングス｜dm_reversal/granville_oshime/granville_tenkan｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,405｜💰14.1万円｜—｜⚠日程不明 📐進捗 上振れ 24.9%
- 417A BLUE ZONES HOLDINGS CO. LTD.｜granville_tenkan/dm_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値1,964.5｜💰19.6万円｜—｜⚠日程不明
- 8227 しまむら｜dm_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,323｜💰33.2万円｜—｜🚨決算直前 12/24(残1営業日)
- 3563 FOOD & LIFE COMPANIES｜dm_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜終値4,796｜💰48.0万円｜—｜⚠日程不明 ⚡材料後出し
- 9887 松屋フーズホールディングス｜dm_reversal｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値5,360｜💰53.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3050 DCMホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,580｜💰15.8万円｜—｜📋カルテ窓 01/08(残10営業日)
- 9041 近鉄グループホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,505｜💰35.0万円｜—｜⚠日程不明 📐進捗 上振れ 21.2%
- 8218 コメリ｜dm_reversal/granville_oshime｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値3,870｜💰38.7万円｜—｜⚠日程不明
- 9989 サンドラッグ｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値4,051｜💰40.5万円｜—｜⚠日程不明
- 3088 マツキヨココカラ＆カンパニー｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値2,817.5｜💰28.2万円｜—｜⚠日程不明
- 9022 東海旅客鉄道｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値4,467｜💰44.7万円｜—｜⚠日程不明 📐進捗 上振れ 12.3%
- 2002 日清製粉グループ本社｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値2,361｜💰23.6万円｜—｜⚠日程不明
- 7630 壱番屋｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値1,240｜💰12.4万円｜—｜⏰決算 12/25(残2営業日)
- 3048 Bic Camera Inc.｜granville_oshime/dm_reversal｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値1,718｜💰17.2万円｜—｜📋カルテ窓 01/13(残12営業日) ⚡材料後出し
- 9936 Ohsho Food Service Corp.｜granville_tenkan/dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,897｜💰29.0万円｜—｜⚠日程不明 📐進捗 遅れ -29.0%
- 8194 ライフコーポレーション｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値2,727｜💰27.3万円｜—｜📋カルテ窓 01/12(残11営業日)
- 4704 トレンドマイクロ｜an_momentum/an_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値8,018｜💰80.2万円｜—｜⚠日程不明 📐進捗 上振れ 12.0% ⚡材料後出し
## グランビル銘柄
- 7995 Valqua Ltd.｜granville_tenkan｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値6,300｜💰63.0万円｜—｜⚠日程不明
- 3205 Daidoh Limited｜granville_tenkan｜🔥絶好調｜🟢値頃｜PASS｜終値780｜💰7.8万円｜逆指値781（上限788.8） SL733.2・乖離+0.1%｜⏸位置不適(52週 16.5%)｜⚠日程不明
  > 📌【業態】アパレル中堅。「ニューヨーカー」ブランドが主力。収益柱は不動産賃貸。中国積極展開。
  > 📌【いま】終値780円・直近5日+3.45%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— ⚠進捗遅れ
  > 📌【水準】🟢値頃（5.0/7）— PER27.46倍・PEG0.043・52週16.5% ／ 💰単元7.8万円
  > 📌【戦略】当日高値超えの逆指値781円で順張り参戦を検討。上限788.8円・SL733.2円目安
- 6315 Towa Corporation｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,290｜💰22.9万円｜—｜⚠日程不明
- 4027 Tayca Corporation｜granville_tenkan/granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,335｜💰23.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 63.0%
- 4587 Peptidream Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,013｜💰10.1万円｜—｜⚠日程不明 📐進捗 遅れ -40.6%
- 4406 New Japan Chemical Co., Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜PASS｜終値248｜💰2.5万円｜逆指値249（上限251.5） SL233.1・乖離+0.4%｜✅即時可｜⚠日程不明 📐進捗 上振れ 13.9%
  > 📌【業態】オレオケミカル総合メーカー。機能性樹脂原料や医薬中間体等。アルコール、水素添加に強。
  > 📌【いま】終値248円・直近5日+0.40%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— 🔼加速・🔼進捗先行
  > 📌【水準】💎割安（6.0/7）— PER6.17倍・PEG0.016・52週54.1% ／ 💰単元2.5万円
  > 📌【戦略】当日高値超えの逆指値249円で順張り参戦を検討。上限251.5円・SL233.1円目安
- 8051 Yamazen Corporation｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,885｜💰18.9万円｜—｜⚠日程不明 📐進捗 上振れ 31.6%
- 2678 ASKUL Corporation｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,290｜💰12.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6013 Takuma Co., Ltd.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,475｜💰34.8万円｜—｜⚠日程不明 📐進捗 上振れ 48.5%
- 4100 Toda Kogyo Corp.｜granville_tenkan｜🔥絶好調｜💎割安｜PASS｜終値1,847｜💰18.5万円｜逆指値1851（上限1869.5） SL1739・乖離+0.2%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】磁性粉末材料で首位。機能性顔料に強み。リチウムイオン電池正極材注力。TDK系。
  > 📌【いま】終値1,847円・直近5日+7.70%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— 🔼加速・🔼進捗先行
  > 📌【水準】💎割安（6.0/7）— PER5.12倍・PEG0.003・52週66.3% ／ 💰単元18.5万円
  > 📌【戦略】当日高値超えの逆指値1851円で順張り参戦を検討。上限1869.5円・SL1739円目安
- 6482 Yushin Company｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値737｜💰7.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8012 Nagase & Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,233.5｜💰12.3万円｜—｜⚠日程不明 📐進捗 上振れ 26.1%
- 8697 Japan Exchange Group, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,217.5｜💰22.2万円｜—｜⚠日程不明 📐進捗 上振れ 24.0%
- 1945 Tokyo Energy & Systems Inc.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,053｜💰20.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4023 Kureha Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜PASS｜終値4,300｜💰43.0万円｜逆指値4305（上限4348.1） SL4042・乖離+0.1%｜✅即時可｜⚠日程不明
  > 📌【業態】化学中堅。樹脂品、高機能材、医・農薬、脱プラスチック材注力。フッ素樹脂に強み。
  > 📌【いま】終値4,300円・直近5日+2.99%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.6/7）— PER18.27倍・PEG0.107・52週56.6% ／ 💰単元43.0万円
  > 📌【戦略】当日高値超えの逆指値4305円で順張り参戦を検討。上限4348.1円・SL4042円目安
- 141A TRIAL Holdings.Inc.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,805｜💰38.0万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 7944 Roland Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値4,065｜💰40.6万円｜—｜⚠日程不明 📐進捗 上振れ 17.4%
- 9075 Fukuyama Transporting Co., Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値6,700｜💰67.0万円｜—｜⚠日程不明 📐進捗 上振れ 10.4%
- 8803 Heiwa Real Estate Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値2,393｜💰23.9万円｜—｜⚠日程不明 📐進捗 上振れ 24.6%
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,050｜💰30.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 1941 CHUDENKO CORPORATION｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,520｜💰55.2万円｜—｜⚠日程不明
- 6473 JTEKT Corporation｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値2,269｜💰22.7万円｜—｜⚠日程不明
- 8081 Kanaden Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,624｜💰26.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3569 Seiren Co.,Ltd.｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,530｜💰35.3万円｜—｜⚠日程不明
- 6371 Tsubakimoto Chain Co.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,716｜💰27.2万円｜—｜⚠日程不明 📐進捗 上振れ 18.4%
- 6958 CMK Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値722｜💰7.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -42.9%
- 9828 Genki Global Dining Concepts Corp｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,220｜💰32.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.5%
- 3479 TKP Corporation｜granville_oshime/granville_tenkan｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,968｜💰19.7万円｜—｜📋カルテ窓 01/14(残13営業日) 📐進捗 上振れ 22.3%
- 3486 Global Link Management Inc.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,977｜💰19.8万円｜—｜⚠日程不明 📐進捗 遅れ -18.2%
- 4914 Takasago International Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,336｜💰13.4万円｜—｜⚠日程不明
- 2206 Ezaki Glico Co., Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,100｜💰51.0万円｜—｜⚠日程不明 📐進捗 遅れ -23.3%
- 4403 NOF Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,661.5｜💰26.6万円｜—｜⚠日程不明
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,745｜💰17.4万円｜—｜⚠日程不明 📐進捗 上振れ 14.7%
- 4888 STELLA PHARMA CORPORATION｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値496｜💰5.0万円｜—｜⚠日程不明 📐進捗 遅れ -38.5%
- 8103 Meiwa Corporation｜granville_tenkan｜⚡好調｜🟡やや割高｜PASS｜終値994｜💰9.9万円｜逆指値1000（上限1010） SL939.1・乖離+0.6%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】三菱系商社中堅。化学品・樹脂主力。炭素製品などで高シェア。中国に強み。(卸売業)
  > 📌【いま】終値994円・直近5日+7.69%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】🟡やや割高（2.8/7）— PER9.93倍・PEG1.217・52週83.4% ／ 💰単元9.9万円
  > 📌【戦略】当日高値超えの逆指値1000円で順張り参戦を検討。上限1010円・SL939.1円目安
- 9302 MITSUI-SOKO HOLDINGS Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,244｜💰32.4万円｜—｜⚠日程不明
- 7716 Nakanishi Inc.｜granville_tenkan/granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,632｜💰16.3万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 32.2%
- 1417 MIRAIT ONE Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値3,684｜💰36.8万円｜—｜⚠日程不明 📐進捗 上振れ 59.5%
- 6284 日精エー・エス・ビー機械｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値8,750｜💰87.5万円｜—｜⚠日程不明
- 5013 Yushiro Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,170｜💰31.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5334 Niterra Co.,Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値3,850｜💰38.5万円｜—｜⚠日程不明
- 1820 Nishimatsu Construction Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値6,159｜💰61.6万円｜—｜⚠日程不明 📐進捗 上振れ 66.1%
- 6965 Hamamatsu Photonics K.K.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,215｜💰22.1万円｜—｜⚠日程不明
- 9890 Makiya Co., Ltd.｜granville_tenkan｜✅順調｜⏸判定不能（時価総額不整合）｜FAIL_UWAHIGE｜終値1,453｜💰14.5万円｜—｜⚠日程不明
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan/sr_universe｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値2,344｜💰23.4万円｜—｜⚠日程不明 📐進捗 上振れ 33.0%
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値2,423｜💰24.2万円｜—｜⚠日程不明 ⚡材料後出し
- 1928 積水ハウス｜granville_tenkan/sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,235｜💰32.4万円｜—｜⚠日程不明 📐進捗 上振れ 10.8%
- 7988 Nifco Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値2,563｜💰25.6万円｜—｜⚠日程不明 📐進捗 上振れ 13.3%
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値997｜💰10.0万円｜—｜⚠日程不明
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値910.5｜💰9.1万円｜—｜⚠日程不明 📐進捗 遅れ -34.8%
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値1,985｜💰19.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -18.7% ⚡材料後出し
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,547.5｜💰25.5万円｜—｜⚠日程不明 📐進捗 上振れ 18.6%
- 1860 Toda Corporation｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,549｜💰15.5万円｜—｜⚠日程不明 📐進捗 上振れ 64.9%
- 9031 Nishi-Nippon Railroad Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値3,073｜💰30.7万円｜—｜⚠日程不明 📐進捗 上振れ 38.4%
- 7984 Kokuyo Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値880.2｜💰8.8万円｜—｜⚠日程不明 📐進捗 上振れ 16.2%
- 4041 Nippon Soda Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,010｜💰40.1万円｜—｜⚠日程不明 📐進捗 上振れ 18.8%
- 8273 Izumi Co., Ltd.｜granville_tenkan｜➖横ばい｜⚪妥当｜PASS｜終値996｜💰10.0万円｜逆指値999（上限1009） SL938.1・乖離+0.3%｜⏸位置不適(25MA下 -0.02%)｜📋カルテ窓 01/12(残11営業日) ⚠市場に劣後 RS20 -5.2pt
  > 📌【業態】中四国・九州地盤の総合スーパ-。食品スーパーも。SCを積極出店。ドミナント戦略。
  > 📌【いま】終値996円・直近5日+2.68%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— ⚠減速
  > 📌【水準】⚪妥当（3.0/7）— PER12.03倍・PEG3.168・52週57.3% ／ 💰単元10.0万円
  > 📌【戦略】当日高値超えの逆指値999円で順張り参戦を検討。上限1009円・SL938.1円目安
- 7745 A&D HOLON Holdings Company. Limited｜granville_tenkan｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値2,931｜💰29.3万円｜—｜⚠日程不明 📐進捗 遅れ -21.7% ⚡材料後出し
- 6328 Ebara Jitsugyo Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,436｜💰24.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 2267 Yakult Honsha Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,767｜💰27.7万円｜—｜⚠日程不明
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,908｜💰29.1万円｜—｜⚠日程不明
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜終値1,410｜💰14.1万円｜—｜⚠日程不明 📐進捗 上振れ 38.6%
- 2432 DeNA Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,585.5｜💰25.9万円｜—｜⚠日程不明
- 5101 Yokohama Rubber Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_INSEN｜終値7,575｜💰75.8万円｜—｜⚠日程不明
- 8253 Credit Saison Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_INSEN｜終値4,878｜💰48.8万円｜—｜⚠日程不明
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜PASS｜終値2,809｜💰28.1万円｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明
  > 📌【業態】スマホゲーム大手。「パズル&ドラゴンズ」が収益の柱。PCオンライン・家庭用ゲームも。
  > 📌【いま】終値2,809円・直近5日+5.76%・📌Steam向けデスクトップ常駐型・放置ディフェンスゲーム 『タスクバー＆ドラゴンズ』 本日2026年12月23日より早期アクセスにて配信開始！
  > 📌【調子】業績データ取得不可(売上予想非開示)（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週100.0% ／ 💰単元28.1万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 6908 IRISO Electronics Co., Ltd.｜granville_tenkan｜－未評価｜－未評価（次回①-9で算定）｜FAIL_INSEN｜終値2,872｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9726 KNT-CT Holdings Co., Ltd.｜granville_tenkan｜－未評価｜－未評価（次回①-9で算定）｜FAIL_INSEN｜終値1,939｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4611 Dai Nippon Toryo Company, Limited｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,753｜💰17.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 14.1%
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値3,200｜💰32.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 23.9%
- 9344 Axis Consulting Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,568｜💰15.7万円｜—｜⚠日程不明 📐進捗 上振れ 37.9%
- 3053 Pepper Food Service Co., Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値212｜💰2.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7846 PILOT Corporation｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,024｜💰20.2万円｜—｜⚠日程不明 📐進捗 上振れ 16.6%
- 3864 Mitsubishi Paper Mills, Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,295｜💰12.9万円｜—｜⚠日程不明 ⚡材料後出し
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜PASS｜終値4,345｜💰43.5万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 📐進捗 上振れ 36.2%
  > 📌【業態】関西地盤の家電量販大手。地域密着型店を展開。PC、玩具、ソフト専門店も。
  > 📌【いま】終値4,345円・直近5日-1.59%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.2/7）— PER22.57倍・PEG0.214・52週81.6% ／ 💰単元43.5万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4919 Milbon Co., Ltd.｜granville_oshime｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値3,755｜💰37.5万円｜—｜⚠日程不明 📐進捗 上振れ 35.7%
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜終値2,958｜💰29.6万円｜—｜⚠日程不明
- 2207 MEITO CO. LTD.｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,935｜💰39.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -18.9%
- 6730 Axell Corporation｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,522｜💰15.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -16.7%
- 8159 Tachibana Eletech Co., Ltd.｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値4,535｜💰45.4万円｜—｜⚠日程不明 📐進捗 上振れ 33.1%
- 4544 H.U.Group Holdings, Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,297｜💰43.0万円｜—｜⚠日程不明
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値334｜💰3.3万円｜—｜⚠日程不明
- 4417 Global Security Experts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値8,420｜💰84.2万円｜—｜⚠日程不明
- 456A Human Made Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値2,057｜💰20.6万円｜—｜⚠日程不明 📐進捗 上振れ 11.7%
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,078｜💰20.8万円｜—｜⚠日程不明 📐進捗 上振れ 32.3%
- 1762 Takamatsu Construction Group Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,480｜💰44.8万円｜—｜⚠日程不明 📐進捗 上振れ 94.5%
- 7976 Mitsubishi Pencil Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,270｜💰32.7万円｜—｜⚠日程不明 📐進捗 上振れ 20.0%
- 2820 Yamami Co.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値8,250｜💰82.5万円｜—｜⚠日程不明
- 6238 FURYU CORP.｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜終値1,790｜💰17.9万円｜指値1750 SL1741.8・乖離-2.2%・寄り前GD-2%超で取消｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -10.1% ⚠市場に劣後 RS20 -8.4pt
  > 📌【業態】プリントシール機、開発・販売で圧倒的。関連の消耗品や有料アプリ会員が拡大。
  > 📌【いま】終値1,790円・直近5日+10.77%（材料未確認）
  > 📌【調子】⚡好調（6/13）— ⚠進捗遅れ
  > 📌【水準】🟡やや割高（2.0/7）— PER18.96倍・PEG0.897・52週86.4% ／ 💰単元17.9万円
  > 📌【戦略】1750円までの押し目を指値で待つ。SL1741.8円（25日線基準）
- 6947 Zuken Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値5,610｜💰56.1万円｜—｜⚠日程不明 📐進捗 上振れ 23.2%
- 7085 Curves Holdings Co., Ltd.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値1,030｜💰10.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/12(残11営業日) ⚡材料後出し
- 2805 S&B Foods Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値7,020｜💰70.2万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 24.6%
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値746｜💰7.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,008｜💰10.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 10.6%
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値2,090｜💰20.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 338A ZenmuTech,Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値4,630｜💰46.3万円｜—｜⚠日程不明 📐進捗 遅れ -25.4% ⚡材料後出し
- 4972 Soken Chemical & Engineering Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値5,630｜💰56.3万円｜—｜⚠日程不明
- 8200 Ringer Hut Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値2,567｜💰25.7万円｜—｜📋カルテ窓 01/14(残13営業日) 📐進捗 上振れ 11.9%
- 8153 Mos Food Services, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,765｜💰47.6万円｜—｜⚠日程不明
- 8179 Royal Holdings Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値1,759｜💰17.6万円｜指値1705 SL1696.6・乖離-3.1%・寄り前GD-2%超で取消｜✅即時可｜⚠日程不明 📐進捗 遅れ -10.8%
  > 📌【業態】外食老舗。「ロイヤルホスト」・「てんや」展開。主力のホテル運営や機内食など多角化。
  > 📌【いま】終値1,759円・直近5日+4.02%（材料未確認）
  > 📌【調子】⚡好調（5/13）— ⚠減速・⚠進捗遅れ
  > 📌【水準】🔴過熱（0.0/7）— PER30.43倍・PEG2.729・52週97.3% ／ 💰単元17.6万円
  > 📌【戦略】1705円までの押し目を指値で待つ。SL1696.6円（25日線基準）
- 9470 Gakken Holdings Co., Ltd.｜granville_oshime｜✅順調｜🟢値頃｜PASS｜終値1,090｜💰10.9万円｜指値1089 SL1084.2・乖離-0.1%・寄り前GD-2%超で取消｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】教育関連出版大手。学習参考書や図鑑で首位。高齢者施設、保育園も。
  > 📌【いま】終値1,090円・直近5日+0.74%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】🟢値頃（5.0/7）— PER10.34倍・PEG0.678・52週74.9% ／ 💰単元10.9万円
  > 📌【戦略】1089円までの押し目を指値で待つ。SL1084.2円（25日線基準）
- 436A CyberSolutions, Inc.｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,521｜💰15.2万円｜—｜⚠日程不明
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime/granville_rebound｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値4,300｜💰43.0万円｜—｜⚠日程不明
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,820｜💰58.2万円｜—｜⚠日程不明
- 4418 Japan Data Science Consortium Co Ltd.｜granville_rebound/granville_oshime｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値1,147｜💰11.5万円｜—｜⚠日程不明 📐進捗 上振れ 74.9%
- 3762 TechMatrix Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,200｜💰32.0万円｜—｜⚠日程不明
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,690｜💰36.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/13(残12営業日) 📐進捗 上振れ 31.8%
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,670｜💰56.7万円｜—｜⚠日程不明 📐進捗 上振れ 24.4% ⚡材料後出し
- 7128 UNISOL Holdings Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,930｜💰29.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 15.7%
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値1,947｜💰19.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8255 Axial Retailing, Inc.｜granville_oshime｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値1,406｜💰14.1万円｜—｜⚠日程不明 📐進捗 上振れ 16.7%
- 2004 Showa Sangyo Co., Ltd.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,935｜💰39.4万円｜—｜⚠日程不明
- 8163 SRS HOLDINGS CO.,LTD.｜granville_oshime｜➖横ばい｜🔴過熱｜PASS｜終値2,090｜💰20.9万円｜指値2037 SL2027.8・乖離-2.5%・寄り前GD-2%超で取消｜✅即時可｜⚠日程不明 📐進捗 遅れ -24.8%
  > 📌【業態】関西の外食中堅。ファミレス「和食さと」主力に「さん天」「にぎり長次郎」など。
  > 📌【いま】終値2,090円・直近5日+2.65%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 質注意・⚠進捗遅れ・⚠下期依存
  > 📌【水準】🔴過熱（0.0/7）— PER34.55倍・PEG—・52週93.6% ／ 💰単元20.9万円
  > 📌【戦略】2037円までの押し目を指値で待つ。SL2027.8円（25日線基準）
- 3182 Oisix Inc.｜granville_oshime｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値1,784｜💰17.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3401 Teijin Limited｜granville_oshime｜業績データ取得不可(経常益予想非開示)｜🟢値頃｜FAIL_INSEN｜終値1,748.5｜💰17.5万円｜—｜⚠日程不明
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,244｜💰22.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3932 Akatsuki, Inc.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜終値1,585｜💰15.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7616 Colowide Co., Ltd.｜granville_oshime｜取得不可｜⚪妥当｜PASS｜終値2,457.5｜💰24.6万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】外食大手。居酒屋中心に直営展開。傘下にレインズ、アトム、カッパクリエ、大戸屋など。
  > 📌【いま】終値2,457.5円・直近5日+0.82%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⚪妥当（3.0/7）— PER124.12倍・PEG—・52週88.5% ／ 💰単元24.6万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4565 Nxera Pharma Co., Ltd.｜granville_oshime｜業績データ取得不可(経常益予想非開示)｜🟡やや割高｜FAIL_INSEN｜終値2,044｜💰20.4万円｜—｜⚠日程不明 ⚡材料後出し
- 7360 ONDECK Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値875｜💰8.8万円｜—｜📋カルテ窓 01/13(残12営業日) 📐進捗 遅れ -17.6%
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,011｜💰10.1万円｜—｜📋カルテ窓 01/14(残13営業日)
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🔥絶好調｜💎割安｜PASS｜終値220｜💰2.2万円｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明 📐進捗 遅れ -10.9%
  > 📌【業態】携帯端末の電子決済端末アプリサービス展開。マイナンバー対応やITコンサル・開発も。
  > 📌【いま】終値220円・直近5日+9.45%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— ⚠進捗遅れ・⚠下期依存
  > 📌【水準】💎割安（7.0/7）— PER13.41倍・PEG0.060・52週35.7% ／ 💰単元2.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,060｜💰30.6万円｜—｜⚠日程不明 📐進捗 上振れ 10.7%
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜PASS｜終値437｜💰4.4万円｜⛔提案なし(指名鮮度切れ 18営業日)｜📋カルテ窓 01/13(残12営業日) 📐進捗 上振れ 12.1%
  > 📌【業態】中古バイク買い取り最大手。専門店「バイク王」で買い取り・小売を全国展開。
  > 📌【いま】終値437円・直近5日+2.82%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠減速・🔼進捗先行
  > 📌【水準】🟢値頃（5.6/7）— PER8.34倍・PEG0.215・52週60.8% ／ 💰単元4.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 18営業日)）
- 6184 Kamakura Shinsho, Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値557｜💰5.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7083 AHC Group Inc｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,017｜💰10.2万円｜—｜📋カルテ窓 01/15(残14営業日) 📐進捗 遅れ -19.7%
- 6638 Mimaki Engineering Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜終値2,057｜💰20.6万円｜⛔提案なし(指名鮮度切れ 21営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 20.3%
  > 📌【業態】広告・看板向け大型プリンター製造。世界首位級。産業、衣料向け強み。FA参入。
  > 📌【いま】終値2,057円・直近5日+5.49%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER8.90倍・PEG0.887・52週59.4% ／ 💰単元20.6万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 21営業日)）
- 4052 Ficha Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値582｜💰5.8万円｜—｜⚠日程不明 📐進捗 上振れ 32.0%
- 4840 TriIs Incorporated｜granville_rebound｜🔻悪化｜🟡やや割高｜PASS｜終値781｜💰7.8万円｜指値781（終値指値） SL694｜✅即時可｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】建設コンサルとファッションが両輪。不動産・企業投資も。自社ブランドをネット販売。
  > 📌【いま】終値781円・直近5日+7.72%（材料未確認）
  > 📌【調子】🔻悪化（5/13）— 質注意
  > 📌【水準】🟡やや割高（2.0/7）— PER30.04倍・PEG—・52週39.0% ／ 💰単元7.8万円
  > 📌【戦略】当日終値781円の指値で反転を取りにいく。SL694円（直近5日安値）
- 3843 FreeBit Co., Ltd.｜granville_rebound｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値1,903｜💰19.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -16.5%
- 4849 en Inc.｜granville_rebound｜⚠減速｜⏸判定不能（時価総額不整合）｜FAIL_INSEN｜終値1,650｜💰16.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 99.1%
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値1,300｜💰13.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3845 I-Freek Mobile Inc.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値256｜💰2.6万円｜—｜⚠日程不明 📐進捗 遅れ -10.6% ⚡材料後出し
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算)｜🟢値頃｜PASS｜終値1,053｜💰10.5万円｜⛔提案なし(指名鮮度切れ 14営業日)｜📋カルテ窓 01/13(残12営業日)
  > 📌【業態】外食チェーン。北関東地盤に、個室型レストラン「忍家」など展開。シティクリエイションHD傘下。
  > 📌【いま】終値1,053円・直近5日+3.95%（材料未確認）
  > 📌【調子】判定保留(変則決算)（—/13）
  > 📌【水準】🟢値頃（5.6/7）— PER11.58倍・PEG0.050・52週54.2% ／ 💰単元10.5万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値295｜💰3.0万円｜—｜⚠日程不明
- 4588 Oncolys BioPharma, Inc.｜granville_rebound｜－未評価｜－未評価（次回①-9で算定）｜FAIL_INSEN｜終値6,670｜💰—｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
## 変化点銘柄
変化点の枝は 2026年12月23日 に停止（①-7 は状態の記録へ移行）
## 📡常駐観測（sr_universe のみ）
- 5020 ENEOSホールディングス｜sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,222｜💰12.2万円｜—｜⚠日程不明 📐進捗 上振れ 65.3%
- 6594 ニデック｜sr_universe｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,085｜💰20.9万円｜—｜⚠日程不明
- 5802 住友電気工業｜sr_universe｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,545.5｜💰15.5万円｜—｜⚠日程不明 📐進捗 上振れ 19.3% ⚡材料後出し
- 7201 日産自動車｜sr_universe｜⚡好調｜🟢値頃｜PASS｜終値255.6｜💰2.6万円｜📡常駐観測（提案なし）｜⚠日程不明
  > 📌【業態】自動車大手。仏ルノー、三菱自と連合でグローバル展開。経営再建中。
  > 📌【いま】終値255.6円・直近5日+7.80%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】🟢値頃（5.0/7）— PER44.84倍・PEG—・52週12.3% ／ 💰単元2.6万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 7011 三菱重工業｜sr_universe｜⚡好調｜⚪妥当｜PASS｜終値3,493｜💰34.9万円｜📡常駐観測（提案なし）｜⚠日程不明 📐進捗 上振れ 11.2%
  > 📌【業態】総合重機最大手。エナジー、プラント、ドライブシステム、航空・宇宙・造船・防衛産業。
  > 📌【いま】終値3,493円・直近5日+14.52%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 税引前代替・🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER26.68倍・PEG1.011・52週34.2% ／ 💰単元34.9万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 8830 住友不動産｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,660｜💰36.6万円｜—｜⚠日程不明
- 8267 イオン｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,143.5｜💰11.4万円｜—｜📋カルテ窓 01/13(残12営業日) 📐進捗 遅れ -10.8%
- 5713 住友金属鉱山｜sr_universe｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値6,027｜💰60.3万円｜—｜⚠日程不明
- 9603 エイチ・アイ・エス｜sr_universe｜✅順調｜💎割安｜FAIL_INSEN｜終値910｜💰9.1万円｜—｜⚠日程不明
- 6301 小松製作所｜sr_universe｜✅順調｜⚪妥当｜PASS｜終値6,129｜💰61.3万円｜📡常駐観測（提案なし）｜⚠日程不明
  > 📌【業態】建機最大手、世界2位。現地生産大。産業機械や鉱山機械も。IT活用に強み。
  > 📌【いま】終値6,129円・直近5日+5.22%（材料未確認）
  > 📌【調子】✅順調（4/13）— 税引前代替・質注意
  > 📌【水準】⚪妥当（3.0/7）— PER14.21倍・PEG7.107・52週39.0% ／ 💰単元61.3万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 7012 川崎重工業｜sr_universe｜✅順調｜💎割安｜PASS｜終値1,943｜💰19.4万円｜📡常駐観測（提案なし）｜⚠日程不明 📐進捗 上振れ 52.4%
  > 📌【業態】総合重機大手。航空宇宙、鉄道車両、大型2輪などに強み。潜水艦も製造。
  > 📌【いま】終値1,943円・直近5日+9.71%（材料未確認）
  > 📌【調子】✅順調（3/13）— 税引前代替・🔼進捗先行
  > 📌【水準】💎割安（6.0/7）— PER14.38倍・PEG1.353・52週20.9% ／ 💰単元19.4万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 6920 レーザーテック｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜終値37,900｜💰379.0万円｜—｜⚠日程不明 📐進捗 遅れ -21.7%
- 3289 東急不動産ホールディングス｜sr_universe｜➖横ばい｜🟢値頃｜FAIL_INSEN｜終値1,226｜💰12.3万円｜—｜⚠日程不明 📐進捗 遅れ -14.4%
- 8951 日本ビルファンド投資法人｜sr_universe｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値127,500｜💰12.8万円｜—｜⚠日程不明
- 7182 ゆうちょ銀行｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,798｜💰28.0万円｜—｜⚠日程不明
- 4519 中外製薬｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜終値7,251｜💰72.5万円｜—｜⚠日程不明
- 7741 HOYA｜sr_universe｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_INSEN｜終値24,680｜💰246.8万円｜—｜⚠日程不明
- 8031 三井物産｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値4,826｜💰48.3万円｜—｜⚠日程不明
- 8306 三菱UFJフィナンシャル・グループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値3,030｜💰30.3万円｜—｜⚠日程不明
- 8316 三井住友フィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値2,938｜💰29.4万円｜—｜⚠日程不明
- 8411 みずほフィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値7,461｜💰74.6万円｜—｜⚠日程不明
- 8591 オリックス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値5,304｜💰53.0万円｜—｜⚠日程不明
- 8601 大和証券グループ本社｜sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値1,700.5｜💰17.0万円｜—｜⚠日程不明
- 8604 野村ホールディングス｜sr_universe｜取得不可｜⏸判定不能｜PASS｜終値1,420｜💰14.2万円｜📡常駐観測（提案なし）｜⚠日程不明
  > 📌【業態】独立系証券最大手。異業種提携、コンサルを重視。個人向け商品・営業を拡大。
  > 📌【いま】終値1,420円・直近5日+6.85%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週50.6% ／ 💰単元14.2万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
## その他（分類不明）
- 該当なし
## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 146A Columbia Works Inc.｜FAIL_INSEN｜16:00 固定資産取得に伴う資金借入に関するお知らせ（財務上の特約が付された金銭消費貸借契約の締結）
- 3028 アルペン｜FAIL_INSEN｜15:30 株式流通支援信託の設定に関するお知らせ
- 3048 Bic Camera Inc.｜FAIL_UWAHIGE｜15:30 譲渡制限付株式報酬としての自己株式の処分の払込完了に関するお知らせ
- 3092 ZOZO｜FAIL_INSEN｜15:30 自己株式の取得状況及び取得終了に関するお知らせ
- 319A Next Generation Technology Group, Inc.｜FAIL_UWAHIGE｜16:00 当社連結子会社における財務上の特約が付された借入契約の締結に関するお知らせ
- 338A ZenmuTech,Inc.｜FAIL_UWAHIGE｜16:30 2026年12月期通期業績予想の修正及び役員報酬の減額に関するお知らせ
- 3391 Tsuruha Holdings Inc.｜FAIL_INSEN｜15:30 当社の人事異動に関するお知らせ
- 3498 Kasumigaseki Capital Co., Ltd.｜FAIL_INSEN｜15:30 冷凍自動倉庫『LOGI FLAG TECH 名古屋みなと1』の運用フェーズ移行およびアセットマネジメント契約締結に関するお知らせ
- 3563 FOOD & LIFE COMPANIES｜FAIL_INSEN｜17:00 Corporate Governance Report 2026/12/23
- 3845 I-Freek Mobile Inc.｜FAIL_INSEN｜16:30 非上場の親会社等（その他の関係会社）の決算情報に関するお知らせ
- 3864 Mitsubishi Paper Mills, Ltd.｜FAIL_INSEN｜15:30 グループ組織再編（完全子会社の簡易吸収合併）に関するお知らせ
- 3994 マネーフォワード｜FAIL_UWAHIGE｜15:30 当社連結子会社の吸収合併に関するお知らせ
- 4441 Tobila Systems, Inc.｜FAIL_INSEN｜15:30 トビラシステムズ 特殊詐欺・フィッシング詐欺に関するレポート（2026年11月）
- 4565 Nxera Pharma Co., Ltd.｜FAIL_INSEN｜15:30 当社提携先であるニューロクライン社によるアルツハイマー病における認知機能障害を対象としたNBI-1117567のフェーズ2試験における被験者投与開始のお知らせ
- 4704 トレンドマイクロ｜FAIL_INSEN｜17:15 自己株式の取得状況及び取得終了に関するお知らせ (会社法第459条第１項第1号の規定による定款の定めに基づく自己株式の取得)
- 5136 tripla Co.,Ltd.｜FAIL_UWAHIGE｜15:30 （開示事項の経過）オーストラリア子会社設立完了に関するお知らせ
- 5461 Chubu Steel Plate Co., Ltd.｜FAIL_INSEN｜15:00 製造所における事故に関するお知らせ（第２報）
- 5802 住友電気工業｜FAIL_UWAHIGE｜19:35 コーポレート・ガバナンスに関する報告書 2026/12/23
- 6963 ローム｜FAIL_UWAHIGE｜15:30 『ROHM Integrated Report 2026』発行のお知らせ
- 7085 Curves Holdings Co., Ltd.｜FAIL_INSEN｜15:30 役員報酬の減額に関するお知らせ
- 7239 TACHI-S Co., Ltd.｜FAIL_INSEN｜15:30 業績連動型株式報酬制度における株式取得に関する事項の決定に関するお知らせ
- 7267 本田技研工業｜FAIL_INSEN｜15:30 特定子会社の異動に関するお知らせ
- 7504 Kohsoku Corporation｜FAIL_INSEN｜18:18 コーポレート・ガバナンスに関する報告書 2026/12/23
- 7745 A&D HOLON Holdings Company. Limited｜FAIL_UWAHIGE｜16:00 連結子会社の人事異動に関するお知らせ
- 8151 TOYO Corporation｜FAIL_INSEN｜16:00 東陽テクニカ、2027年10月1日に企業ブランドを刷新。併せて英文商号を「TOYO TECHNICA Corporation」に変更
- 9021 西日本旅客鉄道｜FAIL_INSEN｜16:30 運賃・料金改定の認可申請について
- 9042 Hankyu Hanshin Holdings, Inc.｜FAIL_INSEN｜15:00 固定資産の取得（芝田1丁目計画）に関するお知らせ
- 9560 PROGRIT, Inc.｜FAIL_INSEN｜15:30 （訂正）「2026年８月期 通期決算説明会資料」の一部訂正に関するお知らせ
## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&page=1〜38（12/22 20:43 以降〜本日実行時点の掲載分）・フォールバックなし・①-9へ引き渡し 1件
- 📉 338A ゼンムテック｜12-23 16:30｜2026年12月期通期業績予想の修正及び役員報酬の減額に関するお知らせ
- 🔁 3092 ＺＯＺＯ｜12-23 15:30｜自己株式の取得状況及び取得終了に関するお知らせ
- 🔁 4704 トレンド｜12-23 17:15｜自己株式の取得状況及び取得終了に関するお知らせ (会社法第459条第１項第1号の規定による定款の定めに基づく自己株式の取得)
- 📌 3496 アズーム｜12-23 08:00｜2026年定時株主総会決議ご通知
- 📌 8387 四国銀｜12-23 09:21｜コーポレート・ガバナンスに関する報告書 2026/12/23
- 📌 6533 オーケストラ｜12-23 10:45｜デジタルアイデンティティ、「LLMO調査サービス」の調査対象AIに「Claude」「Perplexity」を追加。Gemini・ChatGPTとあわせて4つの生成AIの回答を分析可能に
- 📌 9501 東電ＨＤ｜12-23 11:00｜Financial Assistance from the Nuclear Damage Compensation and Decommissioning Facilitation Corporation
- 📌 9501 東電ＨＤ｜12-23 11:00｜原子力損害賠償・廃炉等支援機構からの資金の交付について
- 📌 3765 ガンホー｜12-23 11:30｜Desktop-Resident Idle Defense Game for Steam "TASK BAR & DRAGONS" Available in Early Access Starting Today, December 23, 2026!
- 📌 3765 ガンホー｜12-23 11:30｜Steam向けデスクトップ常駐型・放置ディフェンスゲーム 『タスクバー＆ドラゴンズ』 本日2026年12月23日より早期アクセスにて配信開始！
- 📌 4434 サーバワクス｜12-23 11:30｜サーバーワークス、最短3週間で緊急電話窓口を構築する「緊急コールセンター立ち上げ支援」を提供開始
- 📌 9603 ＨＩＳ｜12-23 13:00｜VTuberコラボ第2弾「HISでメイトなケアンズ旅」キャンペーン実施
- 📌 4568 第一三共｜12-23 13:11｜コーポレート・ガバナンスに関する報告書 2026/12/23
- 📌 4568 第一三共｜12-23 13:35｜Daiichi Sankyo Corporate Governance Report
- 📌 3563 Ｆ＆ＬＣ｜12-23 14:48｜コーポレート・ガバナンスに関する報告書 2026/12/23
- 📌 5461 中部鋼鈑｜12-23 15:00｜Notice Regarding the Accident in our plant（Second Report）
- 📌 5461 中部鋼鈑｜12-23 15:00｜製造所における事故に関するお知らせ（第２報）
- 📌 9042 阪急阪神｜12-23 15:00｜Notice Concerning the Acquisition of Non-current Assets (Shibata 1 Project)
- 📌 9042 阪急阪神｜12-23 15:00｜固定資産の取得（芝田1丁目計画）に関するお知らせ
- 📌 3028 アルペン｜12-23 15:30｜Notice Regarding the Establishment of the Share Float Enhancement Trust
- 📌 3028 アルペン｜12-23 15:30｜株式流通支援信託の設定に関するお知らせ
- 📌 3028 アルペン｜12-23 15:30｜人事異動に関するお知らせ
- 📌 3048 ビックカメラ｜12-23 15:30｜Notice Concerning Completion of Payment for Disposal of Treasury Shares as Restricted Stock Compensation
- 📌 3048 ビックカメラ｜12-23 15:30｜譲渡制限付株式報酬としての自己株式の処分の払込完了に関するお知らせ
- 📌 3092 ＺＯＺＯ｜12-23 15:30｜Notice Concerning Determination of the Number of Treasury Shares to be Cancelled
- 📌 3092 ＺＯＺＯ｜12-23 15:30｜Notice Concerning Status and Completion of Repurchase of Shares
- 📌 3092 ＺＯＺＯ｜12-23 15:30｜自己株式の消却株式数の確定に関するお知らせ
- 📌 3391 ツルハＨＤ｜12-23 15:30｜Notice of Personnel Changes at the Company
- 📌 3391 ツルハＨＤ｜12-23 15:30｜当社の人事異動に関するお知らせ
- 📌 3498 霞ヶ関Ｃ｜12-23 15:30｜Kasumigaseki Capital Announces LOGI FLAG TECH Nagoya Minato 1 to Enter Management Phase and Conclusion of Asset Management Contract
- 📌 3498 霞ヶ関Ｃ｜12-23 15:30｜冷凍自動倉庫『LOGI FLAG TECH 名古屋みなと1』の運用フェーズ移行およびアセットマネジメント契約締結に関するお知らせ
- 📌 3864 三菱紙｜12-23 15:30｜Notice of Group Organization Restructuring(Simplified absorption-type merger of wholly owned subsidiary)
- 📌 3864 三菱紙｜12-23 15:30｜グループ組織再編（完全子会社の簡易吸収合併）に関するお知らせ
- 📌 3994 マネフォ｜12-23 15:30｜Notice of Absorption-Type Merger of Consolidated Subsidiary
- 📌 3994 マネフォ｜12-23 15:30｜当社連結子会社の吸収合併に関するお知らせ
- 📌 4441 トビラシステ｜12-23 15:30｜トビラシステムズ 特殊詐欺・フィッシング詐欺に関するレポート（2026年11月）
- 📌 4565 ネクセラ｜12-23 15:30｜Nxera Pharma’s Partner Neurocrine Biosciences Doses First Patient in Phase 2 Trial of NBI-1117567 for Cognitive Impairment　in Alzheimer’s Disease
- 📌 4565 ネクセラ｜12-23 15:30｜当社提携先であるニューロクライン社によるアルツハイマー病における認知機能障害を対象としたNBI-1117567のフェーズ2試験における被験者投与開始のお知らせ
- 📌 5136 トリプラ｜12-23 15:30｜（開示事項の経過）オーストラリア子会社設立完了に関するお知らせ
- 📌 6963 ローム｜12-23 15:30｜『ROHM Integrated Report 2026』発行のお知らせ
- 📌 7085 カーブスＨＤ｜12-23 15:30｜Notice Concerning Reduction of Executive Compensation
- 📌 7085 カーブスＨＤ｜12-23 15:30｜(Second Report) Concerning the Cause of the Incident, Response to Affected Individuals, Measures to Prevent Recurrence, and Clarification of
- 📌 7085 カーブスＨＤ｜12-23 15:30｜役員報酬の減額に関するお知らせ
- 📌 7085 カーブスＨＤ｜12-23 15:30｜（第２報）発生原因・被害者への対応・再発防止策・経営責任の明確化について（業務委託先企業への不正アクセスによる個人情報漏えいの可能性に関するお知らせ）
- 📌 7239 タチエス｜12-23 15:30｜Notice Regarding Decision Pertaining to Share Acquisition Under the Performance-Linked Stock Compensation Plan
- 📌 7239 タチエス｜12-23 15:30｜業績連動型株式報酬制度における株式取得に関する事項の決定に関するお知らせ
- 📌 7239 タチエス｜12-23 15:30｜Notice Regarding the Disposal of Treasury Shares Under the Performance-Linked Stock Compensation Plan
- 📌 7239 タチエス｜12-23 15:30｜業績連動型株式報酬制度に関する自己株式の処分に関するお知らせ
- 📌 7267 ホンダ｜12-23 15:30｜Notice Regarding Changes in Specified Subsidiaries
- 📌 7267 ホンダ｜12-23 15:30｜特定子会社の異動に関するお知らせ
- 📌 9560 プログリット｜12-23 15:30｜（訂正）「2026年８月期 通期決算説明会資料」の一部訂正に関するお知らせ
- 📌 146A コロンビア｜12-23 16:00｜固定資産取得に伴う資金借入に関するお知らせ（財務上の特約が付された金銭消費貸借契約の締結）
- 📌 319A 技術承継機構｜12-23 16:00｜当社連結子会社における財務上の特約が付された借入契約の締結に関するお知らせ
- 📌 7745 Ａ＆Ｄホロン｜12-23 16:00｜連結子会社の人事異動に関するお知らせ
- 📌 8151 東陽テク｜12-23 16:00｜Notice Concerning Disposal of Treasury Shares for Restricted Share Remuneration
- 📌 8151 東陽テク｜12-23 16:00｜東陽テクニカ、2027年10月1日に企業ブランドを刷新。併せて英文商号を「TOYO TECHNICA Corporation」に変更
- 📌 8151 東陽テク｜12-23 16:00｜譲渡制限付株式報酬としての自己株式の処分に関するお知らせ
- 📌 338A ゼンムテック｜12-23 16:30｜陸上自衛隊「令和8年度GTAイノベーションチャレンジ」採択案件に技術協力～JISDAとの協業により、国産の秘密分散技術による無人機のデータ保護を検証～
- 📌 338A ゼンムテック｜12-23 16:30｜ZENMU Virtual Drive大型案件受注に関するお知らせ
- 📌 3845 アイフリーク｜12-23 16:30｜非上場の親会社等（その他の関係会社）の決算情報に関するお知らせ
- 📌 9021 ＪＲ西日本｜12-23 16:30｜Notice Regarding the Application for Approval of Fare and Charge Revision
- 📌 9021 ＪＲ西日本｜12-23 16:30｜運賃・料金改定の認可申請について
- 📌 3563 Ｆ＆ＬＣ｜12-23 17:00｜Corporate Governance Report 2026/12/23
- 📌 4704 トレンド｜12-23 17:15｜Trend Micro Announces Results of Share Buyback
- 📌 7504 高速｜12-23 18:18｜コーポレート・ガバナンスに関する報告書 2026/12/23
- 📌 5802 住友電｜12-23 19:35｜コーポレート・ガバナンスに関する報告書 2026/12/23
## 総当りゲート
- **5手法・スキャン**（274）
  - PASS 31: 6570 421A 1436 147A 3675 3496 4743 150A 3560 1960 7685 3186 7261 4887 7740 4784 9336 3349 3099 3086 8616 9308 460A 6505 9501 6758 5367 4478 8282 2730 3091
  - FAIL_UWAHIGE 41: 3374 6167 6998 7480 6862 4238 6264 8704 656A 4286 7318 286A 4771 7678 4477 5136 4175 4188 9536 4751 6463 319A 3131 3994 5218 4063 6762 6723 9984 7013 8952 6963 4005 3382 2914 2702 9532 8276 9041 3048 8194
  - FAIL_INSEN 202: 5027 4434 3475 3915 135A 5537 6418 212A 9211 6071 4377 146A 9556 4053 1435 3556 5892 4058 6387 558A 8151 7409 7047 277A 9560 4441 3798 4259 618A 8346 3498 5741 8386 8388 8392 8524 7550 8393 8344 7956 3116 7545 8919 2782 9069 9621 7564 7350 8022 3769 8233 6877 8923 3291 4272 6080 3279 9024 2726 6412 4776 3097 9010 3880 4527 8966 3038 9627 9843 2685 8111 9869 2433 6460 9008 4967 7821 7381 7389 8343 4506 5831 7322 8304 8359 8360 8361 8399 8544 7337 8358 4324 8600 9166 8541 7173 7380 7184 8387 4755 8698 9706 446A 7747 9434 1961 1969 1980 4658 6367 1982 9433 6701 6861 4062 6857 8035 7433 6613 6981 7735 9960 6988 6501 2802 9432 6146 5411 3407 7267 4307 4502 7832 4452 4684 1801 4568 7203 9020 8802 9983 9202 8801 9201 1812 4716 8309 8766 5401 4661 1605 8795 4689 8058 3391 4680 3197 9861 8804 3028 2809 1878 3092 8113 3087 8252 2229 2269 2587 2670 2801 9616 9531 2875 9021 2810 4912 7649 9948 9042 9602 7419 3397 7581 2502 3003 9064 2503 4927 417A 8227 3563 9887 3050 8218 9989 3088 9022 2002 7630 9936 4704
- **グランビル**（136）
  - PASS 18: 3205 4406 4100 4023 8103 8273 3765 8173 6238 8179 9470 8163 7616 3753 3377 6638 4840 3077
  - FAIL_UWAHIGE 28: 6315 8012 2429 6473 6371 6958 1417 6284 5334 9890 9003 1860 4041 7745 4994 9344 8159 2602 2820 4228 338A 8255 3182 4431 6184 4052 3843 4192
  - FAIL_INSEN 90: 7995 4027 4587 8051 2678 6013 6482 8697 1945 141A 7944 9075 8803 1941 8081 3569 9828 3479 3486 4914 2206 4403 9882 4888 9302 7716 5013 1820 6965 1925 7239 1928 7988 9823 3231 5461 9031 7984 6328 2267 2001 8425 2432 5101 8253 6908 9726 4611 3053 7846 3864 4919 153A 2207 6730 4544 8410 4417 456A 1762 7976 6947 7085 2805 3661 6533 4972 8200 8153 436A 3399 9678 4418 3762 4343 7504 7128 6196 2004 3401 4933 3932 4565 7360 4616 7083 4849 8070 3845 4588
- **変化点**（0）
- **常駐観測**（24）
  - PASS 5: 7201 7011 6301 7012 8604
  - FAIL_UWAHIGE 4: 5802 8951 8031 8601
  - FAIL_INSEN 15: 5020 6594 8830 8267 5713 9603 6920 3289 7182 4519 7741 8306 8316 8411 8591
- 除籍（first_seen から30暦日超・SBIグループ登録解除候補）0件
- 変化点の枝の停止により除籍 18件: 593A 4071 3993 265A 5590 9218 6136 4368 7695 8084 4375 546A 6254 4187 218A 4180 4498 339A
## 機械詳細
- 評価 437（pool 434＋前夜提案のみ 3）・SKIP 0・log 追記 1件
- 判定（履歴ベース）: PASS 55／PASS_DOJI 0／FAIL_UWAHIGE 74／FAIL_INSEN 308／SKIP 0・1306 取得 可（12/21 のみ補完）
- 候補収集: {'kenmo_momentum': 16, 'kenmo_newhigh': 2, 'choruko_reversal': 30, 'stf_kakuhen': 5, 'tenbagger_x': 0, 'watch_bottoming': 0, 'value_gap': 0, 'ai_momentum': 1, 'ai_reversal': 3, 'sr_momentum': 0, 'sr_reversal': 5, 'dm_momentum': 0, 'dm_reversal': 18, 'an_momentum': 0, 'an_reversal': 0, 'granville_tenkan': 10, 'granville_oshime': 10, 'granville_rebound': 2}・新規 31・除籍 0・30日超の再指名で first_seen 再設定 0・未マージPR由来 0（直近24時間の他ブランチはすべて main に反映済み）・熟成由来の候補 0件
- 常駐観測のみの銘柄の last_seen は前夜までと同じく更新していない（更新すると指名の鮮度と nominations の意味が変わるため）
- 変化点の枝の停止: 収集 0件・プール除外 18件・branch から除去 17件・追跡中の記録（gate_track.json）には触れていない
- ヘッドライン: PASS 全 54 件に付与（抜粋なし）・通知は選抜 6件のみ（ラウンドロビン抜粋は通知では不使用）
- gate_history: gate_history/2026-12-23.json 新規作成（verdicts 437／nominations 98（新規 31／再指名 67））
- grades.json 1305銘柄/793KB・業種別PER中央値 30業種（母数不足 5）・spm 付与 1246件
- method_score 保持 88件／null 346件
- kabutan 新規取得: 決算ページ 57件・トップページ 5件（業態・業種 5・業種埋め戻し 0）・50件上限の打ち切り 0
- profile_cache 総数 1279・本夜追加 5・業態「未取得」で出た件数 2・業種 付与済み434／未付与0
- earnings_log 総数 535／本夜追記 0／リターン補完 21／日足が無く補完不可 265・gyoseki history 退避 2
- pool_bars.json 454銘柄/382KB（1306 含む）
- 鮮度ゲート: 鮮度切れ除外 12件・nom_age分布 0-2:192/3-10:124/11+:118・last_seen欠損 0件
- トレンド文脈: ctx 合致72／不一致129／レンジ210／判定不能26・PASS のうち ctx 合致 11件・形態が付いた銘柄 190件
- 3日ルール: 判定3銘柄・streak≥3 1・streak=2 1・判定不可0
- 開示の分類別件数: {'📉': 1, '🔁': 2, '📌': 63}・⚡材料後出し 28件
- 権利情報: rights_cache 総数 687・本夜 配当更新 18件／優待取得 0件（優待ページが取得拒否のため 1件で打ち切り）・不明のまま
- 次回決算日: 付与 235件（一覧 137/個別 98）／未発表 1071件・前年同期発表日 付与 884件・earnings_calendar.json 1306銘柄/208KB（目安200KB超・前夜も208KB。過去発表日の本数は減らしていない）
- STEP 4.8 週末ブリーフ: スキップ（week_open=false）
- master.json 変更行数: +11228/-10510
