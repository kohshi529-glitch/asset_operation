# 夜間ゲート 2026-11-30

## サマリー
- 評価数: 442（プール442）＋前夜提案の追加評価 4 / PASS: 101（PASS_DOJI 0件を含む）
- 発注可能提案数: 61件（✅55／⏳1／⏸位置不適4／⏸トラップ疑い1）
- 市場一言: 市場モード「堅調」（market.latest 2026-11-30）。PASS 比率 22.9%（陰線FAIL 277件・上髭FAIL 64件）。TOPIX(1306) +1.62% の寄り高・引け緩み型で陰線が多い
- 実行モード: 通常（本日 11/30(月)=営業日・翌 12/01(火)=営業日）
- base_day: 2026-11-30（run_at 2026-11-30T20:44+09:00）
- week_open: false（月曜夜・翌営業日が火曜）→ STEP 4.8 スキップ
- 📆 翌営業日 12/01: なし（T+2 12/02: なし）／ base_day 11/30 は月末最終営業日
- 📑指数: 低減対象 提案3件／PASS8件／プール65件・新規採用 8件（index_flags 2026-10-07 公表分）・次の TOPIX 低減日 01/29 第2/8（あと41営業日・10営業日超のため予告なし）

## 検証結果
- V1 → はい（proposals 61 = results 61 = 模擬行 61）
- V2 → はい（PASS101=提案61+除外31+常駐観測9・status null 0）
- V3 → はい（重複0・442件）
- V4 → はい（valuation_cache 不変（再計算は表示のみ））
- V5 → はい（変更キー ['earnings_log', 'night_gate', 'pipeline', 'profile_cache']）
- V6 → はい（不整合0件）
- V7 → はい（必須セクション（week_open=false のため📅は対象外））
- V8 → はい（模擬行 書式（｜後ろ空・単元あり・カンマなし））
- V9 → はい（gate_history/2026-11-30.json 新規作成・today と一致）
- V10 → はい（base_day 一致（results／today／gate_history／模擬1行目））
- V11 → いいえ（+11011/-15528 W=2・往復一致で検出・仮ファイル経由で差し替え）
- V12 → はい（proposals順=results順=模擬行順）
- V13 → はい（grades 1238銘柄/731KB・20キー完備・nx一致・業種PER 28業種）
- V14 → はい（method_score 保持45/null397・不一致0（{'kenmo_momentum': 6, 'stf_kakuhen': 15, 'choruko_reversal': 5, 'ai_momentum': 2, 'ai_reversal': 4, 'sr_momentum': 6, 'dm_momentum': 1, 'dm_reversal': 4, 'granville_oshime': 2}））
- V15 → いいえ（PASS101件中101件付与・欠落0・不正9）
- V16 → はい（earnings_log 508件・本夜追記0（📊決算発表 0件）・リターン補完8件・history最大3）
- V17 → はい（pool_bars 447銘柄/384KB・保有2銘柄すべて収録・3日ルール判定2件）
- V18 → はい（鮮度切れ24件全て nom_age>10・誤除外0・欠損0）
- V19 → はい（verdicts 446＝評価446・nominations 66＝last_seen==base_day 66・ctx {'レンジ': 172, '不一致': 133, '合致': 77, '不一致（長期下向き）': 63, '判定不能': 1}）
- V20 → はい（earnings_calendar 1238銘柄/178KB・nx非null 166・hist有 922・pxd 716）
- V21 → はい（recent_pass 517銘柄・当夜提案すべて収録・保有キー0件）
- V22 → はい（十字線・位置・RS 不整合0・rs20付与 442/442）

## 保有アラート
- 保有2銘柄・アラート5件（詳細は通知）

## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 517・日程不明 495（保有情報は使っていない）
- ⏰決算 12/04(残4営業日)｜436A サイバーソリューションズ（サイバＳＯＬ）｜最後の提案 11/27（momentum 1758・⏳確認足待ち）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/15(残11営業日)｜4431 Smaregi, Inc.｜最後の提案 11/27（reversal 3140・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/15(残11営業日)｜212A FIT EASY Inc.｜最後の提案 11/25（momentum 2696・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/15(残11営業日)｜3565 Ascentech KK｜最後の提案 11/24（reversal 425・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/15(残11営業日)｜5136 tripla｜最後の提案 11/17（momentum 2730・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/16(残12営業日)｜8975 Ichigo Office REIT Investment Corporation｜最後の提案 11/16（reversal 88800・✅即時可）｜当夜 評価外
- 📋カルテ窓 12/14(残10営業日)｜460A ＢＲＡＮＵ｜最後の提案 11/11（reversal 1098・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 12/15(残11営業日)｜9163 Nareru Group Inc.｜最後の提案 11/04（momentum 2088・✅即時可）｜当夜 評価外

## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-11-27 の提案 111件 → 約定 41・不約定 70・判定不能 0（判定日 2026-11-30）
  - 6474 reversal 発注936 → 約定936・終値969（+3.5%）
  - 5246 momentum 発注790 → 約定792・終値813（+2.7%）
  - 3374 reversal 発注1665 → 約定1665・終値1710（+2.7%）
  - 3099 reversal 発注1867.5 → 約定1867.5・終値1917（+2.7%）
  - 3858 reversal 発注328 → 約定328・終値337（+2.7%）
  - 6379 reversal 発注971 → 約定969・終値993（+2.5%）
  - 4471 reversal 発注1415 → 約定1408・終値1441（+2.3%）
  - 6146 reversal 発注44280 → 約定44280・終値45070（+1.8%）
  - 1662 reversal 発注1526 → 約定1526・終値1551（+1.6%）
  - 6971 reversal 発注2823 → 約定2823・終値2866.5（+1.5%）
  - 4937 reversal 発注1969 → 約定1969・終値1995（+1.3%）
  - 4240 reversal 発注451 → 約定448・終値454（+1.3%）
  - 6597 changepoint 発注2202 → 約定2202・終値2230（+1.3%）
  - 8084 reversal 発注2140 → 約定2140・終値2165（+1.2%）
  - 6638 reversal 発注1987 → 約定1987・終値2011（+1.2%）
  - 8704 momentum 発注1213 → 約定1213・終値1223（+0.8%）
  - 6588 reversal 発注2514 → 約定2514・終値2528（+0.6%）
  - 7148 reversal 発注1359 → 約定1359・終値1367（+0.6%）
  - 6505 reversal 発注3100 → 約定3090・終値3110（+0.6%）
  - 8697 changepoint 発注2172.5 → 約定2159・終値2171.5（+0.6%）
  - 2429 momentum 発注2991 → 約定2991・終値3005（+0.5%）
  - 5703 reversal 発注2477 → 約定2477・終値2486（+0.4%）
  - 5021 reversal 発注3400 → 約定3400・終値3409（+0.3%）
  - 5444 reversal 発注11095 → 約定11095・終値11085（-0.1%）
  - 6969 momentum 発注1071 → 約定1071・終値1068（-0.3%）
  - 6952 reversal 発注2138.5 → 約定2138.5・終値2131（-0.4%）
  - 6750 reversal 発注1909 → 約定1909・終値1901（-0.4%）
  - 7433 reversal 発注1543 → 約定1543・終値1537（-0.4%）
  - 5599 reversal 発注1426 → 約定1426・終値1420（-0.4%）
  - 5602 reversal 発注1500 → 約定1491・終値1484（-0.5%）
  - 5741 reversal 発注1686 → 約定1686・終値1676（-0.6%）
  - 1979 reversal 発注3475 → 約定3475・終値3455（-0.6%）
  - 8343 reversal 発注1268 → 約定1268・終値1260（-0.6%）
  - 167A reversal 発注3070 → 約定3070・終値3045（-0.8%）
  - 4849 reversal 発注1596 → 約定1596・終値1576（-1.3%）
  - 593A changepoint 発注1910 → 約定1904・終値1880（-1.3%）
  - 4410 momentum 発注1292 → 約定1294・終値1276（-1.4%）
  - 6613 reversal 発注1709 → 約定1709・終値1667（-2.5%）
  - 4431 reversal 発注3140 → 約定3140・終値3030（-3.5%）
  - 3994 momentum 発注7076 → 約定7100・終値6738（-5.1%）
  - 4884 reversal 発注600 → 約定600・終値562（-6.3%）

## 模擬テンプレ
```
# base_day 2026-11-30 ／ 提案61件
# 使い方: 参戦する0〜3銘柄の行だけをコピーし、｜の後ろに参戦理由を書いてポジション株PJへ送る。
# 選ばなかった行は送らなくてよい（全行に理由を書く必要はない）。見送りは末尾の1行で足りる。
# 特定銘柄を理由つきで見送る場合のみ『模擬 見送り {code} ｜{理由}』を送る。
模擬 8704 kenmo_momentum 逆指値1228 SL1153.4 単元100 ｜
模擬 6943 kenmo_newhigh 逆指値7060 SL6627 単元100 ｜
模擬 9107 choruko_reversal 指値3195 SL2992 単元100 ｜
模擬 6474 choruko_reversal 指値969 SL901 単元100 ｜
模擬 6914 choruko_reversal 指値2852 SL2666 単元100 ｜
模擬 5186 choruko_reversal 指値6520 SL5880 単元100 ｜
模擬 9960 choruko_reversal 逆指値4610 SL4328.7 単元100 ｜
模擬 6277 choruko_reversal 指値6470 SL5480 単元100 ｜
模擬 1662 choruko_reversal 指値1551 SL1443 単元100 ｜
模擬 5201 choruko_reversal 指値4883 SL4526 単元100 ｜
模擬 6379 choruko_reversal 指値993 SL912 単元100 ｜
模擬 6141 choruko_reversal 指値2605 SL2414.5 単元100 ｜
模擬 3131 stf_kakuhen 逆指値7220 SL6777.4 単元100 ｜
模擬 5246 stf_kakuhen 逆指値819 SL768.9 単元100 ｜
模擬 9766 stf_kakuhen 逆指値31100 SL29187 単元100 ｜
模擬 3932 stf_kakuhen 逆指値1581 SL1485.2 単元100 ｜
模擬 4063 ai_momentum 逆指値5970 SL5602.4 単元100 ｜
模擬 3374 ai_reversal 指値1710 SL1502.5 単元100 ｜
模擬 6834 ai_reversal 指値4175 SL3110 単元100 ｜
模擬 6857 ai_reversal 指値28180 SL23280 単元100 ｜
模擬 5801 ai_reversal 指値2033 SL1541 単元100 ｜
模擬 8035 ai_reversal 指値8723 SL7598 単元100 ｜
模擬 6918 ai_reversal 指値2857 SL2544 単元100 ｜
模擬 4182 ai_reversal 指値3156 SL2833 単元100 ｜
模擬 6779 ai_reversal 指値1853 SL1400 単元100 ｜
模擬 2760 ai_reversal 指値4025 SL3510 単元100 ｜
模擬 6762 ai_reversal 指値2462.5 SL2116 単元100 ｜
模擬 6981 ai_reversal 指値5380 SL4496 単元100 ｜
模擬 7735 ai_reversal 指値7945 SL6876 単元100 ｜
模擬 5384 ai_reversal 指値2928 SL2535 単元100 ｜
模擬 6752 ai_reversal 指値3005 SL2666.5 単元100 ｜
模擬 3436 ai_reversal 指値2216 SL1754 単元100 ｜
模擬 6505 ai_reversal 指値3110 SL2822 単元100 ｜
模擬 255A ai_reversal 指値3765 SL3430 単元100 ｜
模擬 5706 ai_reversal 指値1302 SL1045.5 単元100 ｜
模擬 5208 ai_reversal 指値2229 SL1976 単元100 ｜
模擬 6501 ai_reversal 指値5510 SL4848 単元100 ｜
模擬 1982 ai_reversal 指値3280 SL2870 単元100 ｜
模擬 7267 sr_momentum 逆指値1818 SL1708 単元100 ｜
模擬 8795 sr_momentum 逆指値5045 SL4732.9 単元100 ｜
模擬 9201 sr_momentum 逆指値3549 SL3331.4 単元100 ｜
模擬 8309 sr_momentum 逆指値1705 SL1601.8 単元100 ｜
模擬 8604 sr_momentum 逆指値1483 SL1393.1 単元100 ｜
模擬 6963 sr_reversal 指値2950 SL2556.5 単元100 ｜
模擬 5367 sr_reversal 指値1023 SL867 単元100 ｜
模擬 1605 sr_reversal 指値3400 SL3223 単元100 ｜
模擬 2914 sr_reversal 指値6027 SL5296 単元100 ｜
模擬 9532 dm_momentum 逆指値5928 SL5562.9 単元100 ｜
模擬 1878 dm_momentum 逆指値3305 SL3102 単元100 ｜
模擬 9042 dm_momentum 逆指値4644 SL4360.7 単元100 ｜
模擬 3099 dm_reversal 指値1917 SL1738.5 単元100 ｜
模擬 408A an_reversal 指値226 SL204 単元10 ｜
模擬 1938 granville_tenkan 逆指値2759 SL2592.5 単元100 ｜
模擬 4091 granville_tenkan 逆指値6325 SL5936.1 単元100 ｜
模擬 3401 granville_tenkan 逆指値1742.5 SL1637 単元100 ｜
模擬 9551 granville_oshime 指値3502.4 SL3485 単元100 ｜
模擬 2492 granville_oshime 指値753.9 SL750.1 単元100 ｜
模擬 4373 granville_oshime 指値1182.8 SL1176.9 単元100 ｜
模擬 6862 granville_rebound 指値3000 SL2303 単元100 ｜
模擬 7609 granville_rebound 指値3755 SL3335 単元100 ｜
模擬 6742 granville_rebound 指値844 SL766 単元100 ｜
模擬 見送り ｜
```

## PASS内訳
- PASS 101件 = 提案 61件（✅即時可55／⏳待機・確認足待ち1／⏸位置不適4／⏸トラップ疑い1） + 常駐観測（提案なし）9件 + 除外 31件（型不一致2（うち十字線0）/材料後出し5/鮮度切れ24/その他0）
  - 除外 1960 サンテック: ⛔提案なし(指名鮮度切れ 12営業日)
  - 除外 4471 三洋化成工業: ⛔提案なし(指名鮮度切れ 11営業日)
  - 除外 6135 牧野フライス製作所: ⛔提案なし(指名鮮度切れ 17営業日)
  - 除外 4634 ａｒｔｉｅｎｃｅ（ａｒｔｉｅｎ）: ⛔提案なし(指名鮮度切れ 11営業日)
  - 除外 9934 因幡電機産業: ⛔提案なし(指名鮮度切れ 17営業日)
  - 除外 6454 マックス: ⛔提案なし(指名鮮度切れ 16営業日)
  - 除外 4042 東ソー: ⛔提案なし(指名鮮度切れ 11営業日)
  - 除外 5803 Fujikura Ltd.: ⛔提案なし(材料後出し)
  - 除外 4062 イビデン: ⛔提案なし(材料後出し)
  - 除外 4368 扶桑化学工業: ⛔提案なし(指名鮮度切れ 15営業日)
  - 除外 6323 ローツェ: ⛔提案なし(指名鮮度切れ 13営業日)
  - 除外 1961 三機工業: ⛔提案なし(指名鮮度切れ 14営業日)
  - 除外 4022 ラサ工業: ⛔提案なし(指名鮮度切れ 14営業日)
  - 除外 6965 浜松ホトニクス: ⛔提案なし(指名鮮度切れ 15営業日)
  - 除外 8601 大和証券グループ本社: ⛔提案なし(材料後出し)
  - 除外 9616 共立メンテナンス: ⛔提案なし(材料後出し)
  - 除外 6744 能美防災: ⛔提案なし(指名鮮度切れ 17営業日)
  - 除外 4507 塩野義製薬: ⛔提案なし(指名鮮度切れ 13営業日)
  - 除外 8056 ＢＩＰＲＯＧＹ: ⛔提案なし(指名鮮度切れ 16営業日)
  - 除外 6745 ホーチキ: ⛔提案なし(指名鮮度切れ 16営業日)
  - 除外 9735 セコム: ⛔提案なし(指名鮮度切れ 12営業日)
  - 除外 9824 Senshu Electric Co., Ltd.: ⛔型不一致(既に支持帯以下)
  - 除外 7970 Shin-Etsu Polymer Co., Ltd.: ⛔型不一致(既に支持帯以下)
  - 除外 3547 UNISIA HOLDINGS CO.: ⛔提案なし(材料後出し)
  - 除外 6877 ＯＢＡＲＡ　ＧＲＯＵＰ（ＯＢＡＲＡＧ）: ⛔提案なし(指名鮮度切れ 15営業日)
  - 除外 6317 Kitagawa Corporation: ⛔提案なし(指名鮮度切れ 13営業日)
  - 除外 5256 Fusic Co.,Ltd.: ⛔提案なし(指名鮮度切れ 11営業日)
  - 除外 6958 日本シイエムケイ: ⛔提案なし(指名鮮度切れ 17営業日)
  - 除外 7826 フルヤ金属: ⛔提案なし(指名鮮度切れ 14営業日)
  - 除外 7213 LECIP Holdings Corporation: ⛔提案なし(指名鮮度切れ 12営業日)
  - 除外 4025 多木化学: ⛔提案なし(指名鮮度切れ 14営業日)

