# 夜間ゲート 2026-12-11（休日準備モード：日曜 12/13 実行・翌営業日 12/14 月の寄りに向けた準備）
## サマリー
- 評価 444 / PASS 39（PASS_DOJI 7）/ 発注可能提案 21件 / 市場: 弱気（2026-12-11）
- 実行モード: 休日準備（本日 2026-12-13 日 非営業日・翌 2026-12-14 月 営業日）/ base_day 2026-12-11 / week_open true（実行日が日曜）
- 📆 翌営業日 12/14: なし（T+2 12/15: なし／base_day 12/11: メジャーSQ）
- 📑指数: 低減対象 提案1件／PASS1件／プール50件・新規採用 10件（index_flags 2026-10-07 公表分）・次の低減日 01/29 第2回/8（あと32営業日・10営業日超先のため予告なし）
- 同じ base_day（12/11 金）の金曜夜の実行と同じ足で再判定（verdict は全件一致）。今夜の差分は 12/11 15:00 以降〜12/13 の開示の取り込みと、土曜に更新された業績・値頃感キャッシュの反映
- 業績グレードはキャッシュ値（再計算なし）。値頃感は PASS/PASS_DOJI を当日終値で再計算
## 検証結果
- V1: ✅ proposals 21＝results entry_price 21＝模擬行 21＝通知母数 21
- V2: ✅ PASS+DOJI 39＝提案 21＋除外 14＋常駐観測 4・order_status null 0件
- V3: ✅ code重複 0件
- V4: ✅ 既存 static 変更 0件
- V5: ✅ 変更キー ['night_gate', 'pipeline', 'rights_cache']・night_gate 内 ['log', 'pool', 'results']・pipeline.runs ['night_gate']・profile_cache 既存書換 0・gyoseki_cache 変更 0件（next_earnings のみ: True）
- V6: ✅ 絵文字不整合 0件
- V7: ✅ 必須セクション存在・week_open=true（📅今週のカタリストあり）
- V8: ✅ 模擬行 21行: ｜後ろ空・単元記載・カンマなし
- V9: ✅ gate_history/2026-12-11.json は既存のためスキップ（金曜実行で作成済み・作成後不変）
- V10: ✅ base_day 4箇所 ['2026-12-11']（results/today/gate_history ファイル名/模擬1行目）
- V11: ✅ master.json +5689/-5157（W=2 往復一致・.new 経由で差し替え）・上限70,000行以内
- V12: ✅ proposals/模擬行/results の順序一致（STEP 5.2(1) のキーで再ソート一致）
- V13: ✅ grades 1277銘柄（和集合 1277・gyoseki∪valuation∪profile）/758KB・20キー True・nx一致 True・業種中央値再計算一致 True・gyf/trp型・psr範囲 True（pg 範囲外 0件はキャッシュ値の写し）・ix件数一致 True
- V14: ✅ 出所不明・写し違い 0・保持 31件 {'kenmo_momentum': 15, 'granville_oshime': 2, 'choruko_reversal': 9, 'stf_kakuhen': 1, 'ai_reversal': 1, 'dm_reversal': 1, 'granville_tenkan': 2}／null 413件
- V15: ✅ PASS 39件中 39件付与・5キー True・4項目に未取得/取得不可 5件（業績キャッシュのグレード値そのものが「取得不可」のものはグレード欠損の表示）
- V16: ✅ 📊 当夜 5件（未記録 0・本夜追記 0・既存重複除く）・grade_before は再計算前（再計算なし）・history最大 3・earnings_log 523件
- V17: ✅ pool_bars 446銘柄・先読みゼロ・保有3銘柄すべて収録 True・3日ルール判定 1/判定不可 2
- V18: ✅ 鮮度切れ 7件すべて nom_age>10・誤除外0・全件 nom_age 保持
- V19: ✅ gate_history 既存のためスキップ（verdicts／nominations は金曜作成分が正・追記しない）
- V20: ✅ 1278銘柄・nx非null 279（うち過去日 118＝kabutan/前回値の過去日を保持）・hist有 1212・pxd 831・200KB
- V21: ✅ recent_pass 506銘柄・出所あり・当夜提案全件含む True・保有情報不使用（保有のみ銘柄の混入 0件）
- V22: ✅ PASS_DOJI 7件 規則どおり True・⏸位置不適の条件成立 True/✅誤通過0 True・トラップ True・RS20 付与 444/444・RSタグ整合 True
## 保有アラート
- 保有3銘柄・アラート9件（詳細は通知）
## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 506・日程不明（❓）443・🚨6／📉4／⏰6／📋28（保有情報は使っていない）
- 🚨決算直前 12/14(残1営業日) 3038 Kobe Bussan Co., Ltd.｜最後の提案 12/10（reversal 2799・✅即時可）｜当夜 FAIL_INSEN
- 🚨決算直前 12/11(残0営業日) 446A ノースサンド｜最後の提案 12/10（oshime 2596.4・⏳待機: 到達まで乖離-18.0%）｜当夜 FAIL_INSEN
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
  - 12/14(月) 日本総険(5840) 福証Q-Board上場予定（ipo_listing）
  - 12/15(火) FOLIO HD(677A)公開780円・パイフォトニクス(680A)公開1,010円 購入申込期限 12/15。次回実行(12/20)前に締まる(Berry 681Aは上場延期)（bb_deadline）
  - 12/15(火) スマートニュース(676A) 東証グロース上場予定(WHI Holdings 679Aは12/07上場延期)（ipo_listing）
  - 12/16(水) IGHD(686A)3,470円・コネクティ(688A)1,620円・GROWTH VERSE(710A)1,890円・コスモルート(687A)660円 購入申込期限 12/16。次回実行(12/20)前に締まる（bb_deadline）
  - 12/17(木) FOLIO HD(677A)東証グロース・パイフォトニクス(680A)名証ネクスト 上場予定（ipo_listing）
  - 12/17(木) ユニテックフーズ(711A)1,250円・ヒューマンアジャスト(249A)660円 購入申込期限 12/17。次回実行(12/20)前に締まる（bb_deadline）
  - 12/18(金) IGホールディングス(686A)東証スタンダード・コネクティ(688A)/GROWTH VERSE(710A)東証グロース 上場予定（ipo_listing）