## 5手法銘柄
- 4249 MORIROKU COMPANY LTD.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜2773｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜2793｜💰—
- 7637 Hakudo Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜3300｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 4434 Serverworks Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜2854｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調｜💎割安｜PASS｜1223｜💰12.2万円｜momentum 逆指値1228 SL1153.4 上限1240.3 乖離0.4%・✅即時可｜⚠日程不明 📐進捗 上振れ 44.7%
  > 【業態】証券・商品（外国為替証拠金取引・金融向けシステム・コンサルティング関連）
  > 【いま】終値1,223円・直近5日+6.91%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】💎割安（6.0/7）— PER5.33倍・PEG0.116・52週57.1% ／ 💰単元12.2万円
  > 【戦略】当日高値超えの逆指値1228円で順張り参戦を検討。上限1240.3円・SL1153.4円目安
- 212A FIT EASY Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2720｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） 📋カルテ窓 12/15(残11営業日)
- 4286 CL Holdings Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜1625｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3210｜💰—｜⚠日程不明
- 2975 Star Mica Holdings Co., Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜1062｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 6071 IBJ, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜824｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 4377 Ｇ－ワンキャリア｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2445｜💰—｜⚠日程不明
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜567｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 4258 AMIYA Corporation｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜6010｜💰—｜⚠日程不明
- 1435 robot home Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜159｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 5821 Hirakawa Hewtech Corp.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜3475｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 558A SQUEEZE Inc.｜kenmo_momentum｜⚡好調｜🟡やや割高｜FAIL_INSEN｜6460｜💰—｜⚠日程不明
- 8151 東陽テクニカ｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜1790｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 9554 AViC Co. Ltd.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜1550｜💰—｜⚠日程不明
- 262A INTERMESTIC INC.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜1462｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 3798 ULS Group Incorporated｜kenmo_momentum｜✅順調｜💎割安｜FAIL_INSEN｜468｜💰—｜⚠日程不明
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜1145｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 6943 ＮＫＫスイッチズ｜kenmo_newhigh｜🚀確変｜🟢値頃｜PASS｜7050｜💰70.5万円｜momentum 逆指値7060 SL6627 上限7130.6 乖離0.1%・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（43300円）
  > 【業態】産業用小型スイッチ製造大手。トグルスイッチに定評。日・アジアで生産、北米向け大。
  > 【いま】終値7,050円・直近5日+4.60%（材料未確認）
  > 【調子】🚀確変（12/13）
  > 【水準】🟢値頃（5.0/7）— PER6.86倍・PEG0.034・52週94.6% ／ 💰単元70.5万円
  > 【戦略】当日高値超えの逆指値7060円で順張り参戦を検討。上限7130.6円・SL6627円目安／⚠1単元リスク43300円（枠超過）
- 1960 サンテック｜kenmo_newhigh｜⚡好調｜⚪妥当｜PASS｜1790｜💰17.9万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明 📐進捗 上振れ 62.5%
  > 【業態】独立系の電気工事大手。電力・民間・公共に展開。海外工事でも実績。
  > 【いま】終値1,790円・直近5日+9.08%（材料未確認）
  > 【調子】⚡好調（6/13） — 質注意
  > 【水準】⚪妥当（4.0/7）— PER8.87倍・PEG0.656・52週86.1% ／ 💰単元17.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 6238 フリュー｜kenmo_newhigh｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1855｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 9204 Skymark Airlines Inc.｜kenmo_newhigh｜🔻悪化｜🔴過熱｜FAIL_INSEN｜569｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 5711 三菱マテリアル｜choruko_reversal｜🚀確変｜💎割安｜FAIL_UWAHIGE｜3978｜💰—｜⚠日程不明
- 8336 Musashino Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜2365｜💰—｜⚠日程不明
- 9107 Kawasaki Kisen Kaisha, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜PASS｜3195｜💰31.9万円｜reversal 指値3195 SL2992・✅即時可｜⚠日程不明
  > 【業態】海運大手3社の一角。バラ積み船強化。鉄鋼原料、自動車船、LNG輸送が中心。
  > 【いま】終値3,195円・直近5日+6.50%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.0/7）— PER9.88倍・PEG0.133・52週73.5% ／ 💰単元31.9万円
  > 【戦略】当日終値3195円の指値で反転を取りにいく。SL2992円（直近5日安値）
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜6110｜💰—｜⚠日程不明
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1676｜💰—｜⚠日程不明
- 6474 Nachi-Fujikoshi Corp.｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜969｜💰9.7万円｜reversal 指値969 SL901・✅即時可｜⚠日程不明 📐進捗 上振れ 57.3%
  > 【業態】未取得（次回以降に取得）
  > 【いま】終値969円・直近5日+7.79%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（7.0/7）— PER14.08倍・PEG0.239・52週33.2% ／ 💰単元9.7万円
  > 【戦略】当日終値969円の指値で反転を取りにいく。SL901円（直近5日安値）
- 4471 三洋化成工業｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜1441｜💰14.4万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明 📐進捗 上振れ 38.0%
  > 【業態】界面制御技術が主軸。車関連、電池、メディカル注力。高吸水性樹脂事業は撤退。
  > 【いま】終値1,441円・直近5日+6.98%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER10.13倍・PEG0.237・52週46.7% ／ 💰単元14.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 5703 日本軽金属ホールディングス（日軽金ＨＤ）｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜2486｜💰—｜⚠日程不明
- 6135 牧野フライス製作所｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜2652｜💰26.5万円｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 📐進捗 上振れ 27.2%
  > 【業態】工作機械大手。マシニングセンタ、放電加工機が主力。レーザ加工機にも注力。
  > 【いま】終値2,652円・直近5日+5.24%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER10.60倍・PEG0.295・52週42.9% ／ 💰単元26.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 6914 OPTEX GROUP Company Limited｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜2852｜💰28.5万円｜reversal 指値2852 SL2666・✅即時可｜⚠日程不明
  > 【業態】防犯用、自動ドアなど各種センサー大手。FAや画像検査用も。M&Aで海外展開。
  > 【いま】終値2,852円・直近5日+7.34%・📌その他重要開示シーシーエスとHPCシステムズ、AI外観検査の課題解決に向けた協業を強化
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER13.20倍・PEG0.377・52週21.3% ／ 💰単元28.5万円
  > 【戦略】当日終値2852円の指値で反転を取りにいく。SL2666円（直近5日安値）
- 167A リョーサン菱洋ホールディングス（リョー菱ＨＤ）｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3045｜💰—｜⚠日程不明
- 4188 三菱ケミカルグループ｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜1068.5｜💰—｜⚠日程不明
- 6588 東芝テック｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2528｜💰—｜⚠日程不明
- 6724 セイコーエプソン｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜2816｜💰—｜⚠日程不明
- 6952 カシオ｜choruko_reversal｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2131｜💰—｜⚠日程不明
- 8084 ＲＹＯＤＥＮ｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜2165｜💰—｜⚠日程不明
- 8133 伊藤忠エネクス｜choruko_reversal｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1978｜💰—｜⚠日程不明
- 8154 加賀電子｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜4920｜💰—｜⚠日程不明
- 6448 ブラザー工業（ブラザー）｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜4412｜💰—｜⚠日程不明
- 4634 ａｒｔｉｅｎｃｅ（ａｒｔｉｅｎ）｜choruko_reversal｜⚡好調｜⚪妥当｜PASS｜5090｜💰50.9万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明 📐進捗 上振れ 13.7%
  > 【業態】凸版印刷系で印刷インキの国内最大手。液晶パネル用顔料、フィルム、樹脂が柱。
  > 【いま】終値5,090円・直近5日+6.82%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（4.0/7）— PER12.56倍・PEG0.397・52週93.1% ／ 💰単元50.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 5186 ニッタ｜choruko_reversal｜⚡好調｜⚪妥当｜PASS｜6520｜💰65.2万円｜reversal 指値6520 SL5880・✅即時可｜⚠日程不明 📐進捗 上振れ 21.2% ⚠1単元でリスク枠超過（64000円）
  > 【業態】伝動用ベルト大手。産業機械向け主力。自動車ホース、半導体関連なども強み。
  > 【いま】終値6,520円・直近5日+8.67%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（4.0/7）— PER11.94倍・PEG0.554・52週75.2% ／ 💰単元65.2万円
  > 【戦略】当日終値6520円の指値で反転を取りにいく。SL5880円（直近5日安値）／⚠1単元リスク64000円（枠超過）
- 3116 Toyota Boshoku Corp.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜2050｜💰—｜⚠日程不明
- 7004 Kanadevia Corporation｜choruko_reversal｜⚠減速｜💎割安｜FAIL_UWAHIGE｜997｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 5463 丸一鋼管（丸一管）｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜1607｜💰—｜⚠日程不明
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2840｜💰—｜⚠日程不明
- 4633 Sakata Inx Corp.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2495｜💰—｜⚠日程不明
- 6473 ジェイテクト｜choruko_reversal｜⚠減速｜🟢値頃｜FAIL_UWAHIGE｜1978.5｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 4206 アイカ工業｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜4185｜💰—｜⚠日程不明
- 9037 Hamakyorex Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜1592｜💰—｜⚠日程不明
- 5444 大和工業｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜11085｜💰—｜⚠日程不明
- 1968 Taihei Dengyo Kaisha, Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2316｜💰—｜⚠日程不明
- 9934 因幡電機産業｜choruko_reversal｜⚡好調｜🟢値頃｜PASS｜2599｜💰26.0万円｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 【業態】卸売業
  > 【いま】終値2,599円・直近5日+4.11%・🔁自己株式取得配当予想の修正（増配）及び自己株式取得に係る事項の決定に関するお知らせ
  > 【調子】⚡好調（5/13）
  > 【水準】🟢値頃（5.0/7）— PER12.37倍・PEG1.486・52週18.9% ／ 💰単元26.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 6432 Takeuchi Mfg.Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜7120｜💰—｜⚠日程不明
- 1721 コムシスホールディングス｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜5504｜💰—｜⚠日程不明
- 1926 ライト工業（ライト）｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1030｜💰—｜⚠日程不明
- 4403 日油｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜2587.5｜💰—｜⚠日程不明
- 6454 マックス｜choruko_reversal｜⚡好調｜🟡やや割高｜PASS｜1847｜💰18.5万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明
  > 【業態】ホチキスとくぎ打ち機最大手。消耗品が収益の柱。子会社で車椅子製販。
  > 【いま】終値1,847円・直近5日+5.30%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🟡やや割高（2.0/7）— PER21.01倍・PEG2.014・52週74.8% ／ 💰単元18.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 9302 三井倉庫ホールディングス｜choruko_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜3270｜💰—｜⚠日程不明
- 9960 トーテック｜choruko_reversal｜⚡好調｜🟡やや割高｜PASS｜4605｜💰46.0万円｜momentum 逆指値4610 SL4328.7 上限4656.1 乖離0.1%・✅即時可｜⚠日程不明 📐進捗 上振れ 11.8%
  > 【業態】空調機器・関連機器専門商社で首位。設計・施工・保守の工事部門を拡大。
  > 【いま】終値4,605円・直近5日+15.13%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🟡やや割高（2.0/7）— PER13.12倍・PEG1.555・52週100.0% ／ 💰単元46.0万円
  > 【戦略】当日高値超えの逆指値4610円で順張り参戦を検討。上限4656.1円・SL4328.7円目安
- 6845 アズビル｜choruko_reversal｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜1616｜💰—｜⚠日程不明
- 4272 Nippon Kayaku Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜1848.5｜💰—｜⚠日程不明
- 1663 K&O Energy Group, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1897｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 4042 東ソー｜choruko_reversal｜✅順調｜⚪妥当｜PASS｜2518｜💰25.2万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 【業態】塩ビ・苛性ソーダ・石化大手。高機能材に強み。水処理、バイオ等の先端事業も。
  > 【いま】終値2,518円・直近5日+6.97%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】⚪妥当（3.0/7）— PER13.14倍・PEG56.570・52週34.7% ／ 💰単元25.2万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 4975 JCU Corporation｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜5260｜💰—｜⚠日程不明
- 5021 コスモＨＤ｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜3409｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 9301 三菱倉｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜1288｜💰—｜⚠日程不明
- 6750 エレコム｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜1901｜💰—｜⚠日程不明
- 4768 OTSUKA CORPORATION｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜3973｜💰—｜⚠日程不明
- 6277 Hosokawa Micron Corporation｜choruko_reversal｜✅順調｜🔴過熱｜PASS｜6470｜💰64.7万円｜reversal 指値6470 SL5480・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（99000円）
  > 【業態】粉体関連装置の最大手。プラスチック薄膜関連事業も。日清エンジと提携。
  > 【いま】終値6,470円・直近5日+20.04%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（0.0/7）— PER22.06倍・PEG10.353・52週78.6% ／ 💰単元64.7万円
  > 【戦略】当日終値6470円の指値で反転を取りにいく。SL5480円（直近5日安値）／⚠1単元リスク99000円（枠超過）
- 1662 Japan Petroleum Exploration Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜PASS｜1551｜💰15.5万円｜reversal 指値1551 SL1443・✅即時可｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 38.3%
  > 【業態】資源開発大手。原油・天然ガスの探鉱、開発、生産。国内で天然ガス・インフラ事業。
  > 【いま】終値1,551円・直近5日+5.73%（材料未確認）
  > 【調子】⚠減速（3/13） — 質注意
  > 【水準】⚪妥当（4.0/7）— PER5.67倍・PEG—・52週14.5% ／ 💰単元15.5万円
  > 【戦略】当日終値1551円の指値で反転を取りにいく。SL1443円（直近5日安値）
- 1951 エクシオグループ（エクシオＧ）｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜2504.5｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 4028 石原産業｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜2615｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 5602 栗本鐵工所（栗本鉄）｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1484｜💰—｜⚠日程不明
- 6804 ホシデン｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜2186｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 4095 Nihon Parkerizing Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜1687｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 5201 AGC Inc.｜choruko_reversal｜🔻悪化｜🟡やや割高｜PASS｜4883｜💰48.8万円｜reversal 指値4883 SL4526・✅即時可｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 46.2% ⚠1単元でリスク枠超過（35700円）
  > 【業態】ガラスで世界トップ級。電子部材、化学品も。ディスプレーや自動車向け強み。
  > 【いま】終値4,883円・直近5日+8.41%（材料未確認）
  > 【調子】🔻悪化（3/13） — 税引前代替
  > 【水準】🟡やや割高（2.0/7）— PER25.93倍・PEG—・52週9.9% ／ 💰単元48.8万円
  > 【戦略】当日終値4883円の指値で反転を取りにいく。SL4526円（直近5日安値）／⚠1単元リスク35700円（枠超過）
- 6741 日本信号｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜1576｜💰—｜⚠日程不明
- 9303 Sumitomo Warehouse Co., Ltd.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜3765｜💰—｜⚠日程不明
- 4043 Tokuyama Corporation｜choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜3635｜💰—｜⚠日程不明
- 1979 大気社｜choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_INSEN｜3455｜💰—｜⚠日程不明
- 4008 住友精化｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜1333｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 4061 Denka Co., Ltd.｜choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_INSEN｜2823｜💰—｜⚠日程不明
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜115100｜💰—｜⚠日程不明
- 9468 カドカワ｜choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜3458｜💰—｜⚠日程不明
- 4746 東計電算｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜1773｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 8508 J Trust Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜626｜💰—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 9722 藤田観光｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜2777｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 6436 アマノ｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜3474｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜1877｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 2109 ＤＭ三井製糖｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜3525｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 6379 レイズネク｜choruko_reversal｜⚠減速｜🔴過熱｜PASS｜993｜💰9.9万円｜reversal 指値993 SL912・✅即時可｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 21.9%
  > 【業態】ENEOS系、石油精製プラント補修首位。プラント保守、建設に強み。産業領域拡大。
  > 【いま】終値993円・直近5日+9.24%（材料未確認）
  > 【調子】⚠減速（0/13） — 質注意
  > 【水準】🔴過熱（2.0/7）— PER17.83倍・PEG—・52週78.6% ／ 💰単元9.9万円
  > 【戦略】当日終値993円の指値で反転を取りにいく。SL912円（直近5日安値）
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜1260｜💰—｜⚠日程不明
- 7157 Lifenet Insurance Company｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜🟢値頃｜FAIL_INSEN｜1188｜💰—｜⚠日程不明
- 7167 めぶきフィナンシャルグループ｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜1434.5｜💰—｜⚠日程不明
- 4293 セプテーニ・ホールディングス（セプテニＨＤ）｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜459｜💰—｜⚠日程不明
- 8032 紙パル商｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜1131｜💰—｜⚠日程不明
- 5019 出光興産｜choruko_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜1246｜💰—｜⚠日程不明
- 6141 DMG MORI CO., LTD.｜choruko_reversal｜取得不可｜⏸判定不能｜PASS｜2605｜💰26.1万円｜reversal 指値2605 SL2414.5・✅即時可｜⚠日程不明
  > 【業態】機械（工作機械・機械・FA関連関連）
  > 【いま】終値2,605円・直近5日+10.31%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⏸判定不能（—/7）— PER26.23倍・PEG—・52週17.8% ／ 💰単元26.1万円
  > 【戦略】当日終値2605円の指値で反転を取りにいく。SL2414.5円（直近5日安値）
- 7177 ＧＭＯフィナンシャルホールディングス｜choruko_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜1040｜💰—｜⚠日程不明
- 3131 Shinden Hightex Corp.｜stf_kakuhen｜🚀確変｜💎割安｜PASS｜7120｜💰71.2万円｜momentum 逆指値7220 SL6777.4 上限7292.2 乖離1.4%・✅即時可｜⚠日程不明 📐進捗 上振れ 32.9% ⚠1単元でリスク枠超過（44260円）
  > 【業態】液晶モジュール、半導体、電子機器、バッテリの専門商社。韓国LG、SK製品が主力。
  > 【いま】終値7,120円・直近5日+16.72%（材料未確認）
  > 【調子】🚀確変（13/13）
  > 【水準】💎割安（6.0/7）— PER3.36倍・PEG0.003・52週70.1% ／ 💰単元71.2万円
  > 【戦略】当日高値超えの逆指値7220円で順張り参戦を検討。上限7292.2円・SL6777.4円目安／⚠1単元リスク44260円（枠超過）
- 6969 松尾電機｜stf_kakuhen｜🔥絶好調｜💎割安｜FAIL_INSEN｜1068｜💰—｜⚠日程不明
- 4410 ハリマ化成グループ（ハリマ化成Ｇ）｜stf_kakuhen｜🔥絶好調｜💎割安｜FAIL_INSEN｜1276｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 3205 ダイドー｜stf_kakuhen｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜732｜💰—｜⚠日程不明
- 5246 ＥＬＥＭＥＮＴＳ｜stf_kakuhen｜🔥絶好調｜🟢値頃｜PASS｜813｜💰8.1万円｜momentum 逆指値819 SL768.9 上限827.2 乖離0.7%・⏸位置不適(25MA下 -11.47%)｜⚠日程不明 ⚠市場に劣後 RS20 -18.9pt
  > 【業態】生体認証・画像解析・機械学習技術を活用したオンライン本人確認サービスを展開。
  > 【いま】終値813円・直近5日+7.54%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.0/7）— PER73.91倍・PEG0.370・52週37.9% ／ 💰単元8.1万円
  > 【戦略】当日高値超えの逆指値819円で順張り参戦を検討。上限827.2円・SL768.9円目安
- 5832 ちゅうぎんフィナンシャルグループ（ちゅうぎんＦ）｜stf_kakuhen｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3323｜💰—｜⚠日程不明
- 7942 ＪＳＰ｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3140｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 9962 ミスミグループ本社（ミスミＧ）｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3709｜💰—｜⚠日程不明
- 4180 Appier Group, Inc.｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1400｜💰—｜⚠日程不明
- 9110 ＮＳユナイテッド海運（ユナイテド海）｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜10560｜💰—｜⚠日程不明
- 3994 マネーフォワード｜stf_kakuhen｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜6738｜💰—｜⚠日程不明
- 9766 コナミグループ（コナミＧ）｜stf_kakuhen｜🔥絶好調｜🟡やや割高｜PASS｜31050｜💰310.5万円｜momentum 逆指値31100 SL29187 上限31411.0 乖離0.2%・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（191300円）
  > 【業態】家庭・携帯用ゲームが主力。スポーツ施設で首位。健康施設、カジノ機など多角化。
  > 【いま】終値31,050円・直近5日+4.42%（材料未確認）
  > 【調子】🔥絶好調（8/13） — 税引前代替
  > 【水準】🟡やや割高（2.0/7）— PER31.18倍・PEG0.838・52週96.0% ／ 💰単元310.5万円
  > 【戦略】当日高値超えの逆指値31100円で順張り参戦を検討。上限31411.0円・SL29187円目安／⚠1単元リスク191300円（枠超過）
- 2331 ＡＬＳＯＫ｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜1406.5｜💰—｜⚠日程不明
- 3091 ブロンコビリー｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜2884｜💰—｜⚠日程不明
- 6758 ソニーグループ｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜4462｜💰—｜⚠日程不明
- 6850 チノー｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1921｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 4503 アステラス製薬（アステラス）｜stf_kakuhen｜⚡好調｜🟡やや割高｜FAIL_INSEN｜2893｜💰—｜⚠日程不明
- 1980 ダイダン｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3490｜💰—｜⚠日程不明
- 4417 グローバルセキュリティエキスパート（Ｇセキュリ）｜stf_kakuhen｜⚡好調｜🔴過熱｜FAIL_INSEN｜8490｜💰—｜⚠日程不明
- 6016 ジャパンエンジン｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜9800｜💰—｜⚠日程不明
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜FAIL_INSEN｜4150｜💰—｜⚠日程不明
- 3932 アカツキ｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜PASS｜1571｜💰15.7万円｜momentum 逆指値1581 SL1485.2 上限1596.8 乖離0.6%・✅即時可｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
  > 【業態】スマホゲームの企画・開発・運営。ゲーム、コミック配信を軸にIPコンテンツ領域を拡大。
  > 【いま】終値1,571円・直近5日+14.25%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】⚪妥当（4.2/7）— PER—倍・PEG—・52週98.8% ／ 💰単元15.7万円
  > 【戦略】当日高値超えの逆指値1581円で順張り参戦を検討。上限1596.8円・SL1485.2円目安
- 9434 ソフトバンク｜stf_kakuhen｜取得不可｜⚪妥当｜FAIL_INSEN｜232.8000030517578｜💰—｜⚠日程不明
- 7366 ＬＩＴＡＬＩＣＯ（りたりこ）｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_INSEN｜1987｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 9048 名古屋鉄道｜value_gap｜⚡好調｜⚪妥当｜FAIL_INSEN｜1944｜💰—｜⚠日程不明

## グランビル銘柄
- 9279 GIFT HOLDINGS INC.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜2393｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） 📋カルテ窓 12/15(残11営業日)
- 3252 JINUSHI Co.,Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜2885｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 7419 Nojima Co.,Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜1279｜💰—｜⚠日程不明
- 3002 グンゼ｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜4335｜💰—｜⚠日程不明
- 141A TRIAL Holdings.Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3760｜💰—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 3402 Toray Industries, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜1451.5｜💰—｜⚠日程不明
- 4523 エーザイ｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜5519｜💰—｜⚠日程不明
- 6744 能美防災｜granville_tenkan｜🔥絶好調｜⚪妥当｜PASS｜4760｜💰47.6万円｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 📐進捗 上振れ 62.2%
  > 【業態】セコム傘下の総合防災機器大手。防災・火災報知設備に強み。メンテ事業拡大。
  > 【いま】終値4,760円・直近5日+10.96%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】⚪妥当（3.0/7）— PER16.78倍・PEG0.749・52週82.3% ／ 💰単元47.6万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 3964 オークネット｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜1245｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 9006 Keikyu Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜1528.5｜💰—｜⚠日程不明
- 9075 福山通運｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜6170｜💰—｜⚠日程不明
- 2730 Edion Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜2521｜💰—｜⚠日程不明
- 7730 Mani, Inc.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜1582｜💰—
- 4507 塩野義製薬｜granville_tenkan｜⚡好調｜🟡やや割高｜PASS｜3326｜💰33.3万円｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明 📐進捗 上振れ 12.5%
  > 【業態】抗HIV薬が大型化。高脂血症薬、鎮痛、感染分野に強み。海外進出本格化。
  > 【いま】終値3,326円・直近5日+6.57%（材料未確認）
  > 【調子】⚡好調（7/13） — 税引前代替
  > 【水準】🟡やや割高（2.0/7）— PER13.32倍・PEG—・52週63.2% ／ 💰単元33.3万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 3491 ＧＡ　ｔｅｃｈｎｏｌｏｇｉｅｓ（ＧＡテクノ）｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜1387｜💰—
- 1938 NIPPON RIETEC CO., LTD.｜granville_tenkan｜⚡好調｜🟢値頃｜PASS｜2744｜💰27.4万円｜momentum 逆指値2759 SL2592.5 上限2786.6 乖離0.5%・✅即時可｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 📐進捗 上振れ 70.9%
  > 【業態】総合電気設備工事会社。鉄道に強くJR東へ依存大。電力・通信向けも展開。
  > 【いま】終値2,744円・直近5日+9.02%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟢値頃（5.0/7）— PER9.76倍・PEG0.639・52週57.0% ／ 💰単元27.4万円
  > 【戦略】当日高値超えの逆指値2759円で順張り参戦を検討。上限2786.6円・SL2592.5円目安
- 1941 中電工｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜5240｜💰—｜⚠日程不明
- 3496 アズーム｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜3650｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3005｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 2502 Asahi Group Holdings, Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜1751.5｜💰—｜⚠日程不明
- 6099 エラン｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜768｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 8934 Sun Frontier Fudousan Co., Ltd.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜2324｜💰—｜⚠日程不明
- 4554 Fuji Pharma Co., Ltd.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜1670｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 5930 Bunka Shutter Co., Ltd.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜1889｜💰—｜⚠日程不明
- 7606 ＴＡＢＡＹＡホールディングス｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜2571｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 8016 オンワード HD｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜779｜💰—｜⚠日程不明
- 8804 東京建物｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜3300｜💰—｜⚠日程不明
- 2206 江崎グリコ｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜5037｜💰—｜⚠日程不明
- 9513 Electric Power Development Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜4009｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 4091 Nippon Sanso Holdings Corporation｜granville_tenkan｜⚡好調｜🔴過熱｜PASS｜6287｜💰62.9万円｜momentum 逆指値6325 SL5936.1 上限6388.2 乖離0.6%・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（38890円）
  > 【業態】三菱ケミカルグループ傘下で工業用ガスはトップ。電子向け世界3強。魔法瓶サーモスも。
  > 【いま】終値6,287円・直近5日+10.03%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】🔴過熱（0.0/7）— PER20.78倍・PEG2.584・52週89.1% ／ 💰単元62.9万円
  > 【戦略】当日高値超えの逆指値6325円で順張り参戦を検討。上限6388.2円・SL5936.1円目安／⚠1単元リスク38890円（枠超過）
- 4568 第一三共｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜2855.5｜💰—｜⚠日程不明
- 1911 Sumitomo Forestry Co., Ltd.｜granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_INSEN｜1125.5｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 2488 ＪＴＰ｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜1356｜💰—｜⚠日程不明
- 417A ブルーゾーンホールディングス｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜1959.5｜💰—｜⚠日程不明
- 9418 Ｕ－ＮＥＸＴ　ＨＯＬＤＩＮＧＳ｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜1864｜💰—｜⚠日程不明
- 9065 Sankyu Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜1571｜💰—｜⚠日程不明
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_INSEN｜2317｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 6412 Heiwa Holdings Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜2030｜💰—｜⚠日程不明
- 9956 Valor Holdings Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜1501｜💰—｜⚠日程不明
- 8056 ＢＩＰＲＯＧＹ｜granville_tenkan｜✅順調｜⚪妥当｜PASS｜5020｜💰50.2万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 📐進捗 遅れ -25.7%
  > 【業態】大日本印刷系の情報システム大手。クラウド事業に注力。金融、流通、空運に強み。
  > 【いま】終値5,020円・直近5日+3.61%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（3.0/7）— PER15.07倍・PEG1.590・52週50.1% ／ 💰単元50.2万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 9045 Keihan Holdings Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜3188｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜898.5｜💰—｜⚠日程不明
- 4204 Sekisui Chemical Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜2644.5｜💰—｜⚠日程不明
- 4540 Tsumura & Co.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3997｜💰—｜⚠日程不明
- 5423 Tokyo Steel Manufacturing Co., Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_INSEN｜1729｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 6745 ホーチキ｜granville_tenkan｜✅順調｜🔴過熱｜PASS｜2177｜💰21.8万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 📐進捗 上振れ 23.9%
  > 【業態】火災報知器大手。防災関連で2位。ALSOKと業務提携。情報通信システムも。
  > 【いま】終値2,177円・直近5日+15.19%・📌その他重要開示Notice Regarding Reorganization of UK Subsidiaries
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER18.05倍・PEG14.284・52週82.0% ／ 💰単元21.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 2264 Morinaga Milk Industry Co., Ltd.｜granville_tenkan｜➖横ばい｜⚪妥当｜FAIL_INSEN｜1213.5｜💰—｜⚠日程不明
- 8801 三井不動産｜granville_tenkan｜➖横ばい｜⚪妥当｜FAIL_INSEN｜1516.5｜💰—｜⚠日程不明
- 8803 Heiwa Real Estate Co., Ltd.｜granville_tenkan｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜2312｜💰—｜⚠日程不明
- 9007 Odakyu Electric Railway Co., Ltd.｜granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_INSEN｜1769.5｜💰—｜⚠日程不明
- 4528 ONO Pharmaceutical Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜2603.5｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 9735 セコム｜granville_tenkan｜➖横ばい｜🔴過熱｜PASS｜7570｜💰75.7万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明 📐進捗 上振れ 16.0%
  > 【業態】警備最大手。賃貸センサー付システム警備が主力。防災、在宅医療など。海外強化。
  > 【いま】終値7,570円・直近5日+4.85%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER28.08倍・PEG—・52週92.8% ／ 💰単元75.7万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 9025 Konoike Transport Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜2780｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 9404 Nippon Television Holdings, Inc.｜granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_INSEN｜2829｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 6072 ERTH Group Co.,Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜842｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 1928 積水ハウス｜granville_tenkan｜⚠減速｜🟡やや割高｜FAIL_INSEN｜3452｜💰—｜⚠業績基調が下向き（⚠減速）
- 9869 Kato Sangyo Co., Ltd.｜granville_tenkan｜⚠減速｜🟡やや割高｜FAIL_INSEN｜6670｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 9401 東京放送ホールディングス｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜6281｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 9936 Ohsho Food Service Corp.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜2956｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜2969｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 9605 Toei Company, Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_INSEN｜6150｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 7181 JAPAN POST INSURANCE Co., Ltd.｜granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜1823｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜1386｜💰—｜⚠日程不明
- 3182 オイシックス｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜1754｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 4543 Terumo Corporation｜granville_tenkan｜業績データ取得不可(経常益予想非開示)｜🟡やや割高｜FAIL_INSEN｜2568.5｜💰—｜⚠日程不明
- 3401 Teijin Limited｜granville_tenkan｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜PASS｜1735.5｜💰17.4万円｜momentum 逆指値1742.5 SL1637 上限1759.9 乖離0.4%・✅即時可｜⚠日程不明
  > 【業態】合繊大手。炭素繊維で世界2位。化成品と医薬医療の3本柱。ヘルスケア事業も。
  > 【いま】終値1,735.5円・直近5日+5.47%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】⏸判定不能（—/7）— PER6.70倍・PEG—・52週76.2% ／ 💰単元17.4万円
  > 【戦略】当日高値超えの逆指値1742.5円で順張り参戦を検討。上限1759.9円・SL1637円目安
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜2559｜💰—｜⚠日程不明
- 4765 ＳＢＩグローバルアセットマネジメント｜granville_tenkan｜取得不可｜⏸判定不能｜FAIL_INSEN｜594｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 8273 Izumi Co., Ltd.｜granville_tenkan｜—｜—｜FAIL_INSEN｜1007｜💰—｜⚠日程不明
- 7480 スズデン｜granville_oshime｜🚀確変｜⚪妥当｜FAIL_INSEN｜3495｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 6574 コンヴァノ｜granville_oshime｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜837｜💰—｜⚠日程不明
- 9824 Senshu Electric Co., Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜PASS｜6990｜💰69.9万円｜⛔型不一致(既に支持帯以下)
  > 【業態】電線専門商社。FA・機器・通信・電力向け電線、光ファイバーが軸。即納制に強み。
  > 【いま】終値6,990円・直近5日+7.54%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.0/7）— PER13.01倍・PEG0.324・52週58.0% ／ 💰単元69.9万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4611 Dai Nippon Toryo Company, Limited｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1910｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 8388 阿波銀行｜granville_oshime｜🔥絶好調｜💎割安｜FAIL_INSEN｜1656｜💰—｜⚠日程不明
- 9551 METAWATER Co.Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜PASS｜3675｜💰36.8万円｜oshime 指値3502.4 SL3485 乖離-4.7%・✅即時可｜⚠日程不明 📐進捗 遅れ -71.7%
  > 【業態】上下水処理設備工事で首位級。処理機の販売・運営も。水資源循環に強み。
  > 【いま】終値3,675円・直近5日+7.14%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】🟢値頃（5.0/7）— PER13.38倍・PEG0.427・52週60.6% ／ 💰単元36.8万円
  > 【戦略】3502.4円までの押し目を指値で待つ。SL3485円（25日線基準）