- (b) 今週の市場イベント（日付計算）: 12/18(金): 日銀結果（後場から）
- (b) 市場イベント（検索スニペット）: 日銀金融政策決定会合 12/17〜18（結果 12/18）の言及あり。その他の指標日程はスニペットが前年記事と混在していたため採用しない（推定しない）
- (c) 週末材料（12/11 大引け以降・PASS 銘柄・開示一覧の見出し）: 6857 Corporate Governance Report／4755 法定事前開示書類(会社分割)（楽天トータルソリューションズ株式会社）／4755 Notice Regarding the Shareholder Benefits Program for the 30th Fiscal Year／4755 第30期 株主優待制度に関するお知らせ／4755 Notice Regarding Business Succession Through Company Split (Simplified Absorption-Type Split)／4755 会社分割（簡易吸収分割）による事業の承継に関するお知らせ／6857 コーポレート・ガバナンスに関する報告書 2026/12/11
- (d) theme_watch / changepoint_watch のシグナル点灯: 🔔 4375 Safie Inc.（theme saas_naiseika）／🔔🔔 4441 Tobila Systems Inc.（changepoint・-9.09pt）／🔔🔔 593A Tier IV, Inc.（changepoint・-5.76pt）／🔔🔔 5136 tripla Co., Ltd.（changepoint・0.47pt）／🔔 8084 Ryoden Corporation（changepoint・0.74pt）／🔔 4375 Safie Inc.（changepoint・0.34pt）
- カタリストは日程であって売買理由ではない。跨ぐか手仕舞うかは事前に決める（教訓⑲）
## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-12-11 の提案 21件 → 約定 0・不約定 0・判定不能 21（判定日 12/14 の足が未到来。日曜実行で base_day が前夜と同じため。12/14 の約定判定は月曜夜の実行で行う）
## 模擬テンプレ
```
# base_day 2026-12-11 ／ 提案21件
# 使い方: 参戦する0〜3銘柄の行だけをコピーし、｜の後ろに参戦理由を書いてポジション株PJへ送る。
# 選ばなかった行は送らなくてよい（全行に理由を書く必要はない）。見送りは末尾の1行で足りる。
# 特定銘柄を理由つきで見送る場合のみ『模擬 見送り {code} ｜{理由}』を送る。
模擬 7678 kenmo_momentum 逆指値4640 SL4356.9 単元100 🎯 ｜
模擬 5741 choruko_reversal 指値1607 SL1550 単元100 ｜
模擬 3349 choruko_reversal 指値5805 SL5649 単元100 ｜
模擬 9627 choruko_reversal 指値5630 SL5090 単元100 ｜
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
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜1,140｜💰11.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 63.9%
- 4249 MORIROKU COMPANY LTD.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜2,749｜💰27.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3374 Naigai Tec Corporation｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜1,780｜💰17.8万円｜—｜⚠日程不明 📐進捗 上振れ 59.0%
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜2,807｜💰28.1万円｜—｜⚠日程不明 📐進捗 上振れ 67.5%
- 6570 Kyowa Corporation Co. Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜3,545｜💰35.5万円｜—｜⚠日程不明 📐進捗 上振れ 28.1%
- 7480 Suzuden Corporation｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜3,555｜💰35.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5136 tripla Co.,Ltd.｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜2,525｜💰25.2万円｜—｜⏰決算 12/15(残2営業日) 📐進捗 上振れ 64.1%
- 6862 Minato Holdings Inc.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_UWAHIGE｜2,873｜💰28.7万円｜—｜⚠日程不明 📐進捗 上振れ 33.9%
- 4238 Miraial Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜1,766｜💰17.7万円｜—｜⚠日程不明 📐進捗 遅れ -30.2%
- 7637 Hakudo Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜3,290｜💰32.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 23.6%
- 4434 Serverworks Co., Ltd.｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜2,977｜💰29.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1,340｜💰13.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 12/25(残10営業日) ⚡材料後出し
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,154｜💰11.5万円｜—｜⚠日程不明 📐進捗 上振れ 44.7%
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3,325｜💰33.2万円｜—｜⚠日程不明
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3,115｜💰31.1万円｜—
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜1,988｜💰19.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚡材料後出し 📐進捗 上振れ 34.3%
- 212A FIT EASY Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,850｜💰28.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⏰決算 12/15(残2営業日)
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3,050｜💰30.5万円｜—｜⚠日程不明 📐進捗 上振れ 85.9%
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,566｜💰15.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 37.3%
- 147A SORACOM,INC.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,018｜💰10.2万円｜—｜⚠日程不明 📐進捗 上振れ 17.7%
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜537｜💰5.4万円｜—｜⚠日程不明 📐進捗 遅れ -80.0%
- 6071 IBJ, Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜861｜💰8.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4377 Ｇ－ワンキャリア｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,409｜💰24.1万円｜—｜⚠日程不明 📐進捗 上振れ 15.9%
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,529｜💰15.3万円｜—｜🚨決算直前 12/11(残0営業日)
- 6387 SAMCO, Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜5,770｜💰57.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 90.5%
- 4771 F&M Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3,060｜💰30.6万円｜—｜⚠日程不明 📐進捗 上振れ 68.0%
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜576｜💰5.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 146A Columbia Works Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜2,995｜💰29.9万円｜—｜⚠日程不明 📐進捗 遅れ -32.2%
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜841｜💰8.4万円｜—｜⚠日程不明
- 4058 Toyokumo, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜2,033｜💰20.3万円｜—｜⚠日程不明 📐進捗 上振れ 16.9%
- 558A SQUEEZE Inc.｜kenmo_momentum｜⚡好調｜🟡やや割高｜FAIL_INSEN｜6,270｜💰62.7万円｜—｜⚠日程不明
- 7678 ASAKUMA CO.,LTD.｜kenmo_momentum｜⚡好調｜🔴過熱｜PASS｜4,610｜💰46.1万円｜momentum 逆指値4640 上限4686.4 SL4356.9 想定損失幅6.1%。（✅即時可）｜⚠日程不明 📐進捗 遅れ -19.9% 🎯2手法一致｜🎯
  > 【業態】愛知中心に「ステーキのあさくま」を店舗展開。テンポスホールディングス子会社。
  > 【いま】終値3,318円・直近5日+2.67%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🔴過熱（0.0/7） — PER118.21倍・PEG4.318・52週98.9% ／ 💰単元46.1万円
  > 【戦略】当日高値超えの逆指値4640円で順張り参戦を検討。上限4686.4円・SL4356.9円目安
- 8151 TOYO Corporation｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜1,824｜💰18.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9554 AViC Co. Ltd.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜1,533｜💰15.3万円｜—｜⚠日程不明
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1,093｜💰10.9万円｜—｜⚠日程不明 📐進捗 遅れ -48.1%
- 9560 PROGRIT, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜970｜💰9.7万円｜—
- 4441 Tobila Systems, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,350｜💰13.5万円｜—｜📉決算反応日 12/11
- 3798 ULS Group Incorporated｜kenmo_momentum｜✅順調｜💎割安｜FAIL_INSEN｜499｜💰5.0万円｜—｜⚠日程不明 📐進捗 遅れ -12.6%
- 4743 ITFOR Inc.｜kenmo_momentum｜✅順調｜💎割安｜FAIL_UWAHIGE｜1,562｜💰15.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.4%
- 6943 ＮＫＫスイッチズ｜kenmo_newhigh｜🚀確変｜🟢値頃｜FAIL_INSEN｜6,600｜💰66.0万円｜—｜⚠日程不明
- 1960 サンテック｜kenmo_newhigh｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1,759｜💰17.6万円｜—｜⚠日程不明 📐進捗 上振れ 62.5%
- 6238 フリュー｜kenmo_newhigh｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1,685｜💰16.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -10.1%
- 7685 BuySell Technologies Co., Ltd.｜choruko_reversal｜🚀確変｜💎割安｜FAIL_INSEN｜1,979｜💰19.8万円｜—｜⚠日程不明
- 8336 Musashino Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜2,207｜💰22.1万円｜—｜⚠日程不明
- 9107 Kawasaki Kisen Kaisha, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3,073｜💰30.7万円｜—｜⚠日程不明
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜5,940｜💰59.4万円｜—
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜1,607｜💰16.1万円｜reversal 終値指値1607 SL1550 想定損失幅3.5%。（✅即時可）｜⚠日程不明 📐進捗 上振れ 12.4%
  > 【業態】アルミ総合メーカー。圧延板材で国内トップ・世界3位。加工製品向け部材提供も。
  > 【いま】終値3,318円・直近5日-0.43%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（7.0/7） — PER5.60倍・PEG—・52週2.8% ／ 💰単元16.1万円
  > 【戦略】当日終値1607円の指値で反転を取りにいく。SL1550円（直近5日安値）
- 6474 Nachi-Fujikoshi Corp.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜969｜💰9.7万円｜—｜📐進捗 上振れ 57.4%
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜747｜💰7.5万円｜—｜⚠日程不明
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜2,410｜💰24.1万円｜—｜📋カルテ窓 01/05(残15営業日)
- 4188 三菱ケミカルグループ｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,022｜💰10.2万円｜—｜⚠日程不明 📐進捗 遅れ -55.9%
- 6952 カシオ｜choruko_reversal｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜2,128｜💰21.3万円｜—｜⚠日程不明 📐進捗 上振れ 18.1%
- 6914 OPTEX GROUP Company Limited｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜2,870｜💰28.7万円｜—｜⚠日程不明 📐進捗 上振れ 16.8%
- 7261 Mazda Motor Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1,002｜💰10.0万円｜—｜⚠日程不明
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜PASS_DOJI｜2,330｜💰23.3万円｜⛔型不一致(十字線: トウバ)｜⚠日程不明
  > 【業態】香川地盤の地銀で県内首位。大阪や岡山などに展開。大企業取引が多い。
  > 【いま】終値3,318円・直近5日-5.01%（材料未確認）
  > 【調子】🔥絶好調（8/13）
  > 【水準】💎割安（6.0/7） — PER10.55倍・PEG0.312・52週44.7% ／ 💰単元23.3万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 4061 Denka Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜2,851｜💰28.5万円｜—｜⚠日程不明 📐進捗 上振れ 71.4%
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜1,985｜💰19.9万円｜—｜⚠日程不明
- 3116 Toyota Boshoku Corp.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜2,056｜💰20.6万円｜—｜⚠日程不明 📐進捗 遅れ -36.8%
- 4887 SAWAI GROUP HOLDINGS Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜1,459｜💰14.6万円｜—｜⚠日程不明 📐進捗 遅れ -57.3%
- 7004 Kanadevia Corporation｜choruko_reversal｜⚠減速｜💎割安｜FAIL_UWAHIGE｜977｜💰9.8万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） ⚠バリュートラップ疑い
- 7545 Nishimatsuya Chain Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜1,769｜💰17.7万円｜—｜📋カルテ窓 12/25(残10営業日) 📐進捗 遅れ -10.2%
- 1968 Taihei Dengyo Kaisha, Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2,298｜💰23.0万円｜—｜⚠日程不明 📐進捗 上振れ 11.4%
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2,771｜💰27.7万円｜—｜⚠日程不明 📐進捗 上振れ 14.5%
- 2782 Seria Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜PASS_DOJI｜3,675｜💰36.8万円｜⛔型不一致(十字線: トウバ)｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 20.0%
  > 【業態】100円ショップ大手。中部地方軸に全国展開。POS活用と商品開発に注力。
  > 【いま】終値3,318円・直近5日-9.26%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】🟢値頃（5.0/7） — PER14.96倍・PEG1.219・52週25.0% ／ 💰単元36.8万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 4633 Sakata Inx Corp.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2,450｜💰24.5万円｜—｜⚠日程不明
- 9069 SENKO Group Holdings Co.Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜2,158｜💰21.6万円｜—｜⚠日程不明
- 9621 CTI Engineering Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜3,145｜💰31.4万円｜—｜⚠日程不明
- 9037 Hamakyorex Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,624｜💰16.2万円｜—｜⚠日程不明
- 6432 Takeuchi Mfg.Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜6,700｜💰67.0万円｜—｜📋カルテ窓 01/13(残20営業日)
- 4784 GMO internet,Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜313｜💰3.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 16.8%
- 1911 Sumitomo Forestry Co., Ltd.｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜1,081｜💰10.8万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 16.2%
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜7,211｜💰72.1万円｜—｜⚠日程不明
- 8233 Takashimaya Company, Limited｜choruko_reversal｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜2,081｜💰20.8万円｜—｜📋カルテ窓 12/25(残10営業日)
- 3291 Iida Group Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜1,908｜💰19.1万円｜—｜⚠日程不明 📐進捗 上振れ 15.2%
- 4272 Nippon Kayaku Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜1,823｜💰18.2万円｜—｜⚠日程不明 📐進捗 上振れ 13.1%
- 8923 Tosei Corporation｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_UWAHIGE｜1,720｜💰17.2万円｜—｜📋カルテ窓 01/13(残20営業日)
- 3279 Activia Properties, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜119,400｜💰11.9万円｜—
- 1663 K&O Energy Group, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1,857｜💰18.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 11.0%
- 6080 M&A Capital Partners Co. Ltd.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜4,230｜💰42.3万円｜—｜⚠日程不明 ⚡材料後出し
- 4975 JCU Corporation｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜5,070｜💰50.7万円｜—｜⚠日程不明
- 5021 コスモＨＤ｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜3,340｜💰33.4万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 12.4%
- 3097 The Monogatari Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜5,210｜💰52.1万円｜—｜⚠日程不明 📐進捗 遅れ -49.4%
- 9301 三菱倉｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜1,280｜💰12.8万円｜—｜⚠日程不明
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜3,630｜💰36.3万円｜—｜⚠日程不明 📐進捗 上振れ 12.4%
- 9024 Seibu Holdings, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜3,548｜💰35.5万円｜—｜⚠日程不明 📐進捗 上振れ 36.3%
- 6277 Hosokawa Micron Corporation｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜5,920｜💰59.2万円｜—｜⚠日程不明
- 4768 OTSUKA CORPORATION｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜4,104｜💰41.0万円｜—｜⚠日程不明
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜1,354｜💰13.5万円｜—｜📋カルテ窓 01/12(残19営業日)
- 1662 Japan Petroleum Exploration Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜1,507｜💰15.1万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 38.3%
- 6412 Heiwa Holdings Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜1,958｜💰19.6万円｜—｜⚠日程不明 📐進捗 遅れ -30.0%
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜PASS｜5,805｜💰58.0万円｜reversal 終値指値5805 SL5649 想定損失幅2.7%。（✅即時可）｜📋カルテ窓 01/12(残19営業日)
  > 【業態】九州地盤にドラッグストアを展開。郊外型大型店、食品や低価格戦略が強み。
  > 【いま】終値3,318円・直近5日-1.86%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🟡やや割高（2.8/7） — PER14.98倍・PEG6.156・52週7.9% ／ 💰単元58.0万円
  > 【戦略】当日終値5805円の指値で反転を取りにいく。SL5649円（直近5日安値）
- 9065 Sankyu Inc.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜1,640｜💰16.4万円｜—｜⚠日程不明
- 4095 Nihon Parkerizing Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜1,695｜💰16.9万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 18.1%
- 5201 AGC Inc.｜choruko_reversal｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜4,821｜💰48.2万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 46.2%
- 9303 Sumitomo Warehouse Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜3,785｜💰37.9万円｜—｜⚠日程不明 📐進捗 上振れ 17.0%
- 4776 Cybozu, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜2,584｜💰25.8万円｜—｜⚠日程不明 📐進捗 上振れ 15.0%
- 9627 Ain Holdings Inc.｜choruko_reversal｜➖横ばい｜⚪妥当｜PASS｜5,630｜💰56.3万円｜reversal 終値指値5630 SL5090 想定損失幅9.6%。（✅即時可）｜📉決算反応日 12/11 ⚠1単元でリスク枠超過（54,000円）
  > 【業態】調剤薬局首位。大型店を全国展開。女性向けドラッグストアも。雑貨フランフラン買収。
  > 【いま】終値3,318円・直近5日+8.48%（材料未確認）
  > 【調子】➖横ばい（2/13）
  > 【水準】⚪妥当（4.2/7） — PER13.22倍・PEG2.368・52週31.7% ／ 💰単元56.3万円
  > 【戦略】当日終値5630円の指値で反転を取りにいく。SL5090円（直近5日安値）／⚠1単元リスク54,000円（枠超過）
- 4043 Tokuyama Corporation｜choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜3,583｜💰35.8万円｜—｜⚠日程不明 📐進捗 遅れ -16.5%
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜116,000｜💰11.6万円｜—
- 6463 TPR Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜1,406｜💰14.1万円｜—｜⚠日程不明
- 9468 カドカワ｜choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜3,670｜💰36.7万円｜—｜⚠日程不明 📐進捗 遅れ -27.0%
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜2,901｜💰29.0万円｜—｜📋カルテ窓 12/28(残11営業日) ⚠業績基調が下向き（⚠減速）
- 8508 J Trust Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜607｜💰6.1万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 40.4%
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜2,812｜💰28.1万円｜—｜🚨決算直前 12/14(残1営業日) ⚠業績基調が下向き（⚠減速）
- 6460 Sega Sammy Holdings Inc.｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜3,274｜💰32.7万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 12.6%
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜1,942｜💰19.4万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 遅れ -18.2%
- 9008 Keio Corporation｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜733｜💰7.3万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 6379 レイズネク｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜990｜💰9.9万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 21.9%
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal｜🔻悪化｜🔴過熱｜FAIL_INSEN｜6,134｜💰61.3万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 遅れ -19.3%
- 7157 Lifenet Insurance Company｜choruko_reversal｜取得不可｜💎割安｜PASS｜1,147｜💰11.5万円｜reversal 終値指値1147 SL1120 想定損失幅2.4%。（⏸トラップ疑い・確認足待ち）｜⚠日程不明
  > 【業態】インターネット専業生保の草分け。簡素化、割安な保険料に特色。KDDIと提携。
  > 【いま】終値3,318円・直近5日-2.71%（材料未確認）
  > 【調子】取得不可（—/13）
  > 【水準】💎割安（7.0/7） — PER11.25倍・PEG—・52週2.2% ／ 💰単元11.5万円
  > 【戦略】当日終値1147円の指値で反転を取りにいく。SL1120円（直近5日安値）
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜1,362｜💰13.6万円｜—｜⚠日程不明 📐進捗 遅れ -14.5%
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜1,172｜💰11.7万円｜—｜⚠日程不明 📐進捗 上振れ 25.2%
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜2,239｜💰22.4万円｜—｜⚠日程不明
- 9166 GENDA Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜548｜💰5.5万円｜—｜🚨決算直前 12/14(残1営業日)
- 8304 Aozora Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜2,755｜💰27.6万円｜—｜⚠日程不明 📐進捗 上振れ 11.0%
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜2,060｜💰20.6万円｜—｜⚠日程不明 📐進捗 上振れ 10.1%
- 4324 Dentsu Group Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜3,493｜💰34.9万円｜—｜⚠日程不明
- 6141 DMG MORI CO., LTD.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜2,543｜💰25.4万円｜—｜⚠日程不明
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜838｜💰8.4万円｜—｜⚠日程不明
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜1,215｜💰12.2万円｜—｜⚠日程不明
- 319A Next Generation Technology Group, Inc.｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜16,230｜💰162.3万円｜—｜⚠日程不明
- 8032 紙パル商｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜🟡やや割高｜FAIL_INSEN｜1,127｜💰11.3万円｜—｜⚠日程不明 📐進捗 上振れ 15.0%
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜PASS｜553｜💰5.5万円｜⛔提案なし(材料後出し)｜⚠日程不明 ⚡材料後出し
  > 【業態】ネット通販大手。金融、旅行、電子書籍、携帯電話、通信インフラなど幅広く展開。
  > 【いま】終値3,318円・直近5日+6.40%・📌法定事前開示書類(会社分割)（楽天トータルソリューションズ株式会社）
  > 【調子】業績データ取得不可(売上予想非開示)（—/13）
  > 【水準】⏸判定不能（—/7） — PER—倍・PEG—・52週9.5% ／ 💰単元5.5万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可｜⏸判定不能｜FAIL_INSEN｜674｜💰6.7万円｜—｜⚠日程不明
- 8698 Monex Group, Inc.｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜518｜💰5.2万円｜—｜⚠日程不明
- 3131 Shinden Hightex Corp.｜stf_kakuhen｜🚀確変｜💎割安｜FAIL_INSEN｜6,670｜💰66.7万円｜—｜⚠日程不明 📐進捗 上振れ 32.9% 🤖AI特需
- 9308 乾汽船｜stf_kakuhen｜🚀確変｜🟢値頃｜FAIL_INSEN｜2,117｜💰21.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 446A Northsand, Inc.｜stf_kakuhen｜🚀確変｜⚪妥当｜FAIL_INSEN｜2,887｜💰28.9万円｜—｜🚨決算直前 12/11(残0営業日) ⚡材料後出し
- 6969 松尾電機｜stf_kakuhen｜🔥絶好調｜💎割安｜PASS_DOJI｜949｜💰9.5万円｜momentum 逆指値976 上限985.8 SL918 想定損失幅5.9%。（⏳確認足待ち）｜⚠日程不明 📐進捗 上振れ 21.9% ⚠市場に劣後 RS20 -13.8pt
  > 【業態】コンデンサ大手。自動車用、産業用、タンタルに強み。電流ヒューズも。デンソー向け大。
  > 【いま】終値3,318円・直近5日-8.84%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】💎割安（7.0/7） — PER6.27倍・PEG0.122・52週9.4% ／ 💰単元9.5万円
  > 【戦略】当日高値超えの逆指値976円で順張り参戦を検討。上限985.8円・SL918円目安
- 3205 ダイドー｜stf_kakuhen｜🔥絶好調｜🟢値頃｜PASS｜733｜💰7.3万円｜momentum 逆指値735 上限742.4 SL690 想定損失幅6.1%。（⏸位置不適(25MA下 -0.73%／52週 10.1%)）｜⚠日程不明
  > 【業態】アパレル中堅。「ニューヨーカー」ブランドが主力。収益柱は不動産賃貸。中国積極展開。
  > 【いま】終値3,318円・直近5日-0.27%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】🟢値頃（5.0/7） — PER25.81倍・PEG0.040・52週10.1% ／ 💰単元7.3万円
  > 【戦略】当日高値超えの逆指値735円で順張り参戦を検討。上限742.4円・SL690円目安
- 4180 Appier Group, Inc.｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,233｜💰12.3万円｜—｜⚠日程不明
- 9962 ミスミグループ本社（ミスミＧ）｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜3,580｜💰35.8万円｜—｜⚠日程不明
- 3994 マネーフォワード｜stf_kakuhen｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜5,874｜💰58.7万円｜—｜🧭SR
- 2331 ＡＬＳＯＫ｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,458｜💰14.6万円｜—｜⚠日程不明 📐進捗 上振れ 15.6%
- 3091 ブロンコビリー｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜2,912｜💰29.1万円｜—｜⚠日程不明 🏠内需
- 6850 チノー｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,965｜💰19.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 30.4%
- 1980 ダイダン｜stf_kakuhen｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜3,545｜💰35.5万円｜—｜⚠日程不明 📐進捗 上振れ 52.8% 🤖AI特需
- 6016 ジャパンエンジン｜stf_kakuhen｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜10,310｜💰103.1万円｜—｜⚠日程不明
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜FAIL_INSEN｜4,072｜💰40.7万円｜—｜⚠日程不明 📐進捗 遅れ -35.4%
- 3932 アカツキ｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜PASS｜1,575｜💰15.8万円｜momentum 逆指値1586 上限1601.9 SL1489.9 想定損失幅6.1%。（✅即時可）｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 【業態】スマホゲームの企画・開発・運営。ゲーム、コミック配信を軸にIPコンテンツ領域を拡大。
  > 【いま】終値3,318円・直近5日+8.10%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】⚪妥当（4.2/7） — PER—倍・PEG—・52週93.2% ／ 💰単元15.8万円
  > 【戦略】当日高値超えの逆指値1586円で順張り参戦を検討。上限1601.9円・SL1489.9円目安
- 9434 ソフトバンク｜stf_kakuhen｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜245｜💰2.4万円｜—｜⚠日程不明 🤖AI特需
- 9048 名古屋鉄道｜value_gap｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,962｜💰19.6万円｜—｜⚠日程不明 🤷熟成
## グランビル銘柄
- 4587 Peptidream Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜825｜💰8.2万円｜—｜⚠日程不明 📐進捗 遅れ -40.6%
- 4406 New Japan Chemical Co., Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜239｜💰2.4万円｜—｜⚠日程不明 📐進捗 上振れ 13.9%
- 5411 JFEホールディングス｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,820｜💰18.2万円｜—｜⚠日程不明
- 9279 GIFT HOLDINGS INC.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜2,327｜💰23.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⏰決算 12/15(残2営業日)
- 6013 Takuma Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3,215｜💰32.1万円｜—｜⚠日程不明 📐進捗 上振れ 48.5%
- 3252 JINUSHI Co.,Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜2,846｜💰28.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8012 Nagase & Co., Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜1,202｜💰12.0万円｜—｜⚠日程不明 📐進捗 上振れ 26.1%
- 6482 Yushin Company｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜697｜💰7.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3402 Toray Industries, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,389｜💰13.9万円｜—｜⚠日程不明
- 141A TRIAL Holdings.Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3,650｜💰36.5万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明
- 8697 Japan Exchange Group, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,194｜💰21.9万円｜—｜⚠日程不明 📐進捗 上振れ 24.0%
- 7944 Roland Corporation｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜3,950｜💰39.5万円｜—｜⚠日程不明 📐進捗 上振れ 17.4%
- 4023 Kureha Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜4,160｜💰41.6万円｜—｜⚠日程不明
- 1938 NIPPON RIETEC CO., LTD.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2,856｜💰28.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 70.9%
- 1941 CHUDENKO CORPORATION｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜5,350｜💰53.5万円｜—｜⚠日程不明
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜2,958｜💰29.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 2502 Asahi Group Holdings, Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1,824｜💰18.2万円｜—｜⚠日程不明
- 3569 Seiren Co.,Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜3,445｜💰34.5万円｜—｜⚠日程不明
- 4091 Nippon Sanso Holdings Corporation｜granville_tenkan｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜6,200｜💰62.0万円｜—｜⚠日程不明 📐進捗 上振れ 16.9%
- 8934 Sun Frontier Fudousan Co., Ltd.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜2,312｜💰23.1万円｜—｜⚠日程不明 ⚡材料後出し 📐進捗 上振れ 46.5%
- 5930 Bunka Shutter Co., Ltd.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜1,836｜💰18.4万円｜—｜⚠日程不明 📐進捗 遅れ -19.0%
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,753｜💰17.5万円｜—｜⚠日程不明 📐進捗 上振れ 14.7%
- 4888 STELLA PHARMA CORPORATION｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜407｜💰4.1万円｜—｜⚠日程不明 📐進捗 遅れ -38.5%
- 7716 Nakanishi Inc.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1,581｜💰15.8万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 32.2%
- 9513 Electric Power Development Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜4,007｜💰40.1万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 18.7%
- 1820 Nishimatsu Construction Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜5,774｜💰57.7万円｜—｜⚠日程不明 📐進捗 上振れ 66.1%
- 2264 Morinaga Milk Industry Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜1,238｜💰12.4万円｜—｜⚠日程不明
- 5423 Tokyo Steel Manufacturing Co., Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_INSEN｜1,673｜💰16.7万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 遅れ -10.5%
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜✅順調｜🟢値頃｜FAIL_INSEN｜2,318｜💰23.2万円｜—｜⚠日程不明
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜2,318｜💰23.2万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 33.0%
- 1928 積水ハウス｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜3,240｜💰32.4万円｜—｜📉決算反応日 12/11 📐進捗 上振れ 10.8%
- 7988 Nifco Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜2,512｜💰25.1万円｜—｜⚠日程不明 📐進捗 上振れ 13.3%
- 9045 Keihan Holdings Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜3,196｜💰32.0万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 18.8%
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜1,012｜💰10.1万円｜—｜⚠日程不明 ⚡材料後出し
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜PASS｜890｜💰8.9万円｜momentum 逆指値891 上限899.9 SL836.6 想定損失幅6.1%。（⏸位置不適(25MA下 -1.03%／52週 16.5%)）｜⚠日程不明 📐進捗 遅れ -34.8%
  > 【業態】総合不動産大手。「プラウド」ブランドの分譲マンションと不動産投信に強み。
  > 【いま】終値3,318円・直近5日+1.34%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🟡やや割高（2.8/7） — PER8.88倍・PEG5.055・52週16.5% ／ 💰単元8.9万円
  > 【戦略】当日高値超えの逆指値891円で順張り参戦を検討。上限899.9円・SL836.6円目安
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜2,050｜💰20.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 遅れ -18.7%
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜2,560｜💰25.6万円｜—｜⚠日程不明 📐進捗 上振れ 18.6%
- 4204 Sekisui Chemical Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜2,666｜💰26.7万円｜—｜⚠日程不明 📐進捗 上振れ 18.3%
- 8252 Marui Group Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜2,843｜💰28.4万円｜—｜⚠日程不明 ⚡材料後出し 📐進捗 上振れ 11.9%
- 9031 Nishi-Nippon Railroad Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜3,065｜💰30.6万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 38.4%
- 4041 Nippon Soda Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜3,885｜💰38.9万円｜—｜⚠日程不明 📐進捗 上振れ 18.8%
- 8801 三井不動産｜granville_tenkan｜➖横ばい｜⚪妥当｜PASS｜1,550｜💰15.5万円｜momentum 逆指値1556.5 上限1572.1 SL1462.2 想定損失幅6.1%。（⏸位置不適(25MA下 -0.28%／52週 19.8%)）｜⚠日程不明 📐進捗 遅れ -16.9%
  > 【業態】総合不動産、最大手。ビル賃貸が主力。街づくり主体に分譲、ホテル、商施設。
  > 【いま】終値3,318円・直近5日+3.09%（材料未確認）
  > 【調子】➖横ばい（2/13）
  > 【水準】⚪妥当（3.0/7） — PER14.64倍・PEG27.281・52週19.8% ／ 💰単元15.5万円
  > 【戦略】当日高値超えの逆指値1556.5円で順張り参戦を検討。上限1572.1円・SL1462.2円目安
- 9404 Nippon Television Holdings, Inc.｜granville_tenkan｜🔻悪化｜⚪妥当｜PASS｜2,878｜💰28.8万円｜⛔提案なし(指名鮮度切れ 19営業日)｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
  > 【業態】読売グループの民放大手。視聴率でトップ争い。動画配信「Hulu」、フィットネスも。
  > 【いま】終値3,318円・直近5日+0.02%（材料未確認）
  > 【調子】🔻悪化（2/13）
  > 【水準】⚪妥当（3.0/7） — PER13.61倍・PEG—・52週17.4% ／ 💰単元28.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 19営業日)）
- 9007 Odakyu Electric Railway Co., Ltd.｜granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜1,773｜💰17.7万円｜—｜⚠日程不明 ⚡材料後出し
- 4528 ONO Pharmaceutical Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜2,474｜💰24.7万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 7649 Sugi Holdings Co.,Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜PASS｜1,362｜💰13.6万円｜momentum 逆指値1367 上限1380.7 SL1284 想定損失幅6.1%。（⏸位置不適(25MA下 -0.85%／52週 21.1%)）｜📋カルテ窓 01/07(残17営業日) ⚠業績基調が下向き（⚠減速）
  > 【業態】中部地盤にドラッグストア「スギ薬局」をチェーン展開。調剤薬局併設店に強み。
  > 【いま】終値3,318円・直近5日+0.33%（材料未確認）
  > 【調子】⚠減速（1/13）
  > 【水準】⚪妥当（3.0/7） — PER18.50倍・PEG6.921・52週21.1% ／ 💰単元13.6万円
  > 【戦略】当日高値超えの逆指値1367円で順張り参戦を検討。上限1380.7円・SL1284円目安
- 9025 Konoike Transport Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜2,811｜💰28.1万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 6072 ERTH Group Co.,Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜940｜💰9.4万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 9869 Kato Sangyo Co., Ltd.｜granville_tenkan｜⚠減速｜🟡やや割高｜FAIL_INSEN｜6,620｜💰66.2万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜3,030｜💰30.3万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 9605 Toei Company, Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜PASS｜6,250｜💰62.5万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 17.2%
  > 【業態】映画中位。アニメ・戦隊物などテレビ映画で首位級。海外で拡大。テレ朝日系に。
  > 【いま】終値3,318円・直近5日-0.32%（材料未確認）
  > 【調子】🔻悪化（1/13）
  > 【水準】🔴過熱（0.0/7） — PER31.00倍・PEG—・52週79.5% ／ 💰単元62.5万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 7181 JAPAN POST INSURANCE Co., Ltd.｜granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_INSEN｜1,762｜💰17.6万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 遅れ -29.9%
- 1969 Takasago Thermal Engineering Co., Ltd.｜granville_tenkan｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜4,563｜💰45.6万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 3401 Teijin Limited｜granville_tenkan｜業績データ取得不可(経常益予想非開示)｜💎割安｜FAIL_INSEN｜1,695｜💰16.9万円｜—｜⚠日程不明
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_UWAHIGE｜1,384｜💰13.8万円｜—｜⚠日程不明 📐進捗 上振れ 38.6%
- 5101 Yokohama Rubber Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜7,395｜💰74.0万円｜—｜⚠日程不明
- 2432 DeNA Co., Ltd.｜granville_tenkan｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜2,729｜💰27.3万円｜—｜⚠日程不明
- 4543 Terumo Corporation｜granville_tenkan｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜2,464｜💰24.6万円｜—｜⚠日程不明
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜2,677｜💰26.8万円｜—｜⚠日程不明
- 9344 Axis Consulting Corporation｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜1,415｜💰14.2万円｜—｜⚠日程不明 📐進捗 上振れ 37.9%
- 4611 Dai Nippon Toryo Company, Limited｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜1,788｜💰17.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 14.1%
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3,110｜💰31.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 23.9%
- 3053 Pepper Food Service Co., Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜219｜💰2.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9551 METAWATER Co.Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜3,785｜💰37.9万円｜—｜⚠日程不明 📐進捗 遅れ -71.7%
- 3864 Mitsubishi Paper Mills, Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,221｜💰12.2万円｜—｜⚠日程不明
- 7846 PILOT Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,086｜💰20.9万円｜—｜⚠日程不明 📐進捗 上振れ 16.6%
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜4,325｜💰43.2万円｜—｜⚠日程不明 📐進捗 上振れ 36.2%
- 7537 Marubun Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,035｜💰20.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 26.0%
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜2,054｜💰20.5万円｜—｜⚠日程不明
- 4919 Milbon Co., Ltd.｜granville_oshime｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜3,755｜💰37.5万円｜—｜⚠日程不明 📐進捗 上振れ 35.7%
- 7970 Shin-Etsu Polymer Co., Ltd.｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2,259｜💰22.6万円｜—｜⚠日程不明
- 4544 H.U.Group Holdings, Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜4,013｜💰40.1万円｜—｜⚠日程不明
- 456A Human Made Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜1,800｜💰18.0万円｜—｜🚨決算直前 12/11(残0営業日) ⚡材料後出し 📐進捗 上振れ 11.7%
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜344｜💰3.4万円｜—｜⚠日程不明 ⚡材料後出し
- 3547 UNISIA HOLDINGS CO.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜1,918｜💰19.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 4417 Global Security Experts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜8,500｜💰85.0万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 【業態】情報・通信業（ITコンサルティング・サイバーセキュリティ・情報セキュリティ関連）
  > 【いま】終値3,318円・直近5日+0.00%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🔴過熱（1.0/7） — PER64.01倍・PEG1.894・52週97.2% ／ 💰単元85.0万円
  > 【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 1762 Takamatsu Construction Group Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜4,420｜💰44.2万円｜—｜⚠日程不明 📐進捗 上振れ 94.5%
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜2,172｜💰21.7万円｜—｜⚠日程不明 📐進捗 上振れ 32.3%
- 7976 Mitsubishi Pencil Co., Ltd.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜3,390｜💰33.9万円｜—｜⚠日程不明 📐進捗 上振れ 20.0%
- 2326 Digital Arts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜6,250｜💰62.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 18.4%
- 3479 TKP Corporation｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜1,983｜💰19.8万円｜—
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_INSEN｜711｜💰7.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 7947 FP Corporation｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3,265｜💰32.6万円｜—｜⚠日程不明 📐進捗 上振れ 10.5%
- 4373 Simplex Holdings,Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1,271｜💰12.7万円｜—｜⚠日程不明
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜930｜💰9.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 10.6%
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜2,217｜💰22.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8153 Mos Food Services, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜4,750｜💰47.5万円｜—｜⚠日程不明
- 9470 Gakken Holdings Co., Ltd.｜granville_oshime｜✅順調｜🟢値頃｜FAIL_INSEN｜1,081｜💰10.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 436A CyberSolutions, Inc.｜granville_oshime｜✅順調｜⚪妥当｜PASS_DOJI｜1,531｜💰15.3万円｜⛔型不一致(十字線: トウバ)｜⚠日程不明
  > 【業態】法人向けクラウドメールサービス等コミュニケーションツールやサイバーセキュリティ事業を展開。
  > 【いま】終値3,318円・直近5日-10.15%・📌2027年4月期 第2四半期決算説明会 動画・書き起こし記事公開のお知らせ
  > 【調子】✅順調（4/13）
  > 【水準】⚪妥当（4.2/7） — PER20.31倍・PEG1.007・52週44.9% ／ 💰単元15.3万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 9889 JBCC Holdings Inc.｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜2,045｜💰20.4万円｜—｜⚠日程不明
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜5,770｜💰57.7万円｜—｜⚠日程不明
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜5,100｜💰51.0万円｜—｜🚨決算直前 12/11(残0営業日) ⚡材料後出し
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜3,260｜💰32.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/13(残20営業日) 📐進捗 上振れ 31.8%
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜5,790｜💰57.9万円｜—｜⚠日程不明 📐進捗 上振れ 24.4%
- 5133 Terilogy Holdings Corporation｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_INSEN｜366｜💰3.7万円｜—｜⚠日程不明
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_INSEN｜1,899｜💰19.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9824 Senshu Electric Co., Ltd.｜granville_oshime｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜6,880｜💰68.8万円｜—｜⚠日程不明
- 2004 Showa Sangyo Co., Ltd.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜4,105｜💰41.0万円｜—｜⚠日程不明
- 2664 Cawachi Limited｜granville_oshime｜🔻悪化｜🔴過熱｜FAIL_INSEN｜4,205｜💰42.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 13.0%
- 8255 Axial Retailing, Inc.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜1,459｜💰14.6万円｜—｜⚠日程不明 📐進捗 上振れ 16.7%
- 3697 SHIFT, Inc.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜1,158｜💰11.6万円｜—
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜2,242｜💰22.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4686 JUSTSYSTEMS CORPORATION｜granville_oshime｜取得不可｜⏸判定不能｜FAIL_INSEN｜4,795｜💰48.0万円｜—｜⚠日程不明
- 5027 AnyMind Group Inc.｜granville_rebound｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜588｜💰5.9万円｜—｜⚠日程不明 📐進捗 上振れ 11.2%
- 7360 ONDECK Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜851｜💰8.5万円｜—｜📋カルテ窓 01/13(残20営業日) 📐進捗 遅れ -17.6%
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜981｜💰9.8万円｜—
- 7713 Sigma Koki Co., Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2,671｜💰26.7万円｜—｜📋カルテ窓 01/12(残19営業日)
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜201｜💰2.0万円｜—｜⚠日程不明 📐進捗 遅れ -10.9%
- 3696 CERES INC.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,837｜💰18.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し 📐進捗 上振れ 22.2%
- 7609 Daitron Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜3,675｜💰36.8万円｜—｜⚠日程不明 📐進捗 上振れ 26.2%
- 8050 SEIKO GROUP CORPORATION｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜8,096｜💰81.0万円｜—｜⚠日程不明 📐進捗 上振れ 17.2%
- 150A JSH Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜683｜💰6.8万円｜—｜⚠日程不明
- 5256 Fusic Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2,659｜💰26.6万円｜—｜⚠日程不明 📐進捗 遅れ -66.0%
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜3,145｜💰31.4万円｜—｜⏰決算 12/15(残2営業日)
- 5033 Nulab Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,188｜💰11.9万円｜—｜⚠日程不明 📐進捗 遅れ -19.6%
- 9104 Mitsui O.S.K.Lines,Ltd.｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜6,628｜💰66.3万円｜—｜⚠日程不明 📐進捗 遅れ -11.1%
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜PASS｜434｜💰4.3万円｜reversal 終値指値434 SL424 想定損失幅2.3%。（✅即時可）｜📋カルテ窓 01/13(残20営業日) 📐進捗 上振れ 12.1%
  > 【業態】中古バイク買い取り最大手。専門店「バイク王」で買い取り・小売を全国展開。
  > 【いま】終値3,318円・直近5日+1.64%（材料未確認）
  > 【調子】⚡好調（7/13）
  > 【水準】🟢値頃（5.6/7） — PER8.28倍・PEG0.214・52週58.5% ／ 💰単元4.3万円
  > 【戦略】当日終値434円の指値で反転を取りにいく。SL424円（直近5日安値）
- 4937 Waqoo Inc.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜1,970｜💰19.7万円｜—｜⚠日程不明
- 428A Cypress Holdings Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,397｜💰14.0万円｜—｜📋カルテ窓 01/07(残17営業日)
- 6184 Kamakura Shinsho, Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜537｜💰5.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📉決算反応日 12/11
- 7083 AHC Group Inc｜granville_rebound｜⚡好調｜💎割安｜PASS_DOJI｜996｜💰10.0万円｜⛔型不一致(十字線: トウバ)｜📐進捗 遅れ -19.7%
  > 【業態】障害者向け福祉事業、就労支援やデイサービス介護事業。居酒屋店も展開。
  > 【いま】終値3,318円・直近5日-5.95%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】💎割安（7.0/7） — PER21.89倍・PEG0.732・52週31.5% ／ 💰単元10.0万円
  > 【戦略】発注対象外（⛔型不一致(十字線: トウバ)）
- 4040 NANKAI CHEMICAL COMPANY LIMITED｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜3,595｜💰36.0万円｜—｜⚠日程不明 📐進捗 上振れ 20.1%
- 3763 Pro-Ship Incorporated｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,740｜💰17.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 19.9%
- 6638 Mimaki Engineering Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,957｜💰19.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 20.3%
- 7213 LECIP Holdings Corporation｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜593｜💰5.9万円｜—｜⚠日程不明
- 4667 Aisan Technology Co.,Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_INSEN｜651｜💰6.5万円｜—｜⚠日程不明 📐進捗 遅れ -93.8%
- 6904 Harada Industry Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜600｜💰6.0万円｜—｜⚠日程不明 📐進捗 上振れ 51.4%
- 4052 Ficha Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_INSEN｜536｜💰5.4万円｜—｜⚠日程不明 📐進捗 上振れ 32.0%
- 4840 TriIs Incorporated｜granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜753｜💰7.5万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 4418 Japan Data Science Consortium Co Ltd.｜granville_rebound｜⚠減速｜⚪妥当｜FAIL_INSEN｜1,007｜💰10.1万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 74.9%
- 4396 System Support Holdings Inc.｜granville_rebound｜✅順調｜⚪妥当｜FAIL_INSEN｜1,351｜💰13.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -47.2%
- 5599 S&J Corporation｜granville_rebound｜✅順調｜🔴過熱｜PASS｜1,607｜💰16.1万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明 📐進捗 遅れ -20.2%
  > 【業態】サイバーセキュリティ対策専業。企業中心に監視・受託・コンサルティングサービスを手掛ける。
  > 【いま】終値3,318円・直近5日+5.24%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】🔴過熱（1.0/7） — PER22.10倍・PEG2.726・52週42.4% ／ 💰単元16.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 4849 en Inc.｜granville_rebound｜⚠減速｜⏸判定不能（時価総額不整合）｜FAIL_INSEN｜1,594｜💰0.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 99.1%
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜1,270｜💰12.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 3909 Showcase, Inc. (Japan)｜granville_rebound｜🔻悪化｜⚪妥当｜PASS_DOJI｜408｜💰4.1万円｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 遅れ -96.0%
  > 【業態】Webサイト最適化・DXクラウドサービス。広告・メディア事業も。リユース事業売却。AIFC傘下。
  > 【いま】終値3,318円・直近5日-17.74%（材料未確認）
  > 【調子】🔻悪化（2/13） — 赤字・上限適用
  > 【水準】⚪妥当（4.0/7） — PER31.88倍・PEG1.275・52週22.6% ／ 💰単元4.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 4884 Kringle Pharma, Inc.｜granville_rebound｜⚠減速｜🔴過熱｜FAIL_INSEN｜632｜💰6.3万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 3858 Ubiquitous AI Corporation｜granville_rebound｜⚠減速｜🟢値頃｜FAIL_INSEN｜619｜💰6.2万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） ⚠バリュートラップ疑い
- 3845 I-Freek Mobile Inc.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜270｜💰2.7万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 遅れ -10.6%
- 3565 Ascentech KK｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜423｜💰4.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⏰決算 12/15(残2営業日) ⚠業績基調が下向き（🔻悪化）
- 4240 Cluster Technology Co., Ltd.｜granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜457｜💰4.6万円｜—｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可｜💎割安｜FAIL_INSEN｜268｜💰2.7万円｜—｜⚠日程不明
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算)｜🟢値頃｜FAIL_INSEN｜1,000｜💰10.0万円｜—｜⚠日程不明 ⚡材料後出し
## 変化点銘柄
- 5803 Fujikura Ltd.｜changepoint🔔｜🚀確変｜💎割安｜FAIL_UWAHIGE｜2,287｜💰22.9万円｜—｜⚠日程不明 📐進捗 上振れ 30.1% 🔒実弾封印中(PL3紙ログ収集中)
- 265A Hmcomm Inc.｜changepoint🔔🔔｜🚀確変｜🟢値頃｜FAIL_INSEN｜529｜💰5.3万円｜—｜⚠日程不明 📐進捗 上振れ 13.2% 🔒実弾封印中(PL3紙ログ収集中)
- 7695 Reform Technology, Inc.｜changepoint🔔｜🚀確変｜⚪妥当｜FAIL_INSEN｜843｜💰8.4万円｜—｜⚠日程不明 📐進捗 上振れ 11.2% 🔒実弾封印中(PL3紙ログ収集中)
- 6866 Hioki E.E. Corporation｜changepoint｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜8,370｜💰83.7万円｜—｜⚠日程不明 📐進捗 上振れ 10.5% 🔒実弾封印中(PL3紙ログ収集中)
- 7318 Serendip Holdings Co.,Ltd.｜changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜870｜💰8.7万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4368 Fuso Chemical Co.,Ltd.｜changepoint🔔｜🔥絶好調｜💎割安｜PASS｜2,755｜💰27.6万円｜changepoint 終値指値2755 SL2679 想定損失幅2.8%。（✅即時可）｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
  > 【業態】果実酸類大手。リンゴ酸で世界高シェア。電子材料ではウエハ研磨剤原料に強み。
  > 【いま】終値3,318円・直近5日-4.41%（材料未確認）
  > 【調子】🔥絶好調（9/13）
  > 【水準】💎割安（6.0/7） — PER13.31倍・PEG0.306・52週23.7% ／ 💰単元27.6万円
  > 【戦略】発火日終値2755円の指値。追撃禁止・SL2679円。🔒実弾封印中（PL3紙ログ収集中）
- 6136 OSG CORP｜changepoint🔔｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜3,227｜💰32.3万円｜—｜📋カルテ窓 01/13(残20営業日) 🔒実弾封印中(PL3紙ログ収集中)
- 8084 Ryoden Corporation｜changepoint🔔｜🔥絶好調｜💎割安｜FAIL_INSEN｜2,216｜💰22.2万円｜—｜⚠日程不明 📐進捗 上振れ 34.7% 🔒実弾封印中(PL3紙ログ収集中)
- 9218 メンタルヘルステクノロジーズ｜changepoint🔔｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜751｜💰7.5万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 5590 NETSTARS Co.,Ltd.｜changepoint🔔｜⚡好調｜💎割安｜FAIL_INSEN｜623｜💰6.2万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 593A Tier IV, Inc.｜changepoint🔔🔔｜⚡好調｜⚪妥当｜FAIL_INSEN｜1,625｜💰16.2万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚡材料後出し 🔒実弾封印中(PL3紙ログ収集中)
- 6597 HPC SYSTEMS Inc.｜changepoint｜⚡好調｜💎割安｜FAIL_INSEN｜2,479｜💰24.8万円｜—｜⚠日程不明 📐進捗 遅れ -20.2% 🔒実弾封印中(PL3紙ログ収集中)
- 6284 日精エー・エス・ビー機械｜changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜8,180｜💰81.8万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4071 Plus Alpha Consulting Co.,Ltd.｜changepoint🔔｜✅順調｜⚪妥当｜FAIL_INSEN｜1,871｜💰18.7万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4493 Cyber Security Cloud, Inc.｜changepoint｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜1,960｜💰19.6万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 3993 PKSHA Technology Inc.｜changepoint🔔｜取得不可｜🟢値頃｜FAIL_INSEN｜2,729｜💰27.3万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
- 4375 Safie Inc.｜changepoint🔔｜取得不可｜🟢値頃｜FAIL_INSEN｜649｜💰6.5万円｜—｜⚠日程不明 🔒実弾封印中(PL3紙ログ収集中)
## 🤖AI特需銘柄（スキャン由来 ai/sr/dm/an）
- 4063 信越化学工業｜ai_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜5,466｜💰54.7万円｜—｜⚠日程不明 🤖AI特需
- 6505 東洋電機製造｜ai_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜3,050｜💰30.5万円｜—｜📋カルテ窓 01/13(残20営業日) 🤖AI特需 📡エネマネ・計量/下流 🤖AI特需
- 6367 ダイキン工業｜ai_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜23,295｜💰232.9万円｜—｜⚠日程不明 🤖AI特需 🧭SR
- 6834 精工技研｜ai_reversal｜🚀確変｜💎割安｜FAIL_UWAHIGE｜4,030｜💰40.3万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 24.0% 🤖AI特需
- 4062 イビデン｜ai_reversal｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜5,379｜💰53.8万円｜—｜⚠日程不明 📐進捗 遅れ -20.5% 🤖AI特需 🧭SR 🧬アンソロ
- 6857 アドバンテスト｜ai_reversal｜🚀確変｜🟢値頃｜PASS_DOJI｜25,500｜💰255.0万円｜⛔提案なし(材料後出し)｜⚠日程不明 ⚡材料後出し 🤖AI特需 🧭SR 🧬アンソロ
  > 【業態】半導体試験装置で世界大手。DRAM用トップ。テストシステム、電子ビーム技術に強み。
  > 【いま】終値3,318円・直近5日-8.77%・📌Corporate Governance Report
  > 【調子】🚀確変（11/13） — 税引前代替
  > 【水準】🟢値頃（5.0/7） — PER24.83倍・PEG0.254・52週29.9% ／ 💰単元255.0万円
  > 【戦略】発注対象外（⛔提案なし(材料後出し)）
- 7433 伯東｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,520｜💰15.2万円｜—｜⚠日程不明 🤖AI特需
- 8035 東京エレクトロン｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜7,692｜💰76.9万円｜—｜⚠日程不明 🤖AI特需
- 6613 QDレーザ｜ai_reversal｜🔥絶好調｜🔴過熱｜FAIL_UWAHIGE｜1,521｜💰15.2万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 11.8% 🤖AI特需 織り込み済みの可能性（押し目待ち推奨圏）
- 4182 三菱ガス化学｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜3,006｜💰30.1万円｜—｜⚠日程不明 🤖AI特需
- 6779 日本電波工業｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,677｜💰16.8万円｜—｜⚠日程不明 🤖AI特需
- 6762 TDK｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2,368｜💰23.7万円｜—｜⚠日程不明 🤖AI特需 🧭SR
- 6981 村田製作所｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜5,103｜💰51.0万円｜—｜⚠日程不明 🤖AI特需 🧭SR
- 7735 SCREENホールディングス｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜7,073｜💰70.7万円｜—｜⚠日程不明 📐進捗 遅れ -10.4% 🤖AI特需
- 6227 AIメカテック｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜3,765｜💰37.6万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 🤖AI特需
- 6752 パナソニックHD｜ai_reversal｜⚡好調｜💎割安｜PASS｜2,912｜💰29.1万円｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明 🤖AI特需 🧬アンソロ
  > 【業態】総合家電大手。AV、白モノ家電が軸。電池、照明、デバイス、住設も。車機器売却。
  > 【いま】終値3,318円・直近5日-8.09%（材料未確認）
  > 【調子】⚡好調（7/13） — 税引前代替
  > 【水準】💎割安（6.0/7） — PER12.59倍・PEG0.073・52週32.0% ／ 💰単元29.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 8159 Tachibana Eletech Co., Ltd.｜ai_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜4,320｜💰43.2万円｜—｜⚠日程不明 📐進捗 上振れ 33.1% 🤖AI特需
- 6758 ソニーグループ｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜4,091｜💰40.9万円｜—｜⚠日程不明 🤖AI特需
- 6971 京セラ｜ai_reversal｜⚡好調｜⚪妥当｜PASS｜2,810｜💰28.1万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 📐進捗 遅れ -13.6% 🤖AI特需
  > 【業態】電子部品大手。セラミック関連に強み。素材、デバイス、情報通信機器など多角化。
  > 【いま】終値3,318円・直近5日-3.65%（材料未確認）
  > 【調子】⚡好調（6/13） — 税引前代替
  > 【水準】⚪妥当（4.0/7） — PER22.20倍・PEG1.210・52週35.4% ／ 💰単元28.1万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 5208 有沢製作所｜ai_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜2,144｜💰21.4万円｜—｜⚠日程不明 📐進捗 上振れ 23.9% 🤖AI特需
- 6643 戸上電機製作所｜ai_reversal｜✅順調｜⚪妥当｜PASS｜4,980｜💰49.8万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 📐進捗 上振れ 23.6% 🤖AI特需
  > 【業態】高圧電力配電制御システム。電力向け依存度大。中国生産拡大。
  > 【いま】終値3,318円・直近5日+2.57%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（4.0/7） — PER8.10倍・PEG26.924・52週28.8% ／ 💰単元49.8万円
  > 【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 6501 日立製作所｜ai_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜5,306｜💰53.1万円｜—｜⚠日程不明 🤖AI特需
- 2802 味の素｜ai_reversal｜➖横ばい｜⚪妥当｜FAIL_INSEN｜4,154｜💰41.5万円｜—｜⚠日程不明 🤖AI特需 🧭SR 🏠内需
- 1982 日比谷総合設備｜ai_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜3,265｜💰32.6万円｜—｜⚠日程不明 📐進捗 上振れ 14.1% 🤖AI特需
- 9432 NTT｜ai_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜176｜💰1.8万円｜—｜⚠日程不明 📐進捗 遅れ -10.3% 🤖AI特需
- 6146 ディスコ｜ai_reversal｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜43,310｜💰433.1万円｜—｜⚠日程不明 🤖AI特需
- 6723 ルネサスエレクトロニクス｜ai_reversal｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜2,639｜💰26.4万円｜—｜⚠日程不明 🤖AI特需
- 9984 ソフトバンクグループ｜ai_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜PASS｜3,318｜💰33.2万円｜reversal 終値指値3318 SL2981.5 想定損失幅10.1%。（✅即時可）｜⚠日程不明 🤖AI特需 ⚠1単元でリスク枠超過（33,650円）
  > 【業態】投資持ち株会社。傘下に投資のビジョンファンド、通信、英半導体設計アーム。
  > 【いま】終値3,318円・直近5日+4.70%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 【水準】⏸判定不能（—/7） — PER—倍・PEG—・52週10.4% ／ 💰単元33.2万円
  > 【戦略】当日終値3318円の指値で反転を取りにいく。SL2981.5円（直近5日安値）／⚠1単元リスク33,650円（枠超過）
- 3407 旭化成｜sr_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,533｜💰15.3万円｜—｜⚠日程不明 📐進捗 上振れ 15.2% 🧭SR
- 4307 野村総合研究所｜sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜7,191｜💰71.9万円｜—｜⚠日程不明 📐進捗 遅れ -31.2% 🧬アンソロ 🧭SR
- 4502 武田薬品工業｜sr_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜7,102｜💰71.0万円｜—｜⚠日程不明 🧭SR
- 7832 バンダイナムコホールディングス｜sr_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜7,088｜💰70.9万円｜—｜⚠日程不明 🧭SR
- 4452 花王｜sr_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜4,151｜💰41.5万円｜—｜⚠日程不明 ⚡材料後出し 📐進捗 上振れ 10.7% 🏠内需 🧭SR
- 4684 オービック｜sr_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜6,662｜💰66.6万円｜—｜⚠日程不明 🧭SR
- 4568 第一三共｜sr_momentum｜✅順調｜⚪妥当｜FAIL_INSEN｜2,920｜💰29.2万円｜—｜⚠日程不明 📐進捗 遅れ -18.0% 🧭SR
- 9983 ファーストリテイリング｜sr_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜75,270｜💰752.7万円｜—｜🏠内需 🧭SR
- 9201 日本航空｜sr_momentum｜🔻悪化｜🔴過熱｜PASS｜3,569｜💰35.7万円｜momentum 逆指値3579 上限3614.8 SL3359.6 想定損失幅6.1%。（✅即時可）｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 🧭SR
  > 【業態】国際線、国内線2位。傘下にLCCジップエア、豪・中国系格安航空。マイレージ事業も。
  > 【いま】終値3,318円・直近5日+1.25%（材料未確認）
  > 【調子】🔻悪化（2/13） — 税引前代替
  > 【水準】🔴過熱（0.0/7） — PER13.95倍・PEG—・52週94.0% ／ 💰単元35.7万円
  > 【戦略】当日高値超えの逆指値3579円で順張り参戦を検討。上限3614.8円・SL3359.6円目安
- 9843 ニトリホールディングス｜sr_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜3,502｜💰35.0万円｜—｜⚠日程不明 🧭SR 🏠内需
- 8309 三井住友トラストグループ｜sr_momentum｜取得不可｜⚪妥当｜FAIL_INSEN｜1,622｜💰16.2万円｜—｜⚠日程不明 🧭SR
- 8766 東京海上ホールディングス｜sr_momentum｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜584｜💰5.8万円｜—｜⚠日程不明 🧭SR
- 4716 日本オラクル｜sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜10,070｜💰100.7万円｜—｜⚠日程不明 🧭SR
- 5401 日本製鉄｜sr_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜670｜💰6.7万円｜—｜⚠日程不明 🧭SR
- 6963 ローム｜sr_reversal｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜2,927｜💰29.3万円｜—｜⚠日程不明 📐進捗 遅れ -54.3% 🧭SR
- 7267 本田技研工業｜sr_reversal｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜1,800｜💰18.0万円｜—｜⚠日程不明 🧭SR
- 4005 住友化学｜sr_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜448｜💰4.5万円｜—｜⚠日程不明 🧭SR
- 5367 Nikkato Corporation｜sr_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜969｜💰9.7万円｜—｜⚠日程不明 📐進捗 上振れ 52.0% 🧭SR
- 4661 オリエンタルランド｜sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜3,653｜💰36.5万円｜—｜⚠日程不明 📐進捗 上振れ 18.5% 🏠内需 🧭SR
- 7203 トヨタ自動車｜sr_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜3,365｜💰33.6万円｜—｜⚠日程不明 📐進捗 上振れ 31.8% 🧭SR
- 9020 東日本旅客鉄道｜sr_reversal｜✅順調｜🔴過熱｜PASS｜4,026｜💰40.3万円｜reversal 終値指値4026 SL3868 想定損失幅3.9%。（✅即時可）｜⚠日程不明 🏠内需 🧭SR
  > 【業態】国内最大の鉄道会社。駅ナカ物販事業や不動産賃貸が成長。「Suica」注力。
  > 【いま】終値3,318円・直近5日+1.13%（材料未確認）
  > 【調子】✅順調（4/13）
  > 【水準】🔴過熱（1.0/7） — PER17.15倍・PEG2.288・52週80.9% ／ 💰単元40.3万円
  > 【戦略】当日終値4026円の指値で反転を取りにいく。SL3868円（直近5日安値）
- 1605 INPEX｜sr_reversal｜⚠減速｜🟢値頃｜FAIL_INSEN｜3,364｜💰33.6万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 🧭SR ⚠バリュートラップ疑い
- 8795 T&Dホールディングス｜sr_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜4,648｜💰46.5万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 23.8% 🧭SR
- 9202 ANAホールディングス｜sr_reversal｜🔻悪化｜🔴過熱｜PASS｜3,399｜💰34.0万円｜reversal 終値指値3399 SL3197 想定損失幅5.9%。（✅即時可）｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） 📐進捗 上振れ 26.0% 🧭SR ℹ相対強い RS20 6.4pt
  > 【業態】国内線、国際線で首位。アジア近距離路線に強み。傘下にピーチ、ウイングス。
  > 【いま】終値3,318円・直近5日+4.52%（材料未確認）
  > 【調子】🔻悪化（3/13）
  > 【水準】🔴過熱（0.0/7） — PER14.72倍・PEG—・52週94.1% ／ 💰単元34.0万円
  > 【戦略】当日終値3399円の指値で反転を取りにいく。SL3197円（直近5日安値）
- 2914 日本たばこ産業｜sr_reversal｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜6,085｜💰60.9万円｜—｜⚠日程不明 🧭SR 🏠内需
- 4478 freee K.K.｜sr_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜2,700｜💰27.0万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 🧭SR
- 4689 LINEヤフー｜sr_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜513｜💰5.1万円｜—｜⚠日程不明 🧭SR
- 4911 資生堂｜dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜4,223｜💰42.2万円｜—｜⚠日程不明 🏠内需
- 7550 ゼンショーホールディングス｜dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜12,370｜💰123.7万円｜—｜⚠日程不明 🏠内需
- 4680 ラウンドワン｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜1,516｜💰15.2万円｜—｜⚠日程不明 🏠内需
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜3,617｜💰36.2万円｜—｜⚠日程不明 🏠内需
- 9861 吉野家ホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜4,960｜💰49.6万円｜—｜⚠日程不明 🏠内需
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜1,754｜💰17.5万円｜—｜⚠日程不明 📐進捗 上振れ 60.4% 🏠内需
- 3028 アルペン｜dm_momentum｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜2,690｜💰26.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 🏠内需
- 9143 SG Holdings Co., Ltd.｜dm_momentum｜⚡好調｜🟡やや割高｜FAIL_INSEN｜1,654｜💰16.5万円｜—｜⚠日程不明 🏠内需
- 2809 キユーピー｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜4,830｜💰48.3万円｜—｜🏠内需
- 1878 Daito Trust Construction Co., Ltd.｜dm_momentum｜✅順調｜⚪妥当｜FAIL_INSEN｜3,322｜💰33.2万円｜—｜⚠日程不明 🏠内需
- 3092 ZOZO｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜1,181｜💰11.8万円｜—｜⚠日程不明 🏠内需
- 3087 ドトール・日レスホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜4,155｜💰41.5万円｜—｜📐進捗 上振れ 20.6% 🏠内需
- 2801 キッコーマン｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜1,764｜💰17.6万円｜—｜⚠日程不明 📐進捗 上振れ 14.0% 🏠内需
- 2229 カルビー｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜3,415｜💰34.1万円｜—｜⚠日程不明 🏠内需
- 2269 明治ホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜4,803｜💰48.0万円｜—｜⚠日程不明 🏠内需
- 2587 サントリー食品インターナショナル｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜5,233｜💰52.3万円｜—｜⚠日程不明 🏠内需 🏠内需 🥫食品・日用品
- 2670 エービーシー・マート｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜3,301｜💰33.0万円｜—｜📋カルテ窓 01/06(残16営業日) 🏠内需
- 2702 日本マクドナルドホールディングス｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜9,801｜💰98.0万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚠業績基調が下向き（⚠減速） 🏠内需
- 9616 共立メンテナンス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜4,292｜💰42.9万円｜—｜⚠日程不明 🏠内需
- 9531 東京ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜7,068｜💰70.7万円｜—｜⚠日程不明 🏠内需
- 9532 大阪ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜6,042｜💰60.4万円｜—｜⚠日程不明 🏠内需
- 2810 ハウス食品グループ本社｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4,659｜💰46.6万円｜—｜⚠日程不明 🏠内需
- 2875 東洋水産｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜11,685｜💰116.8万円｜—｜⚠日程不明 📐進捗 上振れ 15.8% 🏠内需
- 7630 壱番屋｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜1,239｜💰12.4万円｜—｜📋カルテ窓 12/25(残10営業日) 🏠内需
- 4912 ライオン｜dm_momentum｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜2,398｜💰24.0万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 🏠内需
- 8276 平和堂｜dm_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜2,616｜💰26.2万円｜—｜⚠業績基調が下向き（⚠減速） 📐進捗 遅れ -18.3% 🏠内需
- 9948 アークス｜dm_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜3,650｜💰36.5万円｜—｜📋カルテ窓 01/07(残17営業日) ⚠業績基調が下向き（⚠減速） 🏠内需
- 9042 Hankyu Hanshin Holdings, Inc.｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜5,016｜💰50.2万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 🏠内需
- 9602 東宝｜dm_momentum｜⚠減速｜🔴過熱｜PASS｜1,885｜💰18.9万円｜momentum 逆指値1896 上限1915 SL1781.3 想定損失幅6.0%。（✅即時可）｜⚠業績基調が下向き（⚠減速） 📐進捗 遅れ -18.8% 🏠内需
  > 【業態】阪急系の邦画配給最大手。テレビ放送・動画配信に強み。不動産賃貸高収益。
  > 【いま】終値3,318円・直近5日-1.82%（材料未確認）
  > 【調子】⚠減速（0/13） — 減収
  > 【水準】🔴過熱（0.0/7） — PER32.67倍・PEG—・52週92.1% ／ 💰単元18.9万円
  > 【戦略】当日高値超えの逆指値1896円で順張り参戦を検討。上限1915円・SL1781.3円目安
- 3391 Tsuruha Holdings Inc.｜dm_reversal｜🔥絶好調｜⚪妥当｜PASS｜2,520｜💰25.2万円｜reversal 終値指値2520 SL2380 想定損失幅5.6%。（✅即時可）｜📋カルテ窓 01/08(残18営業日) 🏠内需 ℹ相対強い RS20 5.1pt
  > 【業態】ドラッグストア大手。25年12月ウエルシアHDと経営統合。イオンが子会社化へ。
  > 【いま】終値3,318円・直近5日+0.96%（材料未確認）
  > 【調子】🔥絶好調（10/13）
  > 【水準】⚪妥当（4.0/7） — PER27.54倍・PEG0.496・52週57.2% ／ 💰単元25.2万円
  > 【戦略】当日終値2520円の指値で反転を取りにいく。SL2380円（直近5日安値）
- 7419 Nojima Co.,Ltd.｜dm_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,299｜💰13.0万円｜—｜⚠日程不明 📐進捗 上振れ 31.8% 🏠内需
- 2730 Edion Corporation｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜2,537｜💰25.4万円｜—｜⚠日程不明 📐進捗 上振れ 15.4% 🏠内需
- 3397 トリドールホールディングス｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜4,992｜💰49.9万円｜—｜⚠日程不明 📐進捗 遅れ -38.3% 🏠内需
- 7581 サイゼリヤ｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜8,090｜💰80.9万円｜—｜📋カルテ窓 01/13(残20営業日) 🏠内需
- 3003 ヒューリック｜dm_reversal｜⚡好調｜⚪妥当｜PASS｜1,950｜💰19.5万円｜reversal 終値指値1949.5 SL1905 想定損失幅2.3%。（✅即時可）｜⚠日程不明 🏠内需
  > 【業態】不動産投資会社。都区内に好物件所有、物件多角化へ。私募ファンドも運用。
  > 【いま】終値3,318円・直近5日+0.54%（材料未確認）
  > 【調子】⚡好調（6/13）
  > 【水準】⚪妥当（4.0/7） — PER11.75倍・PEG1.190・52週69.5% ／ 💰単元19.5万円
  > 【戦略】当日終値1949.5円の指値で反転を取りにいく。SL1905円（直近5日安値）
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜2,341｜💰23.4万円｜—｜⚠日程不明 🏠内需
- 4927 ポーラ・オルビスホールディングス｜dm_reversal｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜1,442｜💰14.4万円｜—｜⚠日程不明 📐進捗 上振れ 24.9% 🏠内需
- 8113 ユニ・チャーム｜dm_reversal｜✅順調｜🔴過熱｜PASS｜1,078｜💰10.8万円｜reversal 終値指値1077.5 SL1058.5 想定損失幅1.8%。（✅即時可）｜⚠日程不明 🏠内需
  > 【業態】衛生用品大手。生理用品、紙おむつで首位。ペットケア用品も。アジアに強み。
  > 【いま】終値3,318円・直近5日-1.10%（材料未確認）
  > 【調子】✅順調（4/13） — 税引前代替
  > 【水準】🔴過熱（1.0/7） — PER26.47倍・PEG3.439・52週68.4% ／ 💰単元10.8万円
  > 【戦略】当日終値1077.5円の指値で反転を取りにいく。SL1058.5円（直近5日安値）
- 9887 松屋フーズホールディングス｜dm_reversal｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜5,300｜💰53.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚠業績基調が下向き（🔻悪化） 🏠内需
- 3050 DCMホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜1,617｜💰16.2万円｜—｜📋カルテ窓 01/08(残18営業日) 🏠内需
- 2695 くら寿司｜dm_reversal｜🔻悪化｜🔴過熱｜FAIL_INSEN｜1,596｜💰16.0万円｜—｜📉決算反応日 12/11 ⚠業績基調が下向き（🔻悪化） 🏠内需
- 3099 三越伊勢丹ホールディングス｜dm_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜1,774｜💰17.7万円｜—｜⚠日程不明 📐進捗 上振れ 12.6% 🏠内需
- 9021 西日本旅客鉄道｜dm_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜3,252｜💰32.5万円｜—｜⚠日程不明 🏠内需
- 9022 東海旅客鉄道｜dm_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜4,380｜💰43.8万円｜—｜⚠日程不明 📐進捗 上振れ 12.3% 🏠内需
- 7516 コーナン商事｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4,870｜💰48.7万円｜—｜📋カルテ窓 01/12(残19営業日) 📐進捗 上振れ 18.4% 🏠内需
- 2002 日清製粉グループ本社｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜2,428｜💰24.3万円｜—｜⚠日程不明 🏠内需
- 3088 マツキヨココカラ＆カンパニー｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜2,874｜💰28.7万円｜—｜⚠日程不明 🏠内需
- 8218 コメリ｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜4,045｜💰40.5万円｜—｜⚠日程不明 🏠内需
- 3048 Bic Camera Inc.｜dm_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜1,726｜💰17.3万円｜—｜📋カルテ窓 01/13(残20営業日) ⚠業績基調が下向き（⚠減速） 🏠内需
- 9936 Ohsho Food Service Corp.｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜2,913｜💰29.1万円｜—｜⚠日程不明 ⚡材料後出し ⚠業績基調が下向き（⚠減速） 📐進捗 遅れ -29.0% 🏠内需
- 2267 Yakult Honsha Co., Ltd.｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜2,850｜💰28.5万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 🏠内需
- 3086 J.フロント リテイリング｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜3,061｜💰30.6万円｜—｜📋カルテ窓 12/25(残10営業日) ⚠業績基調が下向き（⚠減速） 🏠内需
- 8194 ライフコーポレーション｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜2,755｜💰27.6万円｜—｜📋カルテ窓 01/12(残19営業日) ⚠業績基調が下向き（⚠減速） 🏠内需
- 4704 トレンドマイクロ｜an_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜7,755｜💰77.5万円｜—｜⚠日程不明 📐進捗 上振れ 12.0% 🧬アンソロ
- 408A iシェアーズ AI グローバル・イノベーション アクティブ ETF（ベストAI）｜an_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜219｜💰0.2万円｜—｜⚠日程不明 🧬アンソロ
## 📡常駐観測（SR ユニバース）
- 5020 ENEOSホールディングス｜sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜1,163｜💰11.6万円｜—｜⚠日程不明 📐進捗 上振れ 65.3%
- 5802 住友電気工業｜sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜1,423｜💰14.2万円｜—｜⚠日程不明 📐進捗 上振れ 19.3%
- 6594 ニデック｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜1,725｜💰17.2万円｜—｜⚠日程不明 ⚡材料後出し
- 7013 IHI｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜2,668｜💰26.7万円｜—｜⚠日程不明 📐進捗 上振れ 10.8%
- 7201 日産自動車｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜237｜💰2.4万円｜—｜⚠日程不明
- 7011 三菱重工業｜sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3,017｜💰30.2万円｜—｜⚠日程不明 📐進捗 上振れ 11.2%
- 8830 住友不動産｜sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜3,537｜💰35.4万円｜—｜⚠日程不明
- 1801 大成建設｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜11,435｜💰114.3万円｜—｜⚠日程不明 📐進捗 上振れ 22.2%
- 8267 イオン｜sr_universe｜⚡好調｜⚪妥当｜PASS｜1,145｜💰11.4万円｜📡常駐観測（提案なし）｜⚠日程不明 📐進捗 遅れ -10.8%
  > 【業態】総合小売大手。国内流通で首位。総合、食品スーパーが核、傘下に不動産・金融。
  > 【いま】終値3,318円・直近5日-2.14%（材料未確認）
  > 【調子】⚡好調（5/13）
  > 【水準】⚪妥当（3.0/7） — PER43.37倍・PEG2.244・52週3.1% ／ 💰単元11.4万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 5713 住友金属鉱山｜sr_universe｜⚡好調｜🟡やや割高｜FAIL_INSEN｜6,039｜💰60.4万円｜—｜⚠日程不明
- 9603 エイチ・アイ・エス｜sr_universe｜✅順調｜💎割安｜FAIL_INSEN｜997｜💰10.0万円｜—｜🚨決算直前 12/11(残0営業日) ⚡材料後出し
- 6301 小松製作所｜sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜5,848｜💰58.5万円｜—｜⚠日程不明
- 7012 川崎重工業｜sr_universe｜✅順調｜💎割安｜FAIL_UWAHIGE｜1,804｜💰18.0万円｜—｜⚠日程不明 📐進捗 上振れ 52.4%
- 6920 レーザーテック｜sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜36,360｜💰363.6万円｜—｜⚠日程不明 📐進捗 遅れ -21.7%
- 8802 三菱地所｜sr_universe｜✅順調｜⚪妥当｜PASS｜4,017｜💰40.2万円｜📡常駐観測（提案なし）｜⚠日程不明 📐進捗 上振れ 69.2%
  > 【業態】総合不動産の双璧で三菱グループ中核。丸の内・大手町で再開発やリノベ展開。
  > 【いま】終値3,318円・直近5日+0.85%（材料未確認）
  > 【調子】✅順調（3/13）
  > 【水準】⚪妥当（3.0/7） — PER19.57倍・PEG1.674・52週30.8% ／ 💰単元40.2万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 3382 セブン&アイ・ホールディングス｜sr_universe｜⚠減速｜🔴過熱｜FAIL_INSEN｜2,202｜💰22.0万円｜—｜📋カルテ窓 01/07(残17営業日) ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 21.4%
- 3289 東急不動産ホールディングス｜sr_universe｜➖横ばい｜💎割安｜PASS｜1,185｜💰11.8万円｜📡常駐観測（提案なし）｜⚠日程不明 📐進捗 遅れ -14.4%
  > 【業態】総合不動産大手。首都圏で住宅事業。商業ビルが収益源。リゾート開発、再エネ等。
  > 【いま】終値3,318円・直近5日+1.76%（材料未確認）
  > 【調子】➖横ばい（2/13）
  > 【水準】💎割安（6.0/7） — PER8.46倍・PEG0.948・52週6.6% ／ 💰単元11.8万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 1812 鹿島建設｜sr_universe｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜4,794｜💰47.9万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 25.0%
- 8951 日本ビルファンド投資法人｜sr_universe｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜118,500｜💰11.8万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 8952 ジャパンリアルエステイト投資法人｜sr_universe｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜106,000｜💰10.6万円｜—｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
- 8031 三井物産｜sr_universe｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜4,548｜💰45.5万円｜—｜⚠日程不明
- 8316 三井住友フィナンシャルグループ｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜2,920｜💰29.2万円｜—｜⚠日程不明
- 8591 オリックス｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜5,189｜💰51.9万円｜—｜⚠日程不明
- 7182 ゆうちょ銀行｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜2,790｜💰27.9万円｜—｜⚠日程不明
- 9433 KDDI｜sr_universe｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜2,862｜💰28.6万円｜—｜⚠日程不明 ⚡材料後出し
- 8306 三菱UFJフィナンシャル・グループ｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜3,059｜💰30.6万円｜—｜⚠日程不明
- 8411 みずほフィナンシャルグループ｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜7,347｜💰73.5万円｜—｜⚠日程不明
- 4519 中外製薬｜sr_universe｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜7,214｜💰72.1万円｜—｜⚠日程不明
- 7741 HOYA｜sr_universe｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜PASS｜24,625｜💰246.2万円｜📡常駐観測（提案なし）｜⚠日程不明
  > 【業態】眼鏡レンズと半導体用マスク基板が主力。HDD基板や医療関連、内視鏡に注力。
  > 【いま】終値3,318円・直近5日-3.49%（材料未確認）
  > 【調子】業績データ取得不可(経常益予想非開示)（—/13） — 税引前代替
  > 【水準】⚪妥当（3.0/7） — PER—倍・PEG—・52週34.6% ／ 💰単元246.2万円
  > 【戦略】発注対象外（📡常駐観測（提案なし））
- 8058 三菱商事｜sr_universe｜業績データ取得不可(売上予想非開示)｜🔴過熱｜FAIL_INSEN｜5,149｜💰51.5万円｜—｜⚠日程不明
- 8601 大和証券グループ本社｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜1,630｜💰16.3万円｜—｜⚠日程不明
- 8604 野村ホールディングス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜1,353｜💰13.5万円｜—｜⚠日程不明
- 9501 東京電力ホールディングス｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜409｜💰4.1万円｜—｜⚠日程不明
## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 6264 Marumae Co., Ltd.｜FAIL_UWAHIGE｜12-11 17:59 📌 コーポレート・ガバナンスに関する報告書 2026/12/11
- 3915 TerraSky Co., Ltd.｜FAIL_UWAHIGE｜12-11 15:30 📌 Beyont Lists on the Tokyo Stock Exchange Growth Market（他1件）
- 6080 M&A Capital Partners Co. Ltd.｜FAIL_INSEN｜12-11 15:30 📌 Notice Regarding the Finalization of Details of the Issuance of Share Acquisition Rights (Paid Stock Options)（他1件）
- 4755 Rakuten Group, Inc.｜PASS｜12-11 15:30 📌 法定事前開示書類(会社分割)（楽天トータルソリューションズ株式会社）（他4件）
- 446A Northsand, Inc.｜FAIL_INSEN｜12-11 15:30 📌 FY2027/1 Q3 Financial Results Presentation Material（他3件）
- 6857 アドバンテスト｜PASS_DOJI｜12-11 15:31 📌 Corporate Governance Report（他1件）
- 4452 花王｜FAIL_UWAHIGE｜12-11 15:30 📌 Transition to a Company with an Audit & Supervisory Committee（他1件）
- 9936 Ohsho Food Service Corp.｜FAIL_INSEN｜12-11 15:00 📌 2026年冬休み「お子様弁当」を全国の子ども食堂等に無償提供（2021年夏休みから取り組みを開始し、今回で17回目の実施）
- 8934 Sun Frontier Fudousan Co., Ltd.｜FAIL_INSEN｜12-11 16:00 📌 日興アイ・アール「2026年度全上場企業ホームページ充実度ランキング」最優秀サイト（総合部門）選出のお知らせ
- 9823 Mammy Mart Holdings Corporation｜FAIL_INSEN｜12-11 18:00 📌 「第１８回　惣菜・べんとうグランプリ２０２７」金賞を含め７品受賞！
- 8252 Marui Group Co., Ltd.｜FAIL_UWAHIGE｜12-11 15:30 📌 CDP 最高評価『気候変動Aリスト』企業に5年連続、8度目の選定
- 9007 Odakyu Electric Railway Co., Ltd.｜FAIL_UWAHIGE｜12-11 15:56 📌 コーポレート・ガバナンスに関する報告書 2026/12/11
- 456A Human Made Inc.｜FAIL_UWAHIGE｜12-11 16:00 📌 Summary of Consolidated Financial Results for the Nine Months Ended October 31, 2026 (Under Japanese GAAP)（他3件）
- 8410 Seven Bank, Ltd.｜FAIL_INSEN｜12-11 16:00 📌 Corporate Governance Report
- 3399 Maruchiyo Yamaokaya Corporation｜FAIL_INSEN｜12-11 16:30 📌 〔Summary〕Quarterly Non-consolidated Financial Statements（他2件）
- 3696 CERES INC.｜FAIL_INSEN｜12-11 15:30 📌 (Progress of Disclosure) Notice Regarding Achievement of Sustainability-Linked Loan Targets（他3件）
- 3077 Horiifoodservice Co., Ltd.｜FAIL_INSEN｜12-11 16:00 📌 2026年11月期 月次売上速報（11月度）のお知らせ
- 593A Tier IV, Inc.｜FAIL_INSEN｜12-11 15:30 📌 農林水産省「令和８年度持続可能な食品等流通対策事業のうち物流生産性・食品アクセス向上推進事業」交付決定に関するお知らせ
- 6594 ニデック｜FAIL_UWAHIGE｜12-11 15:30 📌 当社子会社の人事異動のお知らせ
- 9603 エイチ・アイ・エス｜FAIL_INSEN｜12-11 16:00 📌 HISと大韓航空、グローバル路線拡大に向けた協業協定を締結（他7件）
- 9433 KDDI｜FAIL_UWAHIGE｜12-11 16:00 📌 Notice Regarding Submission of “Improvement Status Report” to the Tokyo Stock Exchange（他2件）
## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&page=1〜40（12/10 20:00〜12/13 掲載分。12/11 15:00 以降は⚡材料後出しの判定に使用）・フォールバックなし・①-9へ引き渡し 0件（当夜の 📢📉📊 はすべて①-9 の土曜再計算より前の開示で、gyoseki_cache が開示後に再計算済みのため新規キューなし）
- 📊 3399 山岡家｜12-11 16:00｜2027年１月期　第３四半期決算短信〔日本基準〕（非連結）
- 📊 456A ヒュマメイド｜12-11 16:00｜2027年１月期第３四半期決算短信〔日本基準〕(連結)
- 📌 6857 アドテスト｜12-11 15:31｜Corporate Governance Report
- 📊 446A ノースサンド｜12-11 15:30｜2027年１月期 第３四半期決算短信〔日本基準〕(非連結)
- 📌 4755 楽天グループ｜12-11 15:30｜法定事前開示書類(会社分割)（楽天トータルソリューションズ株式会社）
- 📌 4755 楽天グループ｜12-11 15:30｜Notice Regarding the Shareholder Benefits Program for the 30th Fiscal Year
- 📌 4755 楽天グループ｜12-11 15:30｜第30期 株主優待制度に関するお知らせ
- 📌 4755 楽天グループ｜12-11 15:30｜Notice Regarding Business Succession Through Company Split (Simplified Absorption-Type Split)
- 📌 4755 楽天グループ｜12-11 15:30｜会社分割（簡易吸収分割）による事業の承継に関するお知らせ
- 📌 6857 アドテスト｜12-11 15:30｜コーポレート・ガバナンスに関する報告書 2026/12/11
- 📊 9603 ＨＩＳ｜12-11 15:30｜2026年10月期 決算短信〔日本基準〕（連結）
- 📊 9556 イントループ｜12-11 11:30｜2027年７月期 第１四半期決算短信［日本基準］（連結）
- 📌 436A サイバＳＯＬ｜12-11 10:00｜2027年4月期 第2四半期決算説明会 動画・書き起こし記事公開のお知らせ
- 📌その他は PASS 銘柄分のみ列挙（全件数は機械詳細）
## 総当りゲート
- 5手法｜PASS 19: 7678 5741 3349 9627 7157 4755 3205 3932 6752 6971 6643 9984 9201 9020 9202 9602 3391 3003 8113
- 5手法｜PASS_DOJI 4: 8386 2782 6969 6857
- 5手法｜FAIL_UWAHIGE 75: 3374 5136 6862 4238 7637 6264 421A 135A 3915 6387 4771 3556 9554 7409 9560 4743 1960 6238 6474 3186 6952 6914 7261 3116 7004 7545 1968 8233 8923 3279 9024 4095 5201 4043 8966 9008 6141 9962 1980 6016 9434 6834 4062 8035 6613 4182 6762 6981 7735 5208 1982 9432 6146 6723 4502 4452 8766 6963 5367 7203 2914 3028 2801 2269 2587 2670 4912 4927 3050 9021 9022 2002 3088 3048 8194
- 5手法｜FAIL_INSEN 154: 6167 4249 6998 6570 7480 4434 8704 212A 5537 6418 147A 3675 6071 4377 9556 4053 146A 4058 558A 8151 4441 3798 6943 7685 8336 9107 3498 8346 4188 4061 8393 4887 8919 4633 9069 9621 9037 6432 4784 1911 3769 3291 4272 1663 6080 4975 5021 3097 9301 9336 6277 4768 2726 1662 6412 9065 9303 4776 6463 9468 2685 8508 3038 6460 7821 6379 4967 7389 8343 8399 9166 8304 8359 4324 8600 7173 319A 8032 8616 8698 3131 9308 446A 4180 3994 2331 3091 6850 7747 9048 4063 6505 6367 7433 6779 6227 8159 6758 6501 2802 3407 4307 7832 4684 4568 9983 9843 8309 4716 5401 7267 4005 4661 1605 8795 4478 4689 4911 7550 4680 3197 9861 8282 9143 2809 1878 3092 3087 2229 2702 9616 9531 9532 2810 2875 7630 8276 9948 9042 7419 2730 3397 7581 9064 9887 2695 3099 7516 8218 9936 2267 3086 4704 408A
- グランビル｜PASS 8: 3231 8801 9404 7649 9605 4417 3377 5599
- グランビル｜PASS_DOJI 3: 436A 7083 3909
- グランビル｜FAIL_UWAHIGE 33: 6013 8012 1938 1941 2502 4091 1820 2264 1925 7988 4204 8252 9007 1969 8425 5101 2432 4543 3765 7970 456A 1762 7947 9678 9824 2004 8255 5027 7713 7609 5256 8070 4240
- グランビル｜FAIL_INSEN 98: 4587 4406 5411 9279 3252 6482 3402 141A 8697 7944 4023 2429 3569 8934 5930 9882 4888 7716 9513 5423 7239 1928 9045 9823 5461 9003 9031 4041 4528 9025 6072 9869 2001 7181 3401 9344 4611 4994 3053 9551 3864 7846 8173 7537 153A 4919 4544 8410 3547 2602 7976 2326 3479 4228 4373 3661 6533 8153 9470 9889 3399 4343 7504 5133 6196 2664 3697 4933 4686 7360 4616 3753 3696 8050 150A 4431 5033 9104 4937 428A 6184 4040 3763 6638 7213 4667 6904 4052 4840 4418 4396 4849 4884 3858 3845 3565 4192 3077
- 変化点｜PASS 1: 4368
- 変化点｜FAIL_UWAHIGE 4: 5803 6866 6136 9218
- 変化点｜FAIL_INSEN 12: 265A 7695 7318 8084 5590 593A 6597 6284 4071 4493 3993 4375
- 常駐観測｜PASS 4: 8267 8802 3289 7741
- 常駐観測｜FAIL_UWAHIGE 15: 6594 7013 7201 7011 8830 1801 6301 7012 6920 1812 8951 8952 9433 4519 9501
- 常駐観測｜FAIL_INSEN 14: 5020 5802 5713 9603 3382 8031 8316 8591 7182 8306 8411 8058 8601 8604
- 除籍: なし
## 機械詳細
- 評価 444（pool 444＋前夜proposals外 0）・SKIP 0・log 置換 1件（同一 base_day）
- 判定: PASS 32／PASS_DOJI 7／FAIL_UWAHIGE 127／FAIL_INSEN 278／SKIP 0
- 候補収集: 当夜指名 55銘柄（stf_kakuhen は 12/12 採点の 1 件・スキャン系は scored_at=base_day のみ）・新規 0・除籍 0・未マージPR由来 0
- ヘッドライン: PASS 全 39 件に付与（抜粋なし）・通知抜粋 10件
- gate_history: 2026-12-11.json は既存のためスキップ
- grades.json 1277銘柄/758KB・業種別PER中央値 29業種
- method_score 保持 31件／null 413件
- kabutan 新規取得: 決算ページ 42件・トップページ 1件（業種埋め戻し対象 1件中 1件を取得・ページに業種表記なし→埋め戻し0・残り 1件）・50件上限の打ち切り 0
- profile_cache 総数 1231・本夜追加 0・業態「未取得」で出た件数 0
- earnings_log 総数 523／本夜追記 0／リターン補完 0／日足が無く補完不可 326・gyoseki history 退避 0（再計算なし）
- pool_bars.json 446銘柄/384KB（1306 含む）
- 鮮度ゲート: 鮮度切れ除外 7件・nom_age分布 0-2:145/3-10:192/11+:107・last_seen欠損 0件
- トレンド文脈: ctx {'レンジ': 231, '合致': 56, '不一致': 94, '不一致（長期下向き）': 62, '判定不能': 1}・PASS のうち ctx 合致 5件・形態が付いた銘柄 233件
- 3日ルール: 判定1銘柄・streak≥3 0・streak=2 0・判定不可2
- 開示の分類別件数（保有のみ除く）: {'📌': 70, '📊': 5}・⚡材料後出し 21件
- 熟成由来の候補 0件・AI/SR/内需/アンソロ 由来 PASS 16件
- 権利情報: rights_cache 総数 535・本夜 配当更新 29件（kabutan 決算ページから決算月・年間配当）／優待取得 0件（優待ページが 403 のため取得不可・yutai は null＝不明のまま）
- 次回決算日: 付与 279件／未発表 999件・前年同期発表日 付与 831件・earnings_calendar.json 1278銘柄/200KB（200KB 目安を僅かに超過・金曜も 201KB。hist 本数の見直し候補）
- STEP 4.8 週末ブリーフ: 実行（week_open=true）
- 通知【通過】抜粋の群別内訳は通知側に記載
- master.json 変更行数: +5689/-5157