- 3968 セグエグループ｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜789｜💰—｜⚠日程不明
- 7537 Marubun Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2050｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2120｜💰—｜⚠日程不明
- 4443 Ｓａｎｓａｎ｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2035｜💰—｜⚠日程不明
- 3673 ブロードリーフ｜granville_oshime｜⚡好調｜💎割安｜FAIL_UWAHIGE｜323｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 7970 Shin-Etsu Polymer Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜PASS｜2338｜💰23.4万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】信越化学系樹脂加工メーカー。ウエハ容器が主力。車載タッチスイッチや住生活資材も。
  > 【いま】終値2,338円・直近5日+5.03%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】⚪妥当（4.0/7）— PER15.94倍・PEG0.559・52週62.7% ／ 💰単元23.4万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 2492 インフォマート（インフォＭＴ）｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜826｜💰8.3万円｜oshime 指値753.9 SL750.1 乖離-8.7%・⏳待機: 到達まで乖離-8.7%｜⚠日程不明
  > 【業態】企業間取引をデジタル化するプラットフォームの運営。契約書サービスなども展開。
  > 【いま】終値826円・直近5日+18.85%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟡やや割高（2.0/7）— PER71.21倍・PEG1.010・52週99.6% ／ 💰単元8.3万円
  > 【戦略】753.9円までの押し目を指値で待つ。SL750.1円（25日線基準）
- 456A Human Made Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1850｜💰—
- 3547 UNISIA HOLDINGS CO.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜1886｜💰18.9万円｜⛔提案なし(材料後出し)｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
  > 【業態】居酒屋「串カツ田中」の直営・FC。関東中心に展開。非アルコール店やテイクアウト進出。
  > 【いま】終値1,886円・直近5日-1.05%・📌その他重要開示（開示事項の経過）連結子会社における孫会社の株式譲渡完了に関するお知らせ
  > 【調子】⚡好調（7/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER40.91倍・PEG126.415・52週58.6% ／ 💰単元18.9万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 7678 ASAKUMA CO.,LTD.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜4225｜💰—
- 4674 クレスコ｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜1809｜💰—｜⚠日程不明
- 2384 ＳＢＳホールディングス｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜5560｜💰—｜⚠日程不明
- 4498 Cybertrust Japan Co.Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜1589｜💰—｜⚠日程不明
- 6947 図研｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜5220｜💰—｜⚠日程不明
- 2326 Digital Arts Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜5790｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 4475 Hennge K.K.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜2714｜💰—｜⚠日程不明
- 4398 ブロードバンドセキュリティ｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜2108｜💰—｜⚠日程不明
- 3042 セキュアヴェイル（セキュアヴェ）｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜570｜💰—｜⚠日程不明
- 436A サイバーソリューションズ（サイバＳＯＬ）｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜1644｜💰—｜⏰決算 12/04(残4営業日)
- 7947 FP Corporation｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜3105｜💰—｜⚠日程不明
- 4373 Simplex Holdings,Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜1186｜💰11.9万円｜oshime 指値1182.8 SL1176.9 乖離-0.3%・⏸位置不適(25日線 下向き -1.49%)｜⚠日程不明
  > 【業態】金融機関向けシステム構築が主軸。コンサル・運用・保守、DX化推進を展開。
  > 【いま】終値1,186円・直近5日+4.86%（材料未確認）
  > 【調子】⚡好調（5/13） — 税引前代替
  > 【水準】🟡やや割高（2.0/7）— PER21.45倍・PEG1.070・52週77.4% ／ 💰単元11.9万円
  > 【戦略】1182.8円までの押し目を指値で待つ。SL1176.9円（25日線基準）
- 6877 ＯＢＡＲＡ　ＧＲＯＵＰ（ＯＢＡＲＡＧ）｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜6960｜💰69.6万円｜⛔提案なし(指名鮮度切れ 15営業日)｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
  > 【業態】自動車業界向け抵抗溶接機器の最大手。半導体向け研磨装置も展開。
  > 【いま】終値6,960円・直近5日-1.14%・📌その他重要開示2028年満期ユーロ円建取得条項付転換社債型新株予約権付社債の取得に係る 交付財産の決定に関するお知らせ
  > 【調子】⚡好調（5/13）
  > 【水準】🟡やや割高（2.0/7）— PER10.62倍・PEG1.911・52週85.5% ／ 💰単元69.6万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜908｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜2052｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜5230｜💰—
- 8923 Tosei Corporation｜granville_oshime｜✅順調｜🟢値頃｜FAIL_INSEN｜1874｜💰—｜⚠日程不明
- 5036 日本ビジネスシステムズ｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜1368｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 6080 M&A Capital Partners Co. Ltd.｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜4095｜💰—｜⚠日程不明
- 9552 クオンツ総研ホールディングス｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜1011｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜5590｜💰—｜⏰決算 12/04(残4営業日)
- 9889 JBCC Holdings Inc.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_INSEN｜2009｜💰—｜⚠日程不明
- 3762 テクマトリックス（テクマト）｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜3155｜💰—｜⚠日程不明
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜5720｜💰—｜⚠日程不明
- 5133 Terilogy Holdings Corporation｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_INSEN｜364｜💰—｜⚠日程不明
- 2664 Cawachi Limited｜granville_oshime｜🔻悪化｜🔴過熱｜FAIL_INSEN｜4040｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜717｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 336A ダイナミックマッププラットフォーム｜granville_oshime｜取得不可｜🟢値頃｜FAIL_INSEN｜1087｜💰—｜⚠日程不明
- 3697 SHIFT, Inc.｜granville_oshime｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_INSEN｜1158｜💰—｜⚠日程不明
- 4432 ウイングアーク１ｓｔ｜granville_oshime｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_INSEN｜3390｜💰—｜⚠日程不明
- 6191 エボラブルアジア｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜1579｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 4686 JUSTSYSTEMS CORPORATION｜granville_oshime｜取得不可｜⏸判定不能｜FAIL_INSEN｜4700｜💰—｜⚠日程不明
- 6445 JANOME Corporation｜granville_oshime｜—｜—｜FAIL_INSEN｜1499｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 6570 Kyowa Corporation Co. Ltd.｜granville_rebound｜🚀確変｜🟢値頃｜FAIL_INSEN｜2907｜💰—｜⚠日程不明
- 6862 ミナト HD｜granville_rebound｜🚀確変｜💎割安｜PASS｜3000｜💰30.0万円｜reversal 指値3000 SL2303・✅即時可｜⚠日程不明 📐進捗 上振れ 33.9% ⚠1単元でリスク枠超過（69700円）
  > 【業態】産業用メモリ、デバイスプログラム、ROM書込移植装置が主力。M&Aで業容拡大。
  > 【いま】終値3,000円・直近5日+17.32%（材料未確認）
  > 【調子】🚀確変（12/13）
  > 【水準】💎割安（7.0/7）— PER2.87倍・PEG0.014・52週37.7% ／ 💰単元30.0万円
  > 【戦略】当日終値3000円の指値で反転を取りにいく。SL2303円（直近5日安値）／⚠1単元リスク69700円（枠超過）
- 5027 AnyMind Group Inc.｜granville_rebound｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜599｜💰—｜⚠日程不明
- 3851 日本一ソフトウェア｜granville_rebound｜🚀確変｜💎割安｜FAIL_INSEN｜845｜💰—｜⚠日程不明
- 6138 ダイジェット工業（ダイジェト）｜granville_rebound｜🚀確変｜💎割安｜FAIL_INSEN｜1669｜💰—｜⚠日程不明
- 6317 Kitagawa Corporation｜granville_rebound｜🔥絶好調｜🟢値頃｜PASS｜2874｜💰28.7万円｜⛔提案なし(指名鮮度切れ 13営業日)｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 📐進捗 上振れ 78.2%
  > 【業態】コンクリートプラント、鋳造部品、工作機械・器具、産業機械等を展開。海外にも拠点。
  > 【いま】終値2,874円・直近5日+13.51%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.0/7）— PER7.55倍・PEG0.082・52週99.0% ／ 💰単元28.7万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 7713 Sigma Koki Co., Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2585｜💰—｜⚠日程不明
- 2489 アドウェイズ｜granville_rebound｜⚠減速｜💎割安｜FAIL_INSEN｜319｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 3696 CERES INC.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜1957｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 7609 Daitron Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜PASS｜3755｜💰37.5万円｜reversal 指値3755 SL3335・✅即時可｜⚠日程不明 📐進捗 上振れ 26.2% ⚠1単元でリスク枠超過（42000円）
  > 【業態】電子部品卸中堅。製造装置にも強み。スイッチ電源など自社製造製品に注力。
  > 【いま】終値3,755円・直近5日+8.06%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER11.24倍・PEG0.336・52週56.0% ／ 💰単元37.5万円
  > 【戦略】当日終値3755円の指値で反転を取りにいく。SL3335円（直近5日安値）／⚠1単元リスク42000円（枠超過）
- 5256 Fusic Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜PASS｜2578｜💰25.8万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明 📐進捗 遅れ -66.0%
  > 【業態】研究機関向けシステム開発やIoT・クラウド・AI活用したデジタルトランスフォーメーション事業。
  > 【いま】終値2,578円・直近5日+14.58%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】🟢値頃（5.0/7）— PER18.18倍・PEG0.098・52週26.5% ／ 💰単元25.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 460A ＢＲＡＮＵ｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1102｜💰—｜📋カルテ窓 12/14(残10営業日)
- 8050 SEIKO GROUP CORPORATION｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜8911｜💰—｜⚠日程不明
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3030｜💰—｜📋カルテ窓 12/15(残11営業日)
- 5033 Nulab Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1215｜💰—｜⚠日程不明
- 5252 日本ナレッジ｜granville_rebound｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜826｜💰—｜⚠日程不明
- 9104 Mitsui O.S.K.Lines,Ltd.｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜6743｜💰—｜⚠日程不明
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜421｜💰—｜⚠日程不明
- 4937 Waqoo Inc.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜1995｜💰—｜⚠日程不明
- 6742 京三製作所｜granville_rebound｜⚡好調｜🟢値頃｜PASS｜844｜💰8.4万円｜reversal 指値844 SL766・✅即時可｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
  > 【業態】信号大手3社の一角。鉄道、道路用信号と産業用電源装置が柱。海外も。
  > 【いま】終値844円・直近5日+7.11%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.0/7）— PER9.47倍・PEG0.176・52週41.9% ／ 💰単元8.4万円
  > 【戦略】当日終値844円の指値で反転を取りにいく。SL766円（直近5日安値）
- 4040 NANKAI CHEMICAL COMPANY LIMITED｜granville_rebound｜⚡好調｜💎割安｜FAIL_UWAHIGE｜3595｜💰—｜⚠日程不明
- 3850 INTRAMART CORPORATION｜granville_rebound｜⚡好調｜💎割安｜FAIL_UWAHIGE｜3140｜💰—｜⚠日程不明
- 7083 AHC Group Inc｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜1100｜💰—｜⚠日程不明
- 6638 Mimaki Engineering Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜2011｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 6958 日本シイエムケイ｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜736｜💰7.4万円｜⛔提案なし(指名鮮度切れ 17営業日)｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 📐進捗 遅れ -42.9%
  > 【業態】プリント配線板の最大手。自動車、電機向けが主力。高付加価値品強化。
  > 【いま】終値736円・直近5日+14.29%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（3.0/7）— PER17.48倍・PEG1.282・52週69.6% ／ 💰単元7.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 7826 フルヤ金属｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜9180｜💰91.8万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明 📐進捗 上振れ 14.6%
  > 【業態】白金・レアメタルなど貴金属の製造・加工・回収。精製・改鋳、薄膜技術に強み。
  > 【いま】終値9,180円・直近5日+27.86%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（3.0/7）— PER12.76倍・PEG2.356・52週65.7% ／ 💰単元91.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 7213 LECIP Holdings Corporation｜granville_rebound｜⚡好調｜💎割安｜PASS｜577｜💰5.8万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明
  > 【業態】車両用電装機器が主力。バスの運賃収受機器や乗り物用LED電源など。
  > 【いま】終値577円・直近5日+5.29%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】💎割安（6.0/7）— PER6.80倍・PEG0.261・52週55.2% ／ 💰単元5.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 4667 Aisan Technology Co.,Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜625｜💰—｜⚠日程不明
- 6904 Harada Industry Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜654｜💰—｜⚠日程不明
- 3763 Pro-Ship Incorporated｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1837｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 428A Cypress Holdings Co., Ltd.｜granville_rebound｜✅順調｜⚪妥当｜FAIL_INSEN｜1355｜💰—｜⚠日程不明
- 3371 ソフトクリエイトホールディングス｜granville_rebound｜✅順調｜🟡やや割高｜FAIL_INSEN｜1965｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 4025 多木化学｜granville_rebound｜✅順調｜🟡やや割高｜PASS｜5740｜💰57.4万円｜⛔提案なし(指名鮮度切れ 14営業日)｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 📐進捗 上振れ 31.9%
  > 【業態】人造肥料の草分けで化学肥料大手。水処理薬、機能性素材や商業施設も。
  > 【いま】終値5,740円・直近5日+9.13%・🔁自己株式取得自己株式取得に係る事項の決定に関するお知らせ （会社法第165条第２項の規定による定款の定めに基づく自己株式の取得）
  > 【調子】✅順調（4/13）
  > 【水準】🟡やや割高（2.0/7）— PER13.69倍・PEG1.617・52週77.5% ／ 💰単元57.4万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 4396 System Support Holdings Inc.｜granville_rebound｜✅順調｜⚪妥当｜FAIL_INSEN｜1221｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 5599 S&J Corporation｜granville_rebound｜✅順調｜⚪妥当｜FAIL_INSEN｜1420｜💰—｜⚠日程不明
- 4849 en Inc.｜granville_rebound｜⚠減速｜🟡やや割高｜FAIL_INSEN｜1576｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 6676 BUFFALO INC.｜granville_rebound｜⚠減速｜🟡やや割高｜FAIL_INSEN｜3270｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化｜💎割安｜FAIL_UWAHIGE｜993｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 3909 Showcase, Inc. (Japan)｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜493｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 4884 Kringle Pharma, Inc.｜granville_rebound｜⚠減速｜🔴過熱｜FAIL_INSEN｜562｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 3858 Ubiquitous AI Corporation｜granville_rebound｜⚠減速｜💎割安｜FAIL_INSEN｜337｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 3565 Ascentech KK｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜433｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） 📋カルテ窓 12/15(残11営業日) ⚠業績基調が下向き（🔻悪化）
- 4240 Cluster Technology Co., Ltd.｜granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜454｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 8551 北日本銀行｜granville_rebound｜取得不可｜⚪妥当｜FAIL_INSEN｜1900｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 7184 富山第一銀行｜granville_rebound｜取得不可｜🟡やや割高｜FAIL_INSEN｜2727｜💰—｜⚠日程不明
- 4075 ブレインズテクノロジー｜granville_rebound｜取得不可｜⏸判定不能｜FAIL_INSEN｜989｜💰—
- 7360 ONDECK Co., Ltd.｜granville_rebound｜—｜—｜FAIL_INSEN｜852｜💰—｜⚠日程不明
- 8037 Kamei Corporation｜granville_rebound｜—｜—｜FAIL_INSEN｜4305｜💰—｜⚠日程不明

## 変化点銘柄
- 5136 tripla Co.,Ltd.｜changepoint🔔｜🚀確変｜⚪妥当｜FAIL_INSEN｜2440｜💰—｜📋カルテ窓 12/15(残11営業日)
- 4011 Headwaters Co.,Ltd｜changepoint🔔｜🚀確変｜🟢値頃｜FAIL_INSEN｜1477｜💰—｜⚠日程不明
- 6866 Hioki E.E. Corporation｜changepoint｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜8540｜💰—｜⚠日程不明
- 7318 Serendip Holdings Co.,Ltd.｜changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜786｜💰—｜⚠日程不明
- 8697 Japan Exchange Group, Inc.｜changepoint🔔｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2171.5｜💰—｜⚠日程不明
- 4488 AI inside Inc.｜changepoint🔔｜⚡好調｜🟢値頃｜FAIL_INSEN｜1655｜💰—｜⚠日程不明
- 593A Tier IV, Inc.｜changepoint🔔🔔｜⚡好調｜⚪妥当｜FAIL_INSEN｜1880｜💰—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 286A ユカリア｜changepoint🔔｜⚡好調｜💎割安｜FAIL_INSEN｜659｜💰—｜⚠日程不明
- 6597 HPC SYSTEMS Inc.｜changepoint｜⚡好調｜💎割安｜FAIL_INSEN｜2230｜💰—｜⚠日程不明
- 4483 JMDC｜changepoint🔔｜⚡好調｜🔴過熱｜FAIL_INSEN｜3350｜💰—｜⚠日程不明
- 3923 ラクス｜changepoint🔔🔔｜⚠減速｜⚪妥当｜FAIL_INSEN｜1015.5｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 4165 PLAID Inc.｜changepoint🔔🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜230｜💰—｜⚠日程不明
- 4071 Plus Alpha Consulting Co.,Ltd.｜changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜2057｜💰—｜⚠日程不明
- 4493 Cyber Security Cloud, Inc.｜changepoint｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜1764｜💰—｜⚠日程不明
- 3993 PKSHA Technology Inc.｜changepoint🔔｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜2838｜💰—｜⚠日程不明
- 3989 シェアテク｜changepoint🔔｜業績データ取得不可(売上/経常欠損)｜⏸判定不能｜FAIL_INSEN｜1534｜💰—｜⚠日程不明

## 🤖AI特需銘柄（スキャン由来 ai/sr/dm/an）
- 波: （ai_scan.sectors に wave_on なし）
- 4063 信越化学工業｜ai_momentum｜⚡好調｜🟡やや割高｜PASS｜5960｜💰59.6万円｜momentum 逆指値5970 SL5602.4 上限6029.7 乖離0.2%・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（36760円）
  > 【業態】塩ビ・半導体ウエハーで世界トップ。シリコーン(ケイ素樹脂)大手。セルロース、レアアース磁石も。
  > 【いま】終値5,960円・直近5日+13.81%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟡やや割高（2.0/7）— PER20.62倍・PEG2.366・52週40.7% ／ 💰単元59.6万円
  > 【戦略】当日高値超えの逆指値5970円で順張り参戦を検討。上限6029.7円・SL5602.4円目安／⚠1単元リスク36760円（枠超過）
- 6988 日東電工｜ai_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜3782｜💰—｜⚠日程不明
- 6367 ダイキン工業｜ai_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜23585｜💰—｜⚠日程不明
- 3374 内外テック｜ai_reversal｜🚀確変｜💎割安｜PASS｜1710｜💰17.1万円｜reversal 指値1710 SL1502.5・✅即時可｜⚠日程不明 📐進捗 上振れ 59.0%
  > 【業態】半導体製造装置部品商社。組立や受託製造、保守も。東エレクへ依存度大。
  > 【いま】終値1,710円・直近5日+11.04%（材料未確認）
  > 【調子】🚀確変（13/13）
  > 【水準】💎割安（7.0/7）— PER6.73倍・PEG0.074・52週39.4% ／ 💰単元17.1万円
  > 【戦略】当日終値1710円の指値で反転を取りにいく。SL1502.5円（直近5日安値）
- 5803 Fujikura Ltd.｜ai_reversal｜🚀確変｜💎割安｜PASS｜2402｜💰24.0万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 上振れ 30.1%
  > 【業態】電線3強の一角。フレキシブルプリント基板で世界的。電子電装に力。超電導線材も。
  > 【いま】終値2,402円・直近5日+6.66%・📌その他重要開示Completion of Payment for Disposal of Treasury Shares as Restricted Stock Incentives for the Employee Stock Ownership Plan and Notice Concerning Parti
  > 【調子】🚀確変（13/13）
  > 【水準】💎割安（7.0/7）— PER12.21倍・PEG0.098・52週6.5% ／ 💰単元24.0万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 6834 精工技研｜ai_reversal｜🚀確変｜💎割安｜PASS｜4175｜💰41.8万円｜reversal 指値4175 SL3110・✅即時可｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 24.0% ⚠1単元でリスク枠超過（106500円）
  > 【業態】光関連部品、金型技術に強み。携帯電話向けレンズ、自動車用センサーも展開。
  > 【いま】終値4,175円・直近5日+22.08%（材料未確認）
  > 【調子】🚀確変（13/13）
  > 【水準】💎割安（7.0/7）— PER18.66倍・PEG0.259・52週36.9% ／ 💰単元41.8万円
  > 【戦略】当日終値4175円の指値で反転を取りにいく。SL3110円（直近5日安値）／⚠1単元リスク106500円（枠超過）
- 4062 イビデン｜ai_reversal｜🚀確変｜🟢値頃｜PASS｜5600｜💰56.0万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 遅れ -20.5%
  > 【業態】ICパッケージ、プリント配線板で首位級。スマホ用が拡大。自動車排ガス除去も大手。
  > 【いま】終値5,600円・直近5日+19.86%・📌その他重要開示Notice Regarding Capital Investment for High-Performance IC Package Substrates (Acquisition of Fixed Assets)
  > 【調子】🚀確変（12/13）
  > 【水準】🟢値頃（5.0/7）— PER35.58倍・PEG0.294・52週25.9% ／ 💰単元56.0万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 6857 アドバンテスト｜ai_reversal｜🚀確変｜⚪妥当｜PASS｜28180｜💰281.8万円｜reversal 指値28180 SL23280・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（490000円）
  > 【業態】半導体試験装置で世界大手。DRAM用トップ。テストシステム、電子ビーム技術に強み。
  > 【いま】終値28,180円・直近5日+16.18%（材料未確認）
  > 【調子】🚀確変（11/13） — 税引前代替
  > 【水準】⚪妥当（4.0/7）— PER27.44倍・PEG0.281・52週41.3% ／ 💰単元281.8万円
  > 【戦略】当日終値28180円の指値で反転を取りにいく。SL23280円（直近5日安値）／⚠1単元リスク490000円（枠超過）
- 5801 古河電気工業｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜2033｜💰20.3万円｜reversal 指値2033 SL1541・✅即時可｜⚠日程不明 📐進捗 上振れ 31.9% ⚠1単元でリスク枠超過（49200円）
  > 【業態】電線3強の一角。光ファイバーで世界有数。電装材や軽金属、機能製品など多角。
  > 【いま】終値2,033円・直近5日+25.49%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】💎割安（7.0/7）— PER12.12倍・PEG0.116・52週21.4% ／ 💰単元20.3万円
  > 【戦略】当日終値2033円の指値で反転を取りにいく。SL1541円（直近5日安値）／⚠1単元リスク49200円（枠超過）
- 8035 東京エレクトロン｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜8723｜💰87.2万円｜reversal 指値8723 SL7598・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（112500円）
  > 【業態】半導体製造装置で世界的。前工程に強み。次世代微細加工に注力。
  > 【いま】終値8,723円・直近5日+4.98%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】💎割安（7.0/7）— PER22.81倍・PEG0.262・52週26.5% ／ 💰単元87.2万円
  > 【戦略】当日終値8723円の指値で反転を取りにいく。SL7598円（直近5日安値）／⚠1単元リスク112500円（枠超過）
- 6918 アバールデータ｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜2857｜💰28.6万円｜reversal 指値2857 SL2544・⏸トラップ疑い・確認足待ち｜⚠日程不明 📐進捗 遅れ -17.0% ⚠1単元でリスク枠超過（31300円）
  > 【業態】半導体製造装置の制御組込を受託。自社製品も。画像・計測・通信が主力。
  > 【いま】終値2,857円・直近5日+10.01%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】💎割安（6.0/7）— PER8.78倍・PEG0.066・52週16.1% ／ 💰単元28.6万円
  > 【戦略】当日終値2857円の指値で反転を取りにいく。SL2544円（直近5日安値）／⚠1単元リスク31300円（枠超過）
- 7433 伯東｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1537｜💰—｜⚠日程不明
- 6613 QDレーザ｜ai_reversal｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜1667｜💰—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 4182 三菱ガス化学｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜3156｜💰31.6万円｜reversal 指値3156 SL2833・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（32300円）
  > 【業態】海外でメタノールを合弁生産。世界トップ級。基礎化学品、ファインケミカル、機能材料。
  > 【いま】終値3,156円・直近5日+7.97%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER9.47倍・PEG0.112・52週16.2% ／ 💰単元31.6万円
  > 【戦略】当日終値3156円の指値で反転を取りにいく。SL2833円（直近5日安値）／⚠1単元リスク32300円（枠超過）
- 4368 扶桑化学工業｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜2888｜💰28.9万円｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明
  > 【業態】果実酸類大手。リンゴ酸で世界高シェア。電子材料ではウエハ研磨剤原料に強み。
  > 【いま】終値2,888円・直近5日+13.70%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER13.95倍・PEG0.320・52週28.2% ／ 💰単元28.9万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 6323 ローツェ｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜2982.5｜💰29.8万円｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明 📐進捗 遅れ -11.4%
  > 【業態】機械（半導体製造装置・液晶製造装置・FA関連関連）
  > 【いま】終値2,982.5円・直近5日+8.30%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7）— PER13.69倍・PEG0.201・52週29.4% ／ 💰単元29.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 6779 日本電波工業｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜1853｜💰18.5万円｜reversal 指値1853 SL1400・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（45300円）
  > 【業態】水晶関連専業で世界大手。小型デバイス製品に力。国内、中国、マレーシアで生産。
  > 【いま】終値1,853円・直近5日+24.11%（材料未確認）
  > 【調子】🔥絶好調（9/13） — 税引前代替
  > 【水準】💎割安（6.0/7）— PER13.28倍・PEG0.194・52週23.0% ／ 💰単元18.5万円
  > 【戦略】当日終値1853円の指値で反転を取りにいく。SL1400円（直近5日安値）／⚠1単元リスク45300円（枠超過）
- 2760 東京エレクトロンデバイス｜ai_reversal｜🔥絶好調｜🟢値頃｜PASS｜4025｜💰40.2万円｜reversal 指値4025 SL3510・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（51500円）
  > 【業態】電子部品の半導体商社。主に米国製を扱う。設計受託で産業用に強み。
  > 【いま】終値4,025円・直近5日+10.88%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】🟢値頃（5.0/7）— PER10.75倍・PEG0.168・52週47.8% ／ 💰単元40.2万円
  > 【戦略】当日終値4025円の指値で反転を取りにいく。SL3510円（直近5日安値）／⚠1単元リスク51500円（枠超過）
- 6762 TDK｜ai_reversal｜🔥絶好調｜🟢値頃｜PASS｜2462.5｜💰24.6万円｜reversal 指値2462.5 SL2116・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（34650円）
  > 【業態】電子部品大手。HDD向け磁気ヘッドから、2次電池、センサ応用、受動部品も成長。
  > 【いま】終値2,462.5円・直近5日+16.35%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】🟢値頃（5.0/7）— PER16.69倍・PEG0.496・52週23.5% ／ 💰単元24.6万円
  > 【戦略】当日終値2462.5円の指値で反転を取りにいく。SL2116円（直近5日安値）／⚠1単元リスク34650円（枠超過）
- 6981 村田製作所｜ai_reversal｜🔥絶好調｜🟢値頃｜PASS｜5380｜💰53.8万円｜reversal 指値5380 SL4496・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（88400円）
  > 【業態】電気機器（電子部品・セラミックコンデンサー・携帯電話部材・部品関連）
  > 【いま】終値5,380円・直近5日+14.47%・📌その他重要開示IR Day 2026 ＜Business Briefing＞
  > 【調子】🔥絶好調（9/13） — 税引前代替
  > 【水準】🟢値頃（5.0/7）— PER24.59倍・PEG0.340・52週25.4% ／ 💰単元53.8万円
  > 【戦略】当日終値5380円の指値で反転を取りにいく。SL4496円（直近5日安値）／⚠1単元リスク88400円（枠超過）
- 7735 SCREENホールディングス｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜7945｜💰79.5万円｜reversal 指値7945 SL6876・✅即時可｜⚠日程不明 📐進捗 遅れ -10.4% ⚠1単元でリスク枠超過（106900円）
  > 【業態】半導体・液晶製造装置が主力。ウエハ洗浄装置で世界首位。画像処理機器も。
  > 【いま】終値7,945円・直近5日+11.57%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】💎割安（7.0/7）— PER13.08倍・PEG0.505・52週12.1% ／ 💰単元79.5万円
  > 【戦略】当日終値7945円の指値で反転を取りにいく。SL6876円（直近5日安値）／⚠1単元リスク106900円（枠超過）
- 1961 三機工業｜ai_reversal｜🔥絶好調｜💎割安｜PASS｜2658｜💰26.6万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明 📐進捗 上振れ 39.8%
  > 【業態】三井系。設備工事大手。プラントなど総合エンジニアリング。搬送、環境関連に強み。
  > 【いま】終値2,658円・直近5日+14.47%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】💎割安（6.0/7）— PER12.51倍・PEG0.475・52週60.9% ／ 💰単元26.6万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 5384 フジミインコーポレーテッド｜ai_reversal｜🔥絶好調｜🟢値頃｜PASS｜2928｜💰29.3万円｜reversal 指値2928 SL2535・✅即時可｜⚠日程不明 📐進捗 上振れ 20.0% ⚠1単元でリスク枠超過（39300円）
  > 【業態】半導体ウエハー用研磨材で世界首位。溶射技術にも強み。CMP製品が成長。
  > 【いま】終値2,928円・直近5日+11.33%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】🟢値頃（5.0/7）— PER16.79倍・PEG0.714・52週23.3% ／ 💰単元29.3万円
  > 【戦略】当日終値2928円の指値で反転を取りにいく。SL2535円（直近5日安値）／⚠1単元リスク39300円（枠超過）
- 6227 AIメカテック｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜4370｜💰—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 6752 パナソニックHD｜ai_reversal｜⚡好調｜💎割安｜PASS｜3005｜💰30.1万円｜reversal 指値3005 SL2666.5・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（33850円）
  > 【業態】総合家電大手。AV、白モノ家電が軸。電池、照明、デバイス、住設も。車機器売却。
  > 【いま】終値3,005円・直近5日+11.83%（材料未確認）
  > 【調子】⚡好調（7/13） — 税引前代替
  > 【水準】💎割安（6.0/7）— PER12.99倍・PEG0.075・52週37.4% ／ 💰単元30.1万円
  > 【戦略】当日終値3005円の指値で反転を取りにいく。SL2666.5円（直近5日安値）／⚠1単元リスク33850円（枠超過）
- 8159 Tachibana Eletech Co., Ltd.｜ai_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜4435｜💰—｜⚠日程不明
- 3436 SUMCO｜ai_reversal｜⚡好調｜💎割安｜PASS｜2216｜💰22.2万円｜reversal 指値2216 SL1754・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（46200円）
  > 【業態】三菱・住友・コマツ系、シリコンウエハー大手。半導体用で世界首位級。大口径に強み。
  > 【いま】終値2,216円・直近5日+21.16%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】💎割安（7.0/7）— PER—倍・PEG—・52週21.0% ／ 💰単元22.2万円
  > 【戦略】当日終値2216円の指値で反転を取りにいく。SL1754円（直近5日安値）／⚠1単元リスク46200円（枠超過）
- 6971 京セラ｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜2866.5｜💰—｜⚠日程不明
- 4022 ラサ工業｜ai_reversal｜⚡好調｜💎割安｜PASS｜1324｜💰13.2万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明 📐進捗 上振れ 17.6%
  > 【業態】化成品・機械・電子材料が主力。リン酸から半導体向け、消臭剤、水処理剤等。
  > 【いま】終値1,324円・直近5日+17.79%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】💎割安（7.0/7）— PER9.95倍・PEG0.437・52週14.5% ／ 💰単元13.2万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 6505 東洋電機製造｜ai_reversal｜⚡好調｜⚪妥当｜PASS｜3110｜💰31.1万円｜reversal 指値3110 SL2822・✅即時可｜⚠日程不明 ℹ相対強い RS20 8.8pt
  > 【業態】駆動装置など鉄道車両用電機品の大手。モーター、インバータで自動車開発支援も。
  > 【いま】終値3,110円・直近5日+9.31%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（4.0/7）— PER9.65倍・PEG0.707・52週93.4% ／ 💰単元31.1万円
  > 【戦略】当日終値3110円の指値で反転を取りにいく。SL2822円（直近5日安値）
- 255A GLテクノHD｜ai_reversal｜✅順調｜🟢値頃｜PASS｜3765｜💰37.6万円｜reversal 指値3765 SL3430・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（33500円）
  > 【業態】ジーエルサイエンスとテクノクオーツが経営統合。分析機器・半導体向け石英が軸。FRIDも。
  > 【いま】終値3,765円・直近5日+6.36%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】🟢値頃（5.0/7）— PER8.36倍・PEG1.504・52週19.6% ／ 💰単元37.6万円
  > 【戦略】当日終値3765円の指値で反転を取りにいく。SL3430円（直近5日安値）／⚠1単元リスク33500円（枠超過）
- 5706 三井金属鉱業｜ai_reversal｜🔻悪化｜⚪妥当｜PASS｜1302｜💰13.0万円｜reversal 指値1302 SL1045.5・✅即時可｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 60.7%
  > 【業態】非鉄大手。銅箔で世界首位級。半導体材料にも強み。自動車部品に注力。
  > 【いま】終値1,302円・直近5日+16.25%（材料未確認）
  > 【調子】🔻悪化（4/13） — 質注意
  > 【水準】⚪妥当（4.0/7）— PER9.55倍・PEG—・52週5.4% ／ 💰単元13.0万円
  > 【戦略】当日終値1302円の指値で反転を取りにいく。SL1045.5円（直近5日安値）
- 6965 浜松ホトニクス｜ai_reversal｜✅順調｜🟡やや割高｜PASS｜2096.5｜💰21.0万円｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明
  > 【業態】電気機器（計測機器・試験・検査・計測・光デバイス関連）
  > 【いま】終値2,096.5円・直近5日+11.46%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🟡やや割高（2.0/7）— PER27.48倍・PEG3.522・52週36.0% ／ 💰単元21.0万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 5208 有沢製作所｜ai_reversal｜✅順調｜🔴過熱｜PASS｜2229｜💰22.3万円｜reversal 指値2229 SL1976・✅即時可｜⚠日程不明 📐進捗 上振れ 23.9%
  > 【業態】プリント基板向け材料が主力。液晶用フィルムも。電気絶縁・産業用構造材に注力。
  > 【いま】終値2,229円・直近5日+12.12%（材料未確認）
  > 【調子】✅順調（4/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER16.26倍・PEG4.119・52週43.0% ／ 💰単元22.3万円
  > 【戦略】当日終値2229円の指値で反転を取りにいく。SL1976円（直近5日安値）
- 6643 戸上電機製作所｜ai_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜4835｜💰—｜⚠日程不明
- 6501 日立製作所｜ai_reversal｜✅順調｜🔴過熱｜PASS｜5510｜💰55.1万円｜reversal 指値5510 SL4848・✅即時可｜⚠日程不明 ℹ相対強い RS20 11.8pt ⚠1単元でリスク枠超過（66200円）
  > 【業態】総合電機・重電トップ。事業広範で技術に定評。インフラ系重視。海外注力。
  > 【いま】終値5,510円・直近5日+15.68%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🔴過熱（1.0/7）— PER26.55倍・PEG3.489・52週69.6% ／ 💰単元55.1万円
  > 【戦略】当日終値5510円の指値で反転を取りにいく。SL4848円（直近5日安値）／⚠1単元リスク66200円（枠超過）
- 2802 味の素｜ai_reversal｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜4259｜💰—｜⚠日程不明
- 9503 関西電力｜ai_reversal｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜2649｜💰—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 1982 日比谷総合設備｜ai_reversal｜➖横ばい｜🔴過熱｜PASS｜3280｜💰32.8万円｜reversal 指値3280 SL2870・✅即時可｜⚠日程不明 📐進捗 上振れ 14.1% ⚠1単元でリスク枠超過（41000円）
  > 【業態】空調工事大手。電気・衛生工事も。NTT向け主力。床下空調システムなどに強み。
  > 【いま】終値3,280円・直近5日+13.65%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER15.56倍・PEG5.342・52週84.3% ／ 💰単元32.8万円
  > 【戦略】当日終値3280円の指値で反転を取りにいく。SL2870円（直近5日安値）／⚠1単元リスク41000円（枠超過）
- 9432 NTT｜ai_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜169｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 6146 ディスコ｜ai_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜45070｜💰—｜⚠日程不明
- 6723 ルネサスエレクトロニクス｜ai_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜2684.5｜💰—｜⚠日程不明
- 9984 ソフトバンクグループ｜ai_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜3089｜💰—｜⚠日程不明
- 7267 本田技研工業｜sr_momentum｜🔥絶好調｜⚪妥当｜PASS｜1817｜💰18.2万円｜momentum 逆指値1818 SL1708 上限1836.2 乖離0.1%・✅即時可｜⚠日程不明
  > 【業態】2輪で世界首位、4輪も世界上位。米で高収益。小型ジェット拡大。脱エンジンへ舵。
  > 【いま】終値1,817円・直近5日+4.64%（材料未確認）
  > 【調子】🔥絶好調（8/13） — 税引前代替
  > 【水準】⚪妥当（4.0/7）— PER14.15倍・PEG0.048・52週81.7% ／ 💰単元18.2万円
  > 【戦略】当日高値超えの逆指値1818円で順張り参戦を検討。上限1836.2円・SL1708円目安
- 4307 野村総合研究所｜sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜6689｜💰—｜⚠日程不明
- 4502 武田薬品工業｜sr_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜7185｜💰—｜⚠日程不明
- 7832 バンダイナムコホールディングス｜sr_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜7325｜💰—｜⚠日程不明
- 4452 花王｜sr_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜4102｜💰—｜⚠日程不明
- 4684 オービック｜sr_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜6364｜💰—｜⚠日程不明
- 1801 大成建設｜sr_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜11740｜💰—｜⚠日程不明
- 8795 T&Dホールディングス｜sr_momentum｜⚠減速｜🔴過熱｜PASS｜5022｜💰50.2万円｜momentum 逆指値5045 SL4732.9 上限5095.4 乖離0.5%・✅即時可｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 23.8% ⚠1単元でリスク枠超過（31210円）
  > 【業態】中核に個人向け太陽・中小企業向け大同生命。T&Dフィナンシャル生命譲渡へ。
  > 【いま】終値5,022円・直近5日+6.53%（材料未確認）
  > 【調子】⚠減速（3/13） — 減収
  > 【水準】🔴過熱（0.0/7）— PER17.61倍・PEG—・52週91.3% ／ 💰単元50.2万円
  > 【戦略】当日高値超えの逆指値5045円で順張り参戦を検討。上限5095.4円・SL4732.9円目安／⚠1単元リスク31210円（枠超過）
- 9983 ファーストリテイリング｜sr_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜84900｜💰—｜⚠日程不明
- 9843 ニトリホールディングス｜sr_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜3696｜💰—｜⚠日程不明
- 9201 日本航空｜sr_momentum｜🔻悪化｜⏸判定不能｜PASS｜3536｜💰35.4万円｜momentum 逆指値3549 SL3331.4 上限3584.5 乖離0.4%・✅即時可｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
  > 【業態】国際線、国内線2位。傘下にLCCジップエア、豪・中国系格安航空。マイレージ事業も。
  > 【いま】終値3,536円・直近5日+0.17%（材料未確認）
  > 【調子】🔻悪化（2/13） — 税引前代替
  > 【水準】⏸判定不能（—/7）— PER13.82倍・PEG—・52週91.3% ／ 💰単元35.4万円
  > 【戦略】当日高値超えの逆指値3549円で順張り参戦を検討。上限3584.5円・SL3331.4円目安
- 8309 三井住友トラストグループ｜sr_momentum｜取得不可｜⏸判定不能｜PASS｜1699.5｜💰17.0万円｜momentum 逆指値1705 SL1601.8 上限1722.0 乖離0.3%・✅即時可｜⚠日程不明
  > 【業態】傘下に信託銀。信託財産残高で首位。不動産仲介や投信、年金保険販売も。
  > 【いま】終値1,699.5円・直近5日+2.97%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⏸判定不能（—/7）— PER11.13倍・PEG—・52週82.2% ／ 💰単元17.0万円
  > 【戦略】当日高値超えの逆指値1705円で順張り参戦を検討。上限1722.0円・SL1601.8円目安
- 8601 大和証券グループ本社｜sr_momentum｜取得不可｜⏸判定不能｜PASS｜1762.5｜💰17.6万円｜⛔提案なし(材料後出し)｜⚠日程不明
  > 【業態】総合証券2位。投資顧問、ネット銀など国内を強化。海外はアジアで提携拡大。
  > 【いま】終値1,762.5円・直近5日+5.76%・📌その他重要開示大和総研、大和証券での活用実績を有する AI音声認識・要約システム 「Daiwa Speech Assistant」を京都銀行に導入
  > 【調子】取得不可（—/13）
  > 【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週78.2% ／ 💰単元17.6万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 8604 野村ホールディングス｜sr_momentum｜取得不可｜⏸判定不能｜PASS｜1474.5｜💰14.7万円｜momentum 逆指値1483 SL1393.1 上限1497.8 乖離0.6%・✅即時可｜⚠日程不明
  > 【業態】独立系証券最大手。異業種提携、コンサルを重視。個人向け商品・営業を拡大。
  > 【いま】終値1,474.5円・直近5日+5.70%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週60.7% ／ 💰単元14.7万円
  > 【戦略】当日高値超えの逆指値1483円で順張り参戦を検討。上限1497.8円・SL1393.1円目安
- 5401 日本製鉄｜sr_reversal｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜699.5｜💰—｜⚠日程不明
- 6963 ローム｜sr_reversal｜🔥絶好調｜🟢値頃｜PASS｜2950｜💰29.5万円｜reversal 指値2950 SL2556.5・✅即時可｜⚠日程不明 📐進捗 遅れ -54.3% ⚠1単元でリスク枠超過（39350円）
  > 【業態】カスタムLSIで首位。半導体素子、抵抗器などに強み。SiCパワー半導体が拡大。
  > 【いま】終値2,950円・直近5日+12.57%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】🟢値頃（5.0/7）— PER25.30倍・PEG0.144・52週22.6% ／ 💰単元29.5万円
  > 【戦略】当日終値2950円の指値で反転を取りにいく。SL2556.5円（直近5日安値）／⚠1単元リスク39350円（枠超過）
- 4005 住友化学｜sr_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜481｜💰—｜⚠日程不明
- 5367 Nikkato Corporation｜sr_reversal｜⚡好調｜🟢値頃｜PASS｜1023｜💰10.2万円｜reversal 指値1023 SL867・✅即時可｜⚠日程不明 📐進捗 上振れ 52.0%
  > 【業態】工業用セラミックス中堅。耐摩耗・耐熱など高付加価値品に強み。エンジニアリングも。
  > 【いま】終値1,023円・直近5日+15.86%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.0/7）— PER13.60倍・PEG1.083・52週29.3% ／ 💰単元10.2万円
  > 【戦略】当日終値1023円の指値で反転を取りにいく。SL867円（直近5日安値）
- 1605 INPEX｜sr_reversal｜⚠減速｜🟢値頃｜PASS｜3400｜💰34.0万円｜reversal 指値3400 SL3223・✅即時可｜⚠日程不明 ⚠業績基調が下向き（⚠減速） ⚠バリュートラップ疑い
  > 【業態】資源開発最大手。原油・ガス開発生産。政府が黄金株保有。豪でLNG。
  > 【いま】終値3,400円・直近5日+2.66%（材料未確認）
  > 【調子】⚠減速（3/13） — 税引前代替
  > 【水準】🟢値頃（5.6/7）— PER6.95倍・PEG0.977・52週19.6% ／ 💰単元34.0万円
  > 【戦略】当日終値3400円の指値で反転を取りにいく。SL3223円（直近5日安値）
- 4689 LINEヤフー｜sr_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜514｜💰—｜⚠日程不明
- 4478 freee K.K.｜sr_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜3035｜💰—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 2914 日本たばこ産業｜sr_reversal｜業績データ取得不可｜⏸判定不能｜PASS｜6027｜💰60.3万円｜reversal 指値6027 SL5296・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（73100円）
  > 【業態】たばこ製造を独占。M&Aで海外たばこ。加熱式も注力。医薬・食品なども。
  > 【いま】終値6,027円・直近5日+14.47%（材料未確認）
  > 【調子】業績データ取得不可（—/13）
  > 【水準】⏸判定不能（—/7）— PER16.62倍・PEG—・52週32.2% ／ 💰単元60.3万円
  > 【戦略】当日終値6027円の指値で反転を取りにいく。SL5296円（直近5日安値）／⚠1単元リスク73100円（枠超過）
- 4716 日本オラクル｜sr_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜9910｜💰—｜⚠日程不明
- 8766 東京海上ホールディングス｜sr_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜595.7000122070312｜💰—｜⚠日程不明
- 4911 資生堂｜dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜4247｜💰—｜⚠日程不明
- 7550 ゼンショーホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜13595｜💰—｜⚠日程不明
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜3702｜💰—｜⚠日程不明
- 9861 吉野家ホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜4904｜💰—｜⚠日程不明
- 3028 アルペン｜dm_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜2626｜💰—｜📑TOPIX低減対象（次 01/29 第2/8） ⚠日程不明
- 9143 SG Holdings Co., Ltd.｜dm_momentum｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1574｜💰—｜⚠日程不明
- 2809 キユーピー｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜4792｜💰—｜⚠日程不明
- 3087 ドトール・日レスホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜4060｜💰—｜⚠日程不明
- 2229 カルビー｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜3324｜💰—｜⚠日程不明
- 2269 明治ホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜4640｜💰—｜⚠日程不明
- 2587 サントリー食品インターナショナル｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜5193｜💰—｜⚠日程不明
- 2670 エービーシー・マート｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜3244｜💰—｜⚠日程不明
- 2702 日本マクドナルドホールディングス｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜10160｜💰—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 2801 キッコーマン｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜1781｜💰—｜⚠日程不明
- 9616 共立メンテナンス｜dm_momentum｜✅順調｜🔴過熱｜PASS｜3987｜💰39.9万円｜⛔提案なし(材料後出し)｜⚠日程不明
  > 【業態】サービス業
  > 【いま】終値3,987円・直近5日+5.25%・📌その他重要開示2026/10 Monthly Report
  > 【調子】✅順調（3/13） — 質注意
  > 【水準】🔴過熱（0.0/7）— PER20.15倍・PEG—・52週96.0% ／ 💰単元39.9万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 9532 大阪ガス｜dm_momentum｜➖横ばい｜🔴過熱｜PASS｜5905｜💰59.0万円｜momentum 逆指値5928 SL5562.9 上限5987.3 乖離0.4%・✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（36510円）
  > 【業態】京阪地盤の都市ガス2位。電力・エネルギー注力。コージェネ推進。水素・アンモニアに技術。
  > 【いま】終値5,905円・直近5日+2.80%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（1.4/7）— PER15.27倍・PEG—・52週45.1% ／ 💰単元59.0万円
  > 【戦略】当日高値超えの逆指値5928円で順張り参戦を検討。上限5987.3円・SL5562.9円目安／⚠1単元リスク36510円（枠超過）
- 2810 ハウス食品グループ本社｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4985｜💰—｜⚠日程不明
- 7630 壱番屋｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜1206｜💰—｜⚠日程不明
- 1878 Daito Trust Construction Co., Ltd.｜dm_momentum｜⚠減速｜🟡やや割高｜PASS｜3294｜💰32.9万円｜momentum 逆指値3305 SL3102 上限3338.1 乖離0.3%・⏸位置不適(25MA下 -0.05%)｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
  > 【業態】地主に建物賃貸事業を提案。建設・賃貸仲介・管理・家賃保証など一貫。
  > 【いま】終値3,294円・直近5日+2.27%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🟡やや割高（2.0/7）— PER9.95倍・PEG16.661・52週43.4% ／ 💰単元32.9万円
  > 【戦略】当日高値超えの逆指値3305円で順張り参戦を検討。上限3338.1円・SL3102円目安
- 9042 Hankyu Hanshin Holdings, Inc.｜dm_momentum｜⚠減速｜🟡やや割高｜PASS｜4639｜💰46.4万円｜momentum 逆指値4644 SL4360.7 上限4690.4 乖離0.1%・⏸位置不適(25MA下 -1.58%)｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
  > 【業態】阪急阪神グループの持株会社。鉄道主軸にホテル、エンタメ等多角。梅田再開発。
  > 【いま】終値4,639円・直近5日-2.46%（材料未確認）
  > 【調子】⚠減速（1/13） — 質注意
  > 【水準】🟡やや割高（2.0/7）— PER11.89倍・PEG—・52週60.2% ／ 💰単元46.4万円
  > 【戦略】当日高値超えの逆指値4644円で順張り参戦を検討。上限4690.4円・SL4360.7円目安
- 3391 TSURUHA Holdings, Inc.｜dm_reversal｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2407.5｜💰—｜⚠日程不明
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜2219.5｜💰—｜⚠日程不明
- 7581 サイゼリヤ｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜8540｜💰—｜⚠日程不明
- 3099 三越伊勢丹ホールディングス｜dm_reversal｜➖横ばい｜🔴過熱｜PASS｜1917｜💰19.2万円｜reversal 指値1917 SL1738.5・✅即時可｜⚠日程不明 📐進捗 上振れ 12.6% ℹ相対強い RS20 11.5pt
  > 【業態】未取得（次回以降に取得）
  > 【いま】終値1,917円・直近5日+9.48%（材料未確認）
  > 【調子】➖横ばい（2/13） — 質注意
  > 【水準】🔴過熱（1.0/7）— PER20.20倍・PEG42.350・52週81.3% ／ 💰単元19.2万円
  > 【戦略】当日終値1917円の指値で反転を取りにいく。SL1738.5円（直近5日安値）
- 7516 コーナン商事｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4705｜💰—｜⚠日程不明
- 9021 西日本旅客鉄道｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜3216｜💰—｜⚠日程不明
- 2267 Yakult Honsha Co., Ltd.｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜2674.5｜💰—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 2695 くら寿司｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜1677｜💰—｜⚠業績基調が下向き（⚠減速）
- 408A iシェアーズ AI グローバル・イノベーション アクティブ ETF（ベストAI）｜an_reversal｜取得不可｜⏸判定不能｜PASS｜226｜💰0.2万円｜reversal 指値226 SL204・✅即時可｜⚠日程不明
  > 【業態】米国を中心としたAI関連企業や技術関連企業に投資するアクティブETF。
  > 【いま】終値226円・直近5日+4.73%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週15.2% ／ 💰単元0.2万円
  > 【戦略】当日終値226円の指値で反転を取りにいく。SL204円（直近5日安値）

## 📡常駐観測（SR ユニバース）
- 5020 ENEOSホールディングス｜⑦素材・エネルギー｜PASS｜1222｜📡常駐観測（提案なし）
- 5713 住友金属鉱山｜⑦素材・エネルギー｜PASS｜6542｜📡常駐観測（提案なし）
- 3407 旭化成｜⑦素材・エネルギー｜PASS｜1596｜📡常駐観測（提案なし）
- 5802 住友電気工業｜⑦素材・エネルギー｜PASS｜1448｜📡常駐観測（提案なし）
- 7013 IHI｜⑧テーマ（空運・高配当・REIT・防衛）｜PASS｜2485｜📡常駐観測（提案なし）
- 7011 三菱重工業｜⑥外需シクリカル｜PASS｜2825｜📡常駐観測（提案なし）
- 7201 日産自動車｜⑥外需シクリカル｜PASS｜271.70001220703125｜📡常駐観測（提案なし）
- 7012 川崎重工業｜⑧テーマ（空運・高配当・REIT・防衛）｜PASS｜1645｜📡常駐観測（提案なし）
- 6594 ニデック｜⑥外需シクリカル｜PASS｜1636｜📡常駐観測（提案なし）

## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 212A FIT EASY Inc.｜FAIL_INSEN｜📌「関東エリアを中心に強固な顧客基盤と店舗ネットワークを有する株式会社有賀園ゴルフとのフランチャイズ契約締結に関するお知らせ」(2026-11-30 15:30)
- 4286 CL Holdings Inc.｜FAIL_UWAHIGE｜📌「『ちいかわベーカリー mini』オープンに関するお知らせ」(2026-11-30 18:00)
- 2975 Star Mica Holdings Co., Ltd.｜FAIL_INSEN｜📌「Notice of Organizational and Personnel Changes at Core Operating Company」(2026-11-30 15:30)
- 4377 Ｇ－ワンキャリア｜FAIL_INSEN｜📌「Frequently Asked Questions and Answers Regarding Financial Results」(2026-11-30 15:30)
- 3498 Kasumigaseki Capital Co., Ltd.｜FAIL_INSEN｜📌「Answers to Main Questions Submitted in Advance and Questions Asked at the 15th Annual General Meeting of Shareholders」(2026-11-30 15:30)
- 9934 因幡電機産業｜PASS｜📌「Notice Concerning Revision of Dividend Forecast (Dividend Increase) and Determination of matters related to Acquisition of Own Shares」(2026-11-30 15:30)
- 8966 HEIWA REAL ESTATE REIT Inc.｜FAIL_INSEN｜📌「Notice Concerning New Acquisition and Reacquisition of CASBEE for Real Estate Certification」(2026-11-30 15:30)
- 9110 ＮＳユナイテッド海運（ユナイテド海）｜FAIL_INSEN｜📌「Support for NYK’s Tender Offer and Recommendation to Tender; （Correction） Planned Share Repurchase Tender Offer」(2026-11-30 15:30)
- 5803 Fujikura Ltd.｜PASS｜📌「Completion of Payment for Disposal of Treasury Shares as Restricted Stock Incentives for the Employee Stock Ownership Plan and Notice Concerning Parti」(2026-11-30 16:30)
- 4062 イビデン｜PASS｜📌「Notice Regarding Capital Investment for High-Performance IC Package Substrates (Acquisition of Fixed Assets)」(2026-11-30 15:40)
- 4502 武田薬品工業｜FAIL_INSEN｜📌「Business Report: The 150th Interim Period」(2026-11-30 15:30)
- 8601 大和証券グループ本社｜PASS｜📌「大和総研とCTC、サプライチェーンのセキュリティ対策強化に向け協業」(2026-11-30 16:00)
- 3197 すかいらーくホールディングス｜FAIL_INSEN｜📌「Notice Concerning Completion of Acquisition of All Shares of Shin-Shin Co., Ltd. and Making Shin-Shin Our Full Subsidiary」(2026-11-30 15:30)
- 2801 キッコーマン｜FAIL_INSEN｜📌「Notice Concerning Repurchase of Own Shares Through Off-Auction Own Share Repurchase Trading System (ToSTNeT-3)」(2026-11-30 17:00)
- 9616 共立メンテナンス｜PASS｜📌「2026/10 Monthly Report」(2026-11-30 15:30)
- 2810 ハウス食品グループ本社｜FAIL_INSEN｜📌「Notice of Execution of an Agreement Relating to a Tender Offer for a Consolidated Subsidiary (Ichibanya Co., Ltd.) and Planned Change in Consolidated」(2026-11-30 19:15)
- 7630 壱番屋｜FAIL_INSEN｜📌「Notice Regarding Revision of Year-End Dividend Forecast for the FY Ending February 2027 (No Dividend) and Abolition of Shareholder Benefit Program」(2026-11-30 19:15)
- 3252 JINUSHI Co.,Ltd.｜FAIL_INSEN｜📌「JINUSHIリースバック提案により、首都圏にある複数の工場の土地を取得」(2026-11-30 15:30)
- 1911 Sumitomo Forestry Co., Ltd.｜FAIL_INSEN｜📌「Notice of Change of Representative Directors」(2026-11-30 15:30)
- 9065 Sankyu Inc.｜FAIL_INSEN｜📌「Notice Regarding Determination of Selling Price and Other Matters」(2026-11-30 17:15)
- 6745 ホーチキ｜PASS｜📌「Notice Regarding Reorganization of UK Subsidiaries」(2026-11-30 15:30)
- 6072 ERTH Group Co.,Ltd.｜FAIL_INSEN｜📌「「第17回個人投資家サミット」登壇のお知らせ」(2026-11-30 16:00)
- 6574 コンヴァノ｜FAIL_UWAHIGE｜📌「（開示事項の経過）自己株式の消却完了に関するお知らせ」(2026-11-30 15:30)
- 7537 Marubun Corporation｜FAIL_INSEN｜📌「丸文、みずほ銀行と「Mizuho Eco Finance」に基づく融資契約を締結」(2026-11-30 16:00)
- 153A Caulis, Inc.｜FAIL_INSEN｜📌「2026年12月期 第３四半期 決算説明会書き起こし記事及びアーカイブ動画公開のお知らせ」(2026-11-30 17:00)
- 3547 UNISIA HOLDINGS CO.｜PASS｜📌「（開示事項の経過）連結子会社における孫会社の株式譲渡完了に関するお知らせ」(2026-11-30 16:30)
- 7947 FP Corporation｜FAIL_INSEN｜📌「[Updated]Consolidated Financial Results for the Six Months Ended September 30, 2026 <under Japanese GAAP>」(2026-11-30 15:00)
- 3399 Maruchiyo Yamaokaya Corporation｜FAIL_INSEN｜📌「2027年1月期中間決算に関する機関投資家からの質問に対するご回答（一部）」(2026-11-30 16:00)
- 5133 Terilogy Holdings Corporation｜FAIL_INSEN｜📌「2027年３月期 第２四半期（中間期）決算説明会資料」(2026-11-30 16:30)
- 5033 Nulab Inc.｜FAIL_INSEN｜🔁「自己株式の取得および自己株式立会外買付取引（ToSTNeT-3）による自己株式の買付けに関するお知らせ」(2026-11-30 16:30)
- 3377 BIKE-O & Co., Ltd.｜FAIL_INSEN｜📌「執行役員の人事異動および組織変更に関するお知らせ」(2026-11-30 15:30)
- 428A Cypress Holdings Co., Ltd.｜FAIL_INSEN｜📌「従業員持株会の初回拠出（株式買付）開始に関するお知らせ」(2026-11-30 15:00)
- 4025 多木化学｜PASS｜📌「Notice regarding recognition of gain on sale of Investment Securities (Extraordinary Income)」(2026-11-30 17:00)
- 6676 BUFFALO INC.｜FAIL_INSEN｜📌「[Delayed]Notice Concerning Dividends of Surplus (Interim Dividends)」(2026-11-30 15:40)
- 6597 HPC SYSTEMS Inc.｜FAIL_INSEN｜📌「（開示事項の経過）特別当座貸越契約の締結に関するお知らせ」(2026-11-30 15:30)
- 9603 エイチ・アイ・エス｜FAIL_INSEN｜📌「【月次業績速報】2026年10月 旅行取扱高状況報告」(2026-11-30 16:30)
- 7182 ゆうちょ銀行｜FAIL_INSEN｜📌「「U-18 限定！ゆうちょで口座開設デビューキャンペーン」を実施します～口座開設から、将来に向けた資産形成までを応援！～」(2026-11-30 16:00)
- 6594 ニデック｜PASS｜📌「Notice Regarding Organizational and Personnel Changes」(2026-11-30 15:30)

## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&page=1〜45（11/28 08:00〜11/30 19:15 の掲載分・662件）・フォールバックなし・①-9へ引き渡し 1件
- 分類別（プール該当）: 📌その他重要開示95 / 🔁自己株式取得5
- 📌その他重要開示 2810 ハウス食Ｇ「Notice of Execution of an Agreement Relating to a Tender Offer for a Consolidated Subsidiary (Ichibanya Co., Ltd.) and Planned Change in Consolidated」(2026-11-30 19:15)
- 📌その他重要開示 2810 ハウス食Ｇ「連結子会社（株式会社壱番屋）に対する公開買付けに係る契約締結及び連結子会社の異動（予定）に関するお知らせ」(2026-11-30 19:15)
- 📌その他重要開示 7630 壱番屋「Notice Regarding Revision of Year-End Dividend Forecast for the FY Ending February 2027 (No Dividend) and Abolition of Shareholder Benefit Program」(2026-11-30 19:15)
- 📌その他重要開示 7630 壱番屋「KJ011株式会社による株式会社壱番屋（証券コード：7630）に対する 公開買付けの開始予定に関するお知らせ」(2026-11-30 19:15)
- 📌その他重要開示 7630 壱番屋「2027年２月期の期末配当予想の修正（無配）及び株主優待制度の廃止に関するお知らせ」(2026-11-30 19:15)
- 📌その他重要開示 7630 壱番屋「KJ011株式会社による当社株券に対する公開買付けの開始予定に関する賛同の意見表明及び応募推奨のお知らせ」(2026-11-30 19:15)
- 📌その他重要開示 2975 スターマイカ「Notice of Organizational and Personnel Changes at Core Operating Company」(2026-11-30 15:30)
- 📌その他重要開示 2975 スターマイカ「組織変更及び人事異動に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 2975 スターマイカ「（訂正）本日公表したPR情報の一部訂正について」(2026-11-30 18:30)
- 📌その他重要開示 4286 ＣＬＨＤ「『ちいかわベーカリー mini』オープンに関するお知らせ」(2026-11-30 18:00)
- 📌その他重要開示 9065 山九「Notice Regarding Determination of Selling Price and Other Matters」(2026-11-30 17:15)
- 📌その他重要開示 9065 山九「売出価格等の決定に関するお知らせ」(2026-11-30 17:15)
- 📌その他重要開示 3498 霞ヶ関Ｃ「Answers to Main Questions Submitted in Advance and Questions Asked at the 15th Annual General Meeting of Shareholders」(2026-11-30 15:30)
- 📌その他重要開示 3498 霞ヶ関Ｃ「第15期定時株主総会の主な事前質問および当日のご質問への回答について」(2026-11-30 15:30)
- 📌その他重要開示 3498 霞ヶ関Ｃ「コーポレート・ガバナンスに関する報告書 2026/11/30」(2026-11-30 17:11)
- 📌その他重要開示 153A カウリス「2026年12月期 第３四半期 決算説明会書き起こし記事及びアーカイブ動画公開のお知らせ」(2026-11-30 17:00)
- 📌その他重要開示 2801 キッコマン「Notice Concerning Repurchase of Own Shares Through Off-Auction Own Share Repurchase Trading System (ToSTNeT-3)」(2026-11-30 17:00)
- 🔁自己株式取得 2801 キッコマン「自己株式立会外買付取引（ToSTNeT-3）による自己株式の買付けに関するお知らせ」(2026-11-30 17:00)
- 📌その他重要開示 4025 多木化「Notice regarding recognition of gain on sale of Investment Securities (Extraordinary Income)」(2026-11-30 17:00)
- 📌その他重要開示 4025 多木化「Notice Concerning Determination of Matters Related to Acquisition of Own Shares (Acquisition of Own Shares Under the Provisions of the Articles of Inc」(2026-11-30 17:00)
- 📌その他重要開示 4025 多木化「Notice regarding action to implement management that is conscious of cost of capital and stock price (Update)」(2026-11-30 17:00)
- 📌その他重要開示 4025 多木化「投資有価証券売却益（特別利益）の計上に関するお知らせ」(2026-11-30 17:00)
- 🔁自己株式取得 4025 多木化「自己株式取得に係る事項の決定に関するお知らせ （会社法第165条第２項の規定による定款の定めに基づく自己株式の取得）」(2026-11-30 17:00)
- 📌その他重要開示 4025 多木化「資本コストや株価を意識した経営の実現に向けた対応について（アップデート）」(2026-11-30 17:00)
- 📌その他重要開示 3547 ユニシアＨＤ「（開示事項の経過）連結子会社における孫会社の株式譲渡完了に関するお知らせ」(2026-11-30 16:30)
- 🔁自己株式取得 5033 ヌーラボ「自己株式の取得および自己株式立会外買付取引（ToSTNeT-3）による自己株式の買付けに関するお知らせ」(2026-11-30 16:30)
- 📌その他重要開示 5133 テリロジＨＤ「2027年３月期 第２四半期（中間期）決算説明会資料」(2026-11-30 16:30)
- 📌その他重要開示 5803 フジクラ「Completion of Payment for Disposal of Treasury Shares as Restricted Stock Incentives for the Employee Stock Ownership Plan and Notice Concerning Parti」(2026-11-30 16:30)
- 📌その他重要開示 5803 フジクラ「従業員持株会向け譲渡制限付株式インセンティブとしての自己株式の処分の払込完了及び一部失権に関するお知らせ」(2026-11-30 16:30)
- 📌その他重要開示 9603 ＨＩＳ「HIS、公益財団法人日本相撲協会とオフィシャルパートナー契約を締結」(2026-11-30 11:00)
- 📌その他重要開示 9603 ＨＩＳ「【月次業績速報】2026年10月 旅行取扱高状況報告」(2026-11-30 16:30)
- 📌その他重要開示 9934 因幡電産「Notice Concerning Revision of Dividend Forecast (Dividend Increase) and Determination of matters related to Acquisition of Own Shares」(2026-11-30 15:30)
- 🔁自己株式取得 9934 因幡電産「配当予想の修正（増配）及び自己株式取得に係る事項の決定に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 9934 因幡電産「Notice Concerning Repurchase of Own Shares Through Off-Auction Own Share Repurchase Trading System (ToSTNeT-3)」(2026-11-30 16:30)
- 🔁自己株式取得 9934 因幡電産「自己株式立会外買付取引（ToSTNeT-3）による自己株式の買付けに関するお知らせ」(2026-11-30 16:30)
- 📌その他重要開示 3399 山岡家「2027年1月期中間決算に関する機関投資家からの質問に対するご回答（一部）」(2026-11-30 16:00)
- 📌その他重要開示 428A サイプレス「従業員持株会の初回拠出（株式買付）開始に関するお知らせ」(2026-11-30 15:00)
- 📌その他重要開示 428A サイプレス「支配株主等に関する事項について」(2026-11-30 16:00)
- 📌その他重要開示 6072 ＥＲＴＨ「「第17回個人投資家サミット」登壇のお知らせ」(2026-11-30 16:00)
- 📌その他重要開示 6072 ＥＲＴＨ「株式会社ジャパン・インベスター・インターフェースによるリサーチレポートの配信のお知らせ」(2026-11-30 16:00)
- 📌その他重要開示 7182 ゆうちょ銀「「U-18 限定！ゆうちょで口座開設デビューキャンペーン」を実施します～口座開設から、将来に向けた資産形成までを応援！～」(2026-11-30 16:00)
- 📌その他重要開示 7537 丸文「丸文、みずほ銀行と「Mizuho Eco Finance」に基づく融資契約を締結」(2026-11-30 16:00)
- 📌その他重要開示 8601 大和「大和総研、大和証券での活用実績を有する AI音声認識・要約システム 「Daiwa Speech Assistant」を京都銀行に導入」(2026-11-30 11:00)
- 📌その他重要開示 8601 大和「大和総研とCTC、サプライチェーンのセキュリティ対策強化に向け協業」(2026-11-30 16:00)
- 📌その他重要開示 4062 イビデン「Notice Regarding Capital Investment for High-Performance IC Package Substrates (Acquisition of Fixed Assets)」(2026-11-30 15:40)
- 📌その他重要開示 4062 イビデン「高機能ICパッケージ基板向け設備投資（固定資産の取得）に関するお知らせ」(2026-11-30 15:40)
- 📌その他重要開示 6676 ＢＵＦ「[Delayed]Notice Concerning Dividends of Surplus (Interim Dividends)」(2026-11-30 15:40)
- 📌その他重要開示 6676 ＢＵＦ「[Delayed]Notice Concerning Amendment (Expansion of Acquisition Limit) to Matters Relating to Purchase of Treasury Shares」(2026-11-30 15:40)
- 📌その他重要開示 1911 住友林「Notice of Change of Representative Directors」(2026-11-30 15:30)
- 📌その他重要開示 1911 住友林「代表取締役の異動に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 1911 住友林「Establishment of a Specified Subsidiary Company」(2026-11-30 15:30)
- 📌その他重要開示 1911 住友林「特定子会社の設立に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 212A ＦＥＡＳＹ「関東エリアを中心に強固な顧客基盤と店舗ネットワークを有する株式会社有賀園ゴルフとのフランチャイズ契約締結に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 3197 すかいらーく「Notice Concerning Completion of Acquisition of All Shares of Shin-Shin Co., Ltd. and Making Shin-Shin Our Full Subsidiary」(2026-11-30 15:30)
- 📌その他重要開示 3197 すかいらーく「株式会社 Shin-Shin（旧商号：有限会社Shin-Shin）の株式の取得（子会社化）完了に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 3252 地主「JINUSHIリースバック提案により、首都圏にある複数の工場の土地を取得」(2026-11-30 15:30)
- 📌その他重要開示 3252 地主「Q&A Regarding FY12/26 3Q Financial Results」(2026-11-30 15:30)
- 📌その他重要開示 3252 地主「2026年12月期 第3四半期決算に関する質疑応答」(2026-11-30 15:30)
- 📌その他重要開示 3377 バイク王「執行役員の人事異動および組織変更に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 4377 ワンキャリア「Frequently Asked Questions and Answers Regarding Financial Results」(2026-11-30 15:30)
- 📌その他重要開示 4377 ワンキャリア「決算に関するよくある質問と回答」(2026-11-30 15:30)
- 📌その他重要開示 4502 武田「Business Report: The 150th Interim Period」(2026-11-30 15:30)
- 📌その他重要開示 4502 武田「第150期中間期 事業活動のご報告」(2026-11-30 15:30)
- 📌その他重要開示 6574 コンヴァノ「（開示事項の経過）自己株式の消却完了に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 6594 ニデック「Notice Regarding Organizational and Personnel Changes」(2026-11-30 15:30)
- 📌その他重要開示 6594 ニデック「機構改革及び役員等の異動に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 6597 ＨＰＣシス「（開示事項の経過）特別当座貸越契約の締結に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 6745 ホーチキ「Notice Regarding Reorganization of UK Subsidiaries」(2026-11-30 15:30)
- 📌その他重要開示 6745 ホーチキ「英国子会社の組織再編（会社新設・事業移転・株式現物出資等）に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 8966 平和不リート「Notice Concerning New Acquisition and Reacquisition of CASBEE for Real Estate Certification」(2026-11-30 15:30)
- 📌その他重要開示 8966 平和不リート「ＣＡＳＢＥＥ不動産評価認証の新規取得、再取得に関するお知らせ」(2026-11-30 15:30)
- 📌その他重要開示 9110 ユナイテド海「Support for NYK’s Tender Offer and Recommendation to Tender; （Correction） Planned Share Repurchase Tender Offer」(2026-11-30 15:30)
- 📌その他重要開示 9110 ユナイテド海「「日本郵船による当社株式公開買付けへの賛同・応募推奨」及び（訂正）「自己株式公開買付け予定」の一部訂正」(2026-11-30 15:30)
- 📌その他重要開示 9616 共立メンテ「2026/10 Monthly Report」(2026-11-30 15:30)
- 📌その他重要開示 9616 共立メンテ「2026年10月度　経営情報　Monthly Report」(2026-11-30 15:30)
- 📌その他重要開示 7947 エフピコ「[Updated]Consolidated Financial Results for the Six Months Ended September 30, 2026 <under Japanese GAAP>」(2026-11-30 15:00)
- 📌その他重要開示 4206 アイカ「H1 Results for the Fiscal Year Ending March 31, 2027」(2026-11-30 14:45)
- 📌その他重要開示 4206 アイカ「2027年3月期第2四半期(中間期) 決算説明会」(2026-11-30 14:45)
- 📌その他重要開示 3697 ＳＨＩＦＴ「定款 2026/11/25」(2026-11-30 14:06)
- 📌その他重要開示 6741 日本信号「人事異動に関するお知らせ」(2026-11-30 14:00)
- 📌その他重要開示 558A スクイーズ「SQUEEZEの高GOP運営モデル、ブラックロック・ジャパン運用ファンド取得の「Minn 品川 East」を開業」(2026-11-30 13:30)
- 📌その他重要開示 2809 キユーピー「Notice Regarding Change of Representative Director」(2026-11-30 13:00)
- 📌その他重要開示 2809 キユーピー「代表取締役 社長執行役員の異動に関するお知らせ」(2026-11-30 13:00)
- 📌その他重要開示 6981 村田製「IR Day 2026 ＜Business Briefing＞」(2026-11-30 13:00)
- 📌その他重要開示 6981 村田製「IR Day 2026 ＜事業説明会＞」(2026-11-30 13:00)
- 📌その他重要開示 9889 ＪＢＣＣＨＤ「AIエージェントを利用するエンドポイント向けセキュリティサービスを提供開始」(2026-11-30 11:30)
- 📌その他重要開示 3696 セレス「妊娠・出産期に伴走する福利厚生制度を新たに導入～「女性活躍」と「共働き・共育て」を推進し変化に強い企業へ～」(2026-11-30 11:00)
- 📌その他重要開示 6533 オーケストラ「デジタルアイデンティティ、AIネイティブなマーケティングの実現に向け、AIオーケストレーション型ワークスペース「Forte.Workspace」の提供を開始」(2026-11-30 11:00)
- 📌その他重要開示 6914 オプテクスＧ「シーシーエスとHPCシステムズ、AI外観検査の課題解決に向けた協業を強化」(2026-11-30 11:00)
- 📌その他重要開示 3765 ガンホー「(Delayed)(Correction)Purchase in-game items from the website "GungHo Web Store" Service starts on November 26, 2026 (Thursday)!」(2026-11-30 10:50)
- 📌その他重要開示 6877 ＯＢＡＲＡＧ「2028年満期ユーロ円建取得条項付転換社債型新株予約権付社債の取得に係る 交付財産の決定に関するお知らせ」(2026-11-30 10:30)
- 📌その他重要開示 8084 ＲＹＯＤＥＮ「[Delayed]RYODEN REPORT 2026」(2026-11-30 00:30)
- 📌その他重要開示 8084 ＲＹＯＤＥＮ「[Delayed]Second Quarter of FYE2027 (Interim Period) Financial Results Briefing」(2026-11-30 09:00)
- 📌その他重要開示 4071 ＰＡコンサル「人的資本経営を牽引する先進企業6社を表彰！「第5回 科学的人事アワード」を開催。人材データ活用による組織変革・企業成長の実践事例を27年1月26日より配信」(2026-11-30 08:59)
- 📌その他重要開示 3496 アズーム「2026年定時株主総会招集通知に際しての電子提供措置事項（交付書面省略事項）」(2026-11-30 08:00)
- 📌その他重要開示 3496 アズーム「2026年定時株主総会招集通知」(2026-11-30 08:00)
- 📌その他重要開示 3993 パークシャ「第14期定時株主総会の招集に際しての 電子提供措置事項」(2026-11-30 08:00)
- 📌その他重要開示 3993 パークシャ「第14期定時株主総会招集ご通知」(2026-11-30 08:00)
- 📌その他重要開示 4884 クリングル「第25回定時株主総会資料（交付書面省略事項）個別注記表」(2026-11-30 08:00)
- 📌その他重要開示 4884 クリングル「第25回定時株主総会招集ご通知」(2026-11-30 08:00)

## 総当りゲート
### 5手法（スキャン由来を含む）（225）
- PASS 68: 8704 6943 1960 9107 6474 4471 6135 6914 4634 5186 9934 6454 9960 4042 6277 1662 5201 6379 6141 3131 5246 9766 3932 4063 3374 5803 6834 4062 6857 5801 8035 6918 4182 4368 6323 6779 2760 6762 6981 7735 1961 5384 6752 3436 4022 6505 255A 5706 6965 5208 6501 1982 7267 8795 9201 8309 8601 8604 6963 5367 1605 2914 9616 9532 1878 9042 3099 408A
- FAIL_UWAHIGE 38: 4286 8151 5711 5703 4188 6588 8084 7004 6473 6432 1721 1926 4403 9302 6845 4975 1951 6804 4043 9468 7942 9962 6850 1980 6016 6988 8159 6643 2802 9503 9984 4307 1801 5401 4005 7550 3087 7581
- FAIL_INSEN 119: 4249 6998 7637 4434 212A 5537 2975 6071 4377 4053 4258 1435 5821 558A 9554 262A 3798 6167 6238 9204 8336 3498 5741 167A 6724 6952 8133 8154 6448 3116 5463 8919 4633 4206 9037 5444 1968 4272 1663 5021 9301 6750 4768 4028 5602 4095 6741 9303 1979 4008 4061 8966 4746 8508 9722 6436 7821 2109 8343 7157 7167 4293 8032 5019 7177 6969 4410 3205 5832 4180 9110 3994 2331 3091 6758 4503 4417 7747 9434 7366 9048 6367 7433 6613 6227 6971 9432 6146 6723 4502 7832 4452 4684 9983 9843 4689 4478 4716 8766 4911 3197 9861 3028 9143 2809 2229 2269 2587 2670 2702 2801 2810 7630 3391 9064 7516 9021 2267 2695
### グランビル（165）
- PASS 24: 6744 4507 1938 4091 8056 6745 9735 3401 9824 9551 7970 2492 3547 4373 6877 6862 6317 7609 5256 6742 6958 7826 7213 4025
- FAIL_UWAHIGE 15: 3402 2429 4540 7181 3182 6574 3673 9678 4228 5027 7713 4040 3850 8070 4240
- FAIL_INSEN 126: 9279 3252 7419 3002 141A 4523 3964 9006 9075 2730 7730 3491 1941 3496 2502 6099 8934 4554 5930 7606 8016 8804 2206 9513 4568 1911 2488 417A 9418 9065 1925 6412 9956 9045 3231 4204 5423 2264 8801 8803 9007 4528 9025 9404 6072 1928 9869 9401 9936 2001 9605 8425 4543 3765 4765 8273 7480 4611 8388 3968 7537 153A 4443 456A 7678 4674 2384 4498 6947 2326 4475 4398 3042 436A 7947 3661 6533 3399 8923 5036 6080 9552 9889 3762 7504 5133 2664 336A 3697 4432 6191 4686 6445 6570 3851 6138 2489 3696 460A 8050 4431 5033 5252 9104 3377 4937 7083 6638 4667 6904 3763 428A 3371 4396 5599 4849 6676 3909 4884 3858 3565 8551 7184 4075 7360 8037
### 変化点（16）
- FAIL_UWAHIGE 3: 6866 8697 3993
- FAIL_INSEN 13: 5136 4011 7318 4488 593A 286A 6597 4483 3923 4165 4071 4493 3989
### 常駐観測（36）
- PASS 9: 5020 5713 3407 5802 7013 7011 7201 7012 6594
- FAIL_UWAHIGE 8: 5411 8411 6920 1812 8951 8031 8058 8591
- FAIL_INSEN 19: 8830 4661 8267 6301 7203 9020 8802 3382 9202 3289 9603 8952 7182 9433 4519 7741 8306 8316 9501
### 前夜提案の追加評価（プール外・4）: 4771:FAIL_INSEN 4401:FAIL_UWAHIGE 7148:PASS 6617:FAIL_INSEN
- 除籍（SBIグループ登録解除候補）: 5137 Smart Drive Co. Ltd. 5532 リアルゲイト 4401 ＡＤＥＫＡ 3563 ＦＯＯＤ　＆　ＬＩＦＥ　ＣＯＭＰＡＮＩＥＳ 9842 アークランズ 3549 クスリのアオキホールディングス 7269 スズキ 8137 サンワテクノス 5892 ＹＵＴＯＲＩ 150A ＪＳＨ 3891 ニッポン高度紙工業 9697 カプコン 6840 ＡＫＩＢＡホールディングス 8609 岡三証券グループ 9343 アイビス 4771 F&M Co., Ltd. 4933 I-ne CO., LTD. 9742 アイネス 3092 ＺＯＺＯ 4922 コーセーホールディングス 3040 ソリトンシステムズ 6036 ＫｅｅＰｅｒ技研 3692 ＦＦＲＩセキュリティ 8395 佐賀銀行 2962 テクニスコ 1975 新日本空調 6777 santec 4973 JCU 6407 CKD 6617 東光高岳 6941 山一電機 9308 乾汽船 4021 Nissan Chemical Corporation 6368 Organo Corp. 4205 Zeon Corporation 4980 Dexerials Corp. 6807 Japan Aviation Electronics Industry, Limited 5101 Yokohama Rubber Co., Ltd. 7276 Koito Manufacturing Co., Ltd. 7148 Financial Products Group Co., Ltd. 7995 Valqua Ltd. 6923 Stanley Electric Co., Ltd. 6481 THK Co., Ltd. 9072 NIKKON Holdings Co., Ltd. 4216 ASAHI YUKIZAI CORPORATION 7278 Exedy Corporation 6651 NITTO KOGYO Corporation 8616 Tokai Tokyo Financial Holdings, Inc. 8698 Monex Group, Inc. 6516 Sanyo Denki Co., Ltd. 6652 IDEC Corporation 6349 Komori Corporation 3612 WORLD CO.,LTD. 8975 Ichigo Office REIT Investment Corporation 6632 JVCKENWOOD Corporation 8113 Unicharm Corporation 8160 KISOJI CO., LTD. 2897 Nissin Foods Holdings Co., Ltd. 2811 Kagome Co., Ltd. 4045 Toagosei Co., Ltd. 6418 Japan Cash Machine Co., Ltd. 338A ZenmuTech,Inc. 4419 Finatext Holdings Ltd. 4968 Arakawa Chemical Industries,Ltd. 3793 Drecom Co., Ltd. 5381 Mipox Corp. 6508 Meidensha Corporation 7695 交換できるくん

## 機械詳細
- 検知内訳: プール 442（新規15・除籍68）・当夜指名 71（プール在籍 66・30暦日超で除籍済みのため再追加せず 5）・未マージPR由来 0（直近24時間に main 以外の更新ブランチなし）
- スキップ件数: SKIP 0・log 追記 1件（2026-11-30）
- ヘッドライン: PASS 101件中 101件付与（抜粋なし）・通知の抜粋10件はラウンドロビン
- PASS の群別: method23/ai45/granville24/universe9
- gate_history: gate_history/2026-11-30.json を新規作成
- grades.json: 1238銘柄/731KB・業種PER中央値 28業種・spm 付与 1147件
- kabutan 新規取得: 決算ページ 102件（PASS/PASS_DOJI＋保有・四半期表の発表日を hist に反映）・トップページ 39件/50件上限（業態の新規取得 39件・業種の埋め戻し 0件・取得不可 0件）・打ち切り0件
- profile_cache 総数 1191（本夜追加 39）・プール内 業種 付与済み 440/未付与 2・業態が「未取得」のまま出た件数 3
- earnings_log 総数 508／本夜追記 0（📊決算発表 0件）／リターン補完 8件／日足が取れず未補完 292件・gyoseki history 退避 0件（再計算未実施）
- 業績グレード再計算: 未実施（キャッシュ値使用）。条件該当（next_earnings 経過・100日以上・キャッシュなし）を recalc_queue へ 1件追加（総数 1）
- pool_bars.json: 447銘柄/384KB（1306 を含む）
- 鮮度ゲート: 鮮度切れ除外 24件・nom_age分布 0-2:126/3-10:227/11+:89・last_seen欠損 0件
- 記録の凍結: verdicts 446件（＝評価件数）／nominations 66件（新規15・再指名51）
- トレンド文脈: ctx レンジ172／不一致131／合致77／不一致（長期下向き）61／判定不能1・PASS のうち ctx 合致 10件・形態が付いた銘柄 235件
- 3日ルール: 判定2銘柄・streak≥3 0・streak=2 1・判定不可 0
- 業種別PER中央値: 算出できた業種 28・spm を写せた銘柄 425件（results）
- 開示の分類別件数（プール該当）: 📌その他重要開示95 / 🔁自己株式取得5・⚡材料後出し 38件
- 熟成由来の候補 0件（うちPASS 0）
- 権利情報: rights_cache 総数 505・本夜 配当更新0件／優待取得0件（T+1/T+2 は権利落ち日ではないため保有分も前回取得値を使用）
- 次回決算日: 付与 166件（一覧53/kabutan等113）／未発表 1072件・前年同期発表日 付与 716件・earnings_calendar.json 1238銘柄/178KB
- STEP 4.8: スキップ（week_open=false）
- master.json 変更行数: +11011/-15528（W=2・往復一致・仮ファイル経由で差し替え）
