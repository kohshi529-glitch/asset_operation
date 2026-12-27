# 夜間ゲート 2026-12-25（休日準備モード：日曜 12/27 実行・翌営業日 12/28 月の寄りに向けた準備）
## サマリー
- 評価 446 / PASS 54（PASS_DOJI 1）/ 発注可能提案 29件・選抜 10件 / 市場: レンジ様子見（2026-12-25）
- 実行モード: 休日準備（本日 2026-12-27 日 非営業日・翌 2026-12-28 月 営業日）/ base_day 2026-12-25 / week_open true（実行日が日曜）
- 📆 翌営業日 12/28: 権利付き最終日〔12月末確定分・重要〕（T+2 12/29: 権利落ち日〔12月末確定分・重要〕。15日・20日確定の銘柄は対象外）
- 📑指数: 低減対象 提案9件／PASS14件／プール67件・新規採用 8件（index_flags 2026-10-07 公表分）・次の低減日 01/29 第2回/8（あと22営業日・10営業日超先のため予告なし）
- 同じ base_day（12/25 金）の金曜夜の実行と同じ足を取り直して再判定（verdict の変化 0件・提案 29件の顔ぶれと価格は同じ）。今夜の差分は ①土曜の STF 週次採点で指名された新規 7921、②12/25 20:30 以降の開示の取り込み、③土曜①-9 で更新された業績・値頃感キャッシュの反映
- 業績グレード・値頃感はキャッシュ値（本夜の再計算なし）。PASS で金曜夜から変わったもの: 4826 ✅順調→➖横ばい・338A ⚡好調→🔻悪化
- 日足の補足: TOPIX 基準（1306）の 12/21 の足が取得元で欠損しているため、前夜までの記録値で補って相対強弱を計算
## 検証結果
- V1: ✅ proposals 29＝results entry_price 29＝通知の提案 29・模擬行 0（停止中）
- V2: ✅ PASS+DOJI 54＝提案 29＋除外 24＋常駐観測 1・order_status null 0件
- V3: ✅ code重複 0件
- V4: ✅ 既存 static 変更 0件（valuation_cache 全体が不変）
- V5: ✅ 変更キー ['earnings_log', 'night_gate', 'pipeline', 'rights_cache']・night_gate 内 ['pool', 'results', 'log']・pipeline は runs.night_gate のみ
- V6: ✅ 絵文字不整合 0件
- V7: ✅ 必須セクション存在（📅今週のカタリスト を含む）
- V9: ✅ gate_history/2026-12-25.json は既存のためスキップ（金曜実行で作成済み・作成後不変）
- V10: ✅ base_day すべて 2026-12-25（模擬テンプレは停止中のため除く）
- V11: ✅ master.json +4834/-4621（W=2 往復一致・.new 経由で差し替え）・上限70,000行以内
- V12: ✅ proposals と results の順序一致（STEP 5.2(1) のキー。模擬テンプレは停止中）
- V13: ✅ grades 1310銘柄/797KB ≤800KB・20キー/型/nx一致/業種中央値再計算 一致・ix 261（範囲外 pg0 psr0 trp0）
- V14: ✅ 出所不明/写し違い 0・保持 66件 {'kenmo_momentum': 13, 'stf_kakuhen': 6, 'choruko_reversal': 15, 'ai_momentum': 2, 'ai_reversal': 1, 'sr_momentum': 2, 'sr_reversal': 5, 'dm_reversal': 18, 'an_momentum': 1, 'granville_tenkan': 2, 'granville_oshime': 1}／null 380件
- V15: ✅ PASS 54件中 54件付与・5キー・組み立て不具合 0件（業績グレードの値そのものが「取得不可」のもの 7件）
- V16: ✅ 📊 6件すべて記録済み・本夜追記 1（決算前の評価は金曜夜時点の値・本ルーティンでの再計算なし）・history最大 3・earnings_log 543件
- V17: ✅ pool_bars 448銘柄・先読みゼロ・保有3銘柄すべて収録・3日ルール 判定 3件
- V18: ✅ 鮮度切れ 15件すべて nom_age>10・誤除外0・全件 nom_age を再計算して一致
- V19: ✅ gate_history 既存のためスキップ（verdicts／nominations は金曜作成分が正・追記しない）・profile 既存書換 0
- V20: ✅ 1310銘柄・nx非null 226（一覧 132/個別 94）・hist有 1251・pxd 908・211KB・出典文字列なし
- V21: ✅ recent_pass 504銘柄・出所あり・当夜提案全件含む・保有情報不使用（保有のみ銘柄の混入 0件）
- V22: ✅ PASS_DOJI 1件 規則どおり・⏸位置不適 3件の条件成立/誤通過0・トラップ整合・RS20 付与 446/446・RSタグ整合
- 選抜: ✅ 提案 29件のうち 10件（見ている銘柄 6・上位 4: {'momentum': 2, 'reversal': 2}）・外す枝だけの提案 2件は一覧に残り上位に入っていない・提案件数は選抜の前後で同じ
- 変化点: ✅ 変化点ウォッチからの収集 0件・プールから外した 0件・changepoint 型の提案 0件
- 公開物: ✅ 保有のみ銘柄のコード混入 0件・保有語 0件
- V8: 停止中（模擬テンプレの生成停止）
## 保有アラート
- 保有3銘柄・アラート10件（詳細は通知）
## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 504・日程不明（❓）451・🚨1／📉5／⏰2／📋32（保有情報は使っていない）
- 🚨決算直前 12/28(残1営業日) 2685 AND ST HD Co.Ltd.｜最後の提案 12/14（reversal 2963・✅即時可）｜当夜 FAIL_INSEN
- 📉決算反応日 12/25 3086 J.フロント リテイリング｜最後の提案 12/23（reversal 2930.5・✅即時可）｜当夜 FAIL_INSEN
- 📉決算反応日 12/25 8233 Takashimaya Company, Limited｜最後の提案 12/21（reversal 1977.5・✅即時可）｜当夜 FAIL_INSEN
- 📉決算反応日 12/25 7545 Nishimatsuya Chain Co., Ltd.｜最後の提案 12/18（reversal 1759・✅即時可）｜当夜 FAIL_INSEN
- 📉決算反応日 12/25 6264 Marumae Co., Ltd.｜最後の提案 12/17（momentum 1516・⏸位置不適(52週 25.8%)）｜当夜 FAIL_INSEN
- 📉決算反応日 12/25 7630 壱番屋｜最後の提案 12/07（momentum 1242・✅即時可）｜当夜 FAIL_INSEN
- ⏰❓未発表（直近 10/08 発表済み・前年は次回を 01/07 に発表）前年実績では近い・会社の日程は未確認 9861 吉野家ホールディングス｜最後の提案 12/22（momentum 4989・⏸位置不適(25MA下 -0.26%)）｜当夜 FAIL_INSEN
- ⏰決算 01/05(残5営業日) 3186 Nextage Co., Ltd.｜最後の提案 12/17（reversal 2457・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残11営業日) 3915 TerraSky Co., Ltd.｜最後の提案 12/25（momentum 2233・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残11営業日) 3479 TKP Corporation｜最後の提案 12/24（momentum 2013・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残11営業日) 3994 マネーフォワード｜最後の提案 12/24（momentum 5876・⏸位置不適(25MA下 -6.83%)）｜当夜 PASS
- 📋カルテ窓 01/13(残10営業日) 6505 東洋電機製造｜最後の提案 12/24（momentum 3400・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残10営業日) 8923 Tosei Corporation｜最後の提案 12/24（reversal 1600・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残10営業日) 3560 ほぼ日｜最後の提案 12/23（momentum 6870・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残11営業日) 2809 キユーピー｜最後の提案 12/22（momentum 4746・⏸位置不適(25MA下 -2.13%)）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残11営業日) 339A プログレス・テクノロジーズ グループ｜最後の提案 12/22（changepoint 710・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/18(残13営業日) 8966 HEIWA REAL ESTATE REIT Inc.｜最後の提案 12/22（reversal 122400・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残11営業日) 135A VRAIN Solution,Inc.｜最後の提案 12/21（momentum 3675・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残10営業日) 6136 OSG CORP｜最後の提案 12/21（changepoint 3445・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/14(残11営業日) 9560 PROGRIT, Inc.｜最後の提案 12/21（momentum 1021・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残11営業日) 9983 ファーストリテイリング｜最後の提案 12/21（momentum 77780・⏸位置不適(25MA下 -4.1%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残11営業日) 3087 ドトール・日レスホールディングス｜最後の提案 12/18（momentum 4265・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/18(残13営業日) 3279 Activia Properties, Inc.｜最後の提案 12/18（reversal 127700・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残11営業日) 4434 Serverworks Co., Ltd.｜最後の提案 12/18（momentum 3305・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残11営業日) 9602 東宝｜最後の提案 12/18（momentum 1877・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残10営業日) 4343 AEON Fantasy Co.,LTD.｜最後の提案 12/17（oshime 3160・⏳待機: 到達まで乖離-9.3%）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残11営業日) 618A KOMPEITO Inc.｜最後の提案 12/17（momentum 1754・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残10営業日) 7581 サイゼリヤ｜最後の提案 12/17（reversal 8280・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残11営業日) 4616 Kawakami Paint Mfg.Co.,Ltd.｜最後の提案 12/15（reversal 1000・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残10営業日) 3048 Bic Camera Inc.｜最後の提案 12/14（reversal 1748.5・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残11営業日) 3498 Kasumigaseki Capital Co., Ltd.｜最後の提案 12/14（reversal 6180・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残10営業日) 7360 ONDECK Co., Ltd.｜最後の提案 12/14（reversal 874・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残10営業日) 3377 BIKE-O & Co., Ltd.｜最後の提案 12/11（reversal 434・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残11営業日) 3697 SHIFT, Inc.｜最後の提案 12/10（oshime 1143・⏳待機: 到達まで乖離-9.9%）｜当夜 評価外
- 📋カルテ窓 01/13(残10営業日) 6432 Takeuchi Mfg.Co., Ltd.｜最後の提案 12/08（reversal 7040・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/14(残11営業日) 6474 Nachi-Fujikoshi Corp.｜最後の提案 12/08（reversal 984・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/14(残11営業日) 3547 UNISIA HOLDINGS CO.｜最後の提案 12/04（oshime 1931・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/13(残10営業日) 3077 Horiifoodservice Co., Ltd.｜最後の提案 12/03（reversal 1010・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残10営業日) 5246 ＥＬＥＭＥＮＴＳ｜最後の提案 12/03（momentum 894・⏸位置不適(25MA下 -0.37%)）｜当夜 評価外
- 📋カルテ窓 01/15(残12営業日) 7083 AHC Group Inc｜最後の提案 12/03（reversal 1080・✅即時可）｜当夜 FAIL_INSEN
## 📅今週のカタリスト
- カタリストは日程であって売買理由ではない。跨ぐか手仕舞うかは事前に決める（教訓⑲）
### (a) 決算・IPO 日程（12/28(月)〜01/05(火)・当夜の PASS 銘柄と予定表のイベント）
- 今週のカタリスト: 該当なし
### (b) 市場イベント（日付計算）
- 12/28(月) 権利付き最終日〔12月末確定分・重要〕
- 12/29(火) 権利落ち日〔12月末確定分・重要〕
- 12/30(水) 月末・四半期末最終営業日
- 12/30(水) 連休前最終営業日（次は 1月4日）
- 01/04(月) 雇用統計明け（通例・第1金曜の翌営業日。ただし 1/1 は米国休場。検索の補足では 12月分の発表は 1/8(金) の予定とみられ、その場合の「雇用統計明け」は 01/12(火)。米当局の公式日程は未確認）
- 検索での補足: 大納会は 12/30（年内の取引は 3 日間）。それ以外の今週の指標日程は取得不可
### (c) 週末の材料
- 12/25 大引け以降〜12/27 20:40 の開示のうち当夜の PASS 銘柄のもの（見出しのみ・提案は出していない）
  - 📌 146A コロンビア｜12-25 16:00｜神奈川県横浜市南区におけるコリビング賃貸住宅の竣工に関するお知らせ
  - 📌 4053 サンアスタ｜12-25 16:30｜連結子会社の配当決定に関するお知らせ
  - 📌 9560 プログリット｜12-25 15:30｜譲渡制限付株式報酬としての自己株式処分の割当完了に関するお知らせ
  - 📌 4784 ＧＭＯインタ｜12-25 15:31｜（数値データ追加）2026年12月21日開示の「特別損失の計上並びに通期連結業績予想及び期末配当予想の修正に関するお知らせ」における数値データ（XBRL）について
  - 📌 6412 平和ＨＤ｜12-25 17:00｜当社連結子会社による「沖縄アニメーションフェスティバル2027」への特別協賛のお知らせ
  - 📌 3994 マネフォ｜12-25 15:30｜連結子会社の異動（株式譲渡、第三者割当増資）および特別利益の計上見込みに関するお知らせ
  - 📊 7921 宝＆ＣＯ｜12-25 15:00｜2027年５月期　第２四半期決算短信〔日本基準〕（連結）
  - 📌 4826 ＣＩＪ｜12-25 16:00｜株主優待の一部内容変更（優待品の変更）に関するお知らせ
### (d) 定点観測
- テーマの点灯: 4418 Japan Data Science Consortium Co Ltd.🔔・4375 Safie Inc.🔔
- 変化点ウォッチの状態（参考・提案には使わない）: 4498 サイバートラスト🔔🔔・⛰クライマックス警戒・8766 東京海上ホールディングス🔔
## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-12-25 の提案 29件 → 約定 0・不約定 0・判定不能 29（判定日 12/28 の足が未到来。日曜実行で base_day が前夜と同じため。12/28 の約定判定は月曜夜の実行で行う）
## 模擬テンプレ
停止中（2026年12月23日 から。提案の一覧は night_gate_today.json の proposals と、選抜の印 pick を参照）
## PASS内訳
- PASS 54件 = 提案 29件（✅即時可26／⏳待機・確認足待ち0／⏸位置不適3／⏸トラップ疑い0） + 常駐観測（提案なし）1件 + 除外 24件（型不一致3（うち十字線0）/材料後出し6/鮮度切れ15/その他0）
- 除外 146A Columbia Works Inc.｜⛔提案なし(材料後出し)
- 除外 4053 Sun Asterisk, Inc.｜⛔提案なし(指名鮮度切れ 11営業日)
- 除外 3556 RenetJapanGroup, Inc.｜⛔提案なし(指名鮮度切れ 16営業日)
- 除外 4058 Toyokumo, Inc.｜⛔提案なし(指名鮮度切れ 12営業日)
- 除外 9560 PROGRIT, Inc.｜⛔提案なし(材料後出し)
- 除外 4784 GMO internet,Inc.｜⛔提案なし(指名鮮度切れ 11営業日)
- 除外 6412 Heiwa Holdings Inc.｜⛔提案なし(材料後出し)
- 除外 4776 Cybozu, Inc.｜⛔提案なし(指名鮮度切れ 11営業日)
- 除外 9627 Ain Holdings Inc.｜⛔提案なし(指名鮮度切れ 16営業日)
- 除外 3994 マネーフォワード｜⛔提案なし(材料後出し)
- 除外 7921 ＴＡＫＡＲＡ＆ＣＯＭＰＡＮＹ（宝＆ＣＯ）｜⛔提案なし(材料後出し)
- 除外 8035 東京エレクトロン｜⛔提案なし(指名鮮度切れ 14営業日)
- 除外 6613 QDレーザ｜⛔提案なし(指名鮮度切れ 21営業日)
- 除外 7735 SCREENホールディングス｜⛔提案なし(指名鮮度切れ 14営業日)
- 除外 6146 ディスコ｜⛔提案なし(指名鮮度切れ 14営業日)
- 除外 6723 ルネサスエレクトロニクス｜⛔提案なし(指名鮮度切れ 14営業日)
- 除外 4684 オービック｜⛔提案なし(指名鮮度切れ 14営業日)
- 除外 4826 Computer Institute Of Japan, Ltd.｜⛔提案なし(材料後出し)
- 除外 8410 Seven Bank, Ltd.｜⛔提案なし(指名鮮度切れ 11営業日)
- 除外 6533 Orchestra Holdings Inc.｜⛔型不一致(既に支持帯以下)
- 除外 436A CyberSolutions, Inc.｜⛔提案なし(指名鮮度切れ 12営業日)
- 除外 338A ZenmuTech,Inc.｜⛔型不一致(既に支持帯以下)
- 除外 9746 TKC Corporation｜⛔型不一致(既に支持帯以下)
- 除外 3753 FLIGHT SOLUTIONS Inc.｜⛔提案なし(指名鮮度切れ 17営業日)
## 5手法銘柄
- 4249 MORIROKU COMPANY LTD.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜終値2,747｜💰27.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3374 Naigai Tec Corporation｜kenmo_momentum｜🚀確変｜🟢値頃｜PASS｜終値1,909｜💰19.1万円｜逆指値1917（上限1936.2） SL1801・乖離+0.4%｜✅即時可｜⚠日程不明 📐進捗 上振れ 59.0%
  > 📌【業態】半導体製造装置部品商社。組立や受託製造、保守も。東エレクへ依存度大。
  > 📌【いま】終値1,909円・直近5日-3.83%（材料未確認）
  > 📌【調子】🚀確変（13/13）— 🔼加速・🔼進捗先行
  > 📌【水準】🟢値頃（5.6/7）— PER7.52倍・PEG0.083・52週49.3% ／ 💰単元19.1万円
  > 📌【戦略】当日高値超えの逆指値1917円で順張り参戦を検討。上限1936.2円・SL1801円目安
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値1,274｜💰12.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 63.9%
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値3,215｜💰32.1万円｜—｜⚠日程不明 📐進捗 上振れ 67.5%
- 6570 Kyowa Corporation Co. Ltd.｜granville_rebound/kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値3,595｜💰36.0万円｜—｜⚠日程不明 📐進捗 上振れ 28.1%
- 7480 Suzuden Corporation｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,765｜💰37.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6862 Minato Holdings Inc.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜終値2,882｜💰28.8万円｜—｜⚠日程不明 📐進捗 上振れ 33.9%
- 4238 Miraial Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値1,949｜💰19.5万円｜—｜⚠日程不明 📐進捗 遅れ -30.2%
- 5027 AnyMind Group Inc.｜granville_rebound/kenmo_momentum｜🚀確変｜⚪妥当｜PASS｜終値655｜💰6.5万円｜逆指値656（上限662.6） SL615.7・乖離+0.2%｜✅即時可｜⚠日程不明 📐進捗 上振れ 11.2%｜☑選抜（見ている銘柄）
  > 📌【業態】ブランド企業向けマーケティング支援やクリエイター向け収益化支援。海外売上が大。
  > 📌【いま】終値655円・直近5日+5.65%（材料未確認）
  > 📌【調子】🚀確変（12/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER23.82倍・PEG0.305・52週52.8% ／ 💰単元6.5万円
  > 📌【戦略】当日高値超えの逆指値656円で順張り参戦を検討。上限662.6円・SL615.7円目安
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜終値1,462｜💰14.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📉決算反応日 12/25 📐進捗 上振れ 49.4% ⚡材料後出し
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,935｜💰39.4万円｜—｜⚠日程不明
- 4434 Serverworks Co., Ltd.｜kenmo_momentum/granville_oshime/kenmo_newhigh｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,285｜💰32.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残11営業日)
- 9341 GENOVA Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値590｜💰5.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -22.8%
- 1436 GreenEnergy & Company｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,098｜💰11.0万円｜—｜⚠日程不明 📐進捗 上振れ 62.2% ⚡材料後出し
- 3475 Good Com Asset Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,055｜💰10.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,234｜💰12.3万円｜—｜⚠日程不明 📐進捗 上振れ 44.7%
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜PASS｜終値2,230｜💰22.3万円｜逆指値2233（上限2255.3） SL2098.1・乖離+0.1%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残11営業日) 📐進捗 上振れ 34.3%｜☑選抜（上位）
  > 📌【業態】クラウドシステムの導入支援や開発。セールスフォースと提携。大企業、AWS向け拡大。
  > 📌【いま】終値2,230円・直近5日+4.60%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER18.87倍・PEG0.362・52週33.1% ／ 💰単元22.3万円
  > 📌【戦略】当日高値超えの逆指値2233円で順張り参戦を検討。上限2255.3円・SL2098.1円目安
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,555｜💰35.5万円｜—｜📋カルテ窓 01/14(残11営業日)
- 212A FIT EASY Inc.｜kenmo_momentum/stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,270｜💰32.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,005｜💰30.1万円｜—｜⚠日程不明 📐進捗 上振れ 85.9%
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,625｜💰16.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 37.3%
- 656A Allganize Holdings,Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,293｜💰12.9万円｜—｜⚠日程不明
- 4286 CL Holdings Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,100｜💰21.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 147A SORACOM,INC.｜kenmo_momentum/granville_tenkan｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値1,181｜💰11.8万円｜—｜⚠日程不明 📐進捗 上振れ 17.7%
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値538｜💰5.4万円｜—｜⚠日程不明 📐進捗 遅れ -80.0%
- 7318 SERENDIP HOLDINGS Co. Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値916｜💰9.2万円｜—｜⚠日程不明
- 9211 f-code Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,164｜💰11.6万円｜—｜⚠日程不明 ⚡材料後出し
- 3696 CERES INC.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,905｜💰19.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 22.2%
- 286A EUCALIA Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値786｜💰7.9万円｜—｜⚠日程不明 📐進捗 遅れ -62.7%
- 6071 IBJ, Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜PASS｜終値941｜💰9.4万円｜逆指値946（上限955.5） SL888.3・乖離+0.5%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明｜☑選抜（上位）
  > 📌【業態】婚活サイト、各種婚活サービス展開。アプリ、パーティー等。結婚相談や新生活支援も。
  > 📌【いま】終値941円・直近5日+5.85%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）
  > 📌【水準】🟢値頃（5.0/7）— PER14.15倍・PEG0.467・52週67.6% ／ 💰単元9.4万円
  > 📌【戦略】当日高値超えの逆指値946円で順張り参戦を検討。上限955.5円・SL888.3円目安
- 146A Columbia Works Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜PASS｜終値3,240｜💰32.4万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 遅れ -32.2% ⚡材料後出し
  > 📌【業態】マンションなど不動産開発が主力。賃貸業務・管理、ホテルなど不動産運営も。
  > 📌【いま】終値3,240円・直近5日+8.14%・📌神奈川県横浜市南区におけるコリビング賃貸住宅の竣工に関するお知らせ
  > 📌【調子】🔥絶好調（8/13）— ⚠減速・⚠進捗遅れ・⚠下期依存
  > 📌【水準】💎割安（7.0/7）— PER5.25倍・PEG0.112・52週31.9% ／ 💰単元32.4万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,803｜💰18.0万円｜—｜⚠日程不明
- 4771 F&M Co., Ltd.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,435｜💰34.4万円｜—｜⚠日程不明 📐進捗 上振れ 68.0%
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜PASS｜終値587｜💰5.9万円｜⛔提案なし(指名鮮度切れ 11営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
  > 📌【業態】企業のデジタライゼーションを推進するデジタル・クリエイティブスタジオ事業。人材も。
  > 📌【いま】終値587円・直近5日+1.21%・📌Notice Regarding Dividend Declaration by a Consolidated Subsidiary
  > 📌【調子】🔥絶好調（8/13）
  > 📌【水準】⚪妥当（3.0/7）— PER16.54倍・PEG0.183・52週86.3% ／ 💰単元5.9万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 1435 robot home Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値179｜💰1.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 24.8%
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調｜💎割安｜PASS｜終値903｜💰9.0万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明
  > 📌【業態】ネットリユース「NET OFF」・ネットリサイクル「ReNet」運営。自治体連携。海外から人材紹介。
  > 📌【いま】終値903円・直近5日+11.34%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼加速
  > 📌【水準】💎割安（6.0/7）— PER12.81倍・PEG0.492・52週32.0% ／ 💰単元9.0万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 5892 yutori,Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,062｜💰20.6万円｜—｜⚠日程不明 📐進捗 上振れ 46.3%
- 4058 Toyokumo, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜PASS｜終値2,109｜💰21.1万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明 📐進捗 上振れ 16.9%
  > 📌【業態】安否確認サービスや法人向けクラウド事業。サイボウズ「キントーン」連携アプリ構築も展開。
  > 📌【いま】終値2,109円・直近5日+2.08%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER16.32倍・PEG0.534・52週38.8% ／ 💰単元21.1万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 6387 SAMCO, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値6,810｜💰68.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 90.5%
- 558A SQUEEZE Inc.｜kenmo_momentum/kenmo_newhigh｜⚡好調｜🟡やや割高｜PASS｜終値7,300｜💰73.0万円｜逆指値7310（上限7383.1） SL6862・乖離+0.1%｜✅即時可｜⚠日程不明 🎯2手法一致 ⚠1単元でリスク枠超過（44,800円）｜☑選抜（見ている銘柄）
  > 📌【業態】自社ホテル運営や、システム開発・提供、宿泊施設の企画・開発などを手掛ける。
  > 📌【いま】終値7,300円・直近5日+7.83%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】🟡やや割高（2.8/7）— PER46.89倍・PEG1.417・52週100.0% ／ 💰単元73.0万円
  > 📌【戦略】当日高値超えの逆指値7310円で順張り参戦を検討。上限7383.1円・SL6862円目安／⚠1単元リスク44,800円（枠超過）
- 7678 ASAKUMA CO.,LTD.｜granville_oshime/kenmo_momentum/kenmo_newhigh｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,420｜💰44.2万円｜—｜⚠日程不明 📐進捗 遅れ -19.9%
- 3496 AZOOM CO.,LTD｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値4,095｜💰41.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8151 TOYO Corporation｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,955｜💰19.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4477 BASE, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値309｜💰3.1万円｜—｜⚠日程不明
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,317｜💰13.2万円｜—｜⚠日程不明 📐進捗 遅れ -48.1%
- 7047 PORT INC.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,305｜💰13.1万円｜—｜⚠日程不明 📐進捗 遅れ -47.3%
- 277A WAO Holdings Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,607｜💰16.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残11営業日) 📐進捗 遅れ -20.7%
- 5038 eWeLL Co.,Ltd｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,099｜💰21.0万円｜—｜⚠日程不明
- 9560 PROGRIT, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜PASS｜終値1,023｜💰10.2万円｜⛔提案なし(材料後出し)｜📋カルテ窓 01/14(残11営業日) ⚡材料後出し
  > 📌【業態】英語コーチングサービス、サブスクリプション型英語学習サービスの提供を手掛ける。
  > 📌【いま】終値1,023円・直近5日+1.59%・📌譲渡制限付株式報酬としての自己株式処分の割当完了に関するお知らせ
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】⚪妥当（4.0/7）— PER9.72倍・PEG0.609・52週75.5% ／ 💰単元10.2万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 4441 Tobila Systems, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜PASS｜終値1,515｜💰15.2万円｜逆指値1522（上限1537.2） SL1429.7・乖離+0.5%｜✅即時可｜⚠日程不明
  > 📌【業態】スマホや固定電話向けの迷惑情報フィルタリングサービス。IoTデバイスにプラットホーム提供。
  > 📌【いま】終値1,515円・直近5日+5.50%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】⚪妥当（3.0/7）— PER21.46倍・PEG1.236・52週71.7% ／ 💰単元15.2万円
  > 📌【戦略】当日高値超えの逆指値1522円で順張り参戦を検討。上限1537.2円・SL1429.7円目安
- 5136 tripla Co.,Ltd.｜kenmo_momentum/granville_oshime/stf_kakuhen/kenmo_newhigh｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値2,781｜💰27.8万円｜—｜⚠日程不明 ⚡材料後出し
- 3798 ULS Group Incorporated｜kenmo_momentum/granville_tenkan｜✅順調｜💎割安｜PASS｜終値538｜💰5.4万円｜逆指値540（上限545.4） SL506.7・乖離+0.4%｜✅即時可｜⚠日程不明 📐進捗 遅れ -12.6%
  > 📌【業態】ITシステムの設計・構築・コンサルを展開。流通・製造・情報サービス業向けが中心。
  > 📌【いま】終値538円・直近5日+2.87%（材料未確認）
  > 📌【調子】✅順調（4/13）— ⚠減速・⚠進捗遅れ・⚠下期依存
  > 📌【水準】💎割安（6.0/7）— PER13.69倍・PEG0.658・52週33.8% ／ 💰単元5.4万円
  > 📌【戦略】当日高値超えの逆指値540円で順張り参戦を検討。上限545.4円・SL506.7円目安
- 4743 ITFOR Inc.｜kenmo_momentum｜✅順調｜🟢値頃｜PASS｜終値1,630｜💰16.3万円｜逆指値1632（上限1648.3） SL1533.1・乖離+0.1%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.4%
  > 📌【業態】未取得（次回以降に取得）
  > 📌【いま】終値1,630円・直近5日+2.26%（材料未確認）
  > 📌【調子】✅順調（4/13）— ⚠進捗遅れ・⚠下期依存
  > 📌【水準】🟢値頃（5.0/7）— PER12.71倍・PEG0.609・52週42.4% ／ 💰単元16.3万円
  > 📌【戦略】当日高値超えの逆指値1632円で順張り参戦を検討。上限1648.3円・SL1533.1円目安
- 618A KOMPEITO Inc.｜kenmo_momentum｜取得不可｜💎割安｜FAIL_UWAHIGE｜終値1,658｜💰16.6万円｜—｜📋カルテ窓 01/14(残11営業日) ⚡材料後出し
- 4259 ExaWizards Inc.｜kenmo_momentum｜取得不可｜⚪妥当｜PASS｜終値546｜💰5.5万円｜逆指値551（上限556.5） SL517・乖離+0.9%｜⏸位置不適(52週 9.2%)｜⚠日程不明
  > 📌【業態】AI、DXを利活用したサービス導入・運営を支援。AIの開発にも積極。(情報・通信業)
  > 📌【いま】終値546円・直近5日+2.82%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⚪妥当（4.0/7）— PER—・PEG—・52週9.2% ／ 💰単元5.5万円
  > 📌【戦略】当日高値超えの逆指値551円で順張り参戦を検討。上限556.5円・SL517円目安
- 4255 ＴＨＥＣＯＯ｜kenmo_newhigh｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値5,790｜💰57.9万円｜—｜⚠日程不明
- 150A JSH Co.,Ltd.｜granville_rebound/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値823｜💰8.2万円｜—｜⚠日程不明
- 3560 ほぼ日｜kenmo_newhigh｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜終値6,730｜💰67.3万円｜—｜📋カルテ窓 01/13(残10営業日)
- 1960 Sanyo Engineering & Construction Inc.｜kenmo_newhigh｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,076｜💰20.8万円｜—｜⚠日程不明 📐進捗 上振れ 62.5%
- 4175 ＣＯＬＹ｜kenmo_newhigh｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値2,865｜💰28.6万円｜—｜⚠日程不明 ⚡材料後出し
- 7685 BuySell Technologies Co., Ltd.｜choruko_reversal｜🚀確変｜💎割安｜FAIL_INSEN｜終値1,975｜💰19.8万円｜—｜⚠日程不明 ⚡材料後出し
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値734｜💰7.3万円｜—｜⚠日程不明
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値5,910｜💰59.1万円｜—｜📋カルテ窓 01/14(残11営業日)
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,699｜💰17.0万円｜—｜⚠日程不明 📐進捗 上振れ 12.4%
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,567｜💰25.7万円｜—｜⏰決算 01/05(残5営業日)
- 4188 三菱ケミカルグループ｜sr_universe/choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,058｜💰10.6万円｜—｜⚠日程不明 📐進捗 遅れ -55.9%
- 7261 Mazda Motor Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,082.5｜💰10.8万円｜—｜⚠日程不明
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,275｜💰22.8万円｜—｜⚠日程不明
- 8392 Oita Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,055｜💰20.6万円｜—｜⚠日程不明
- 8388 Awa Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,445｜💰14.4万円｜—｜⚠日程不明
- 8524 North Pacific Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,026｜💰10.3万円｜—｜⚠日程不明
- 7550 ゼンショーホールディングス｜dm_momentum/choruko_reversal/dm_reversal｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値11,735｜💰117.3万円｜—｜⚠日程不明
- 8344 Yamagata Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値3,315｜💰33.1万円｜—｜⚠日程不明 📐進捗 上振れ 19.2%
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,981｜💰19.8万円｜—｜⚠日程不明
- 7581 サイゼリヤ｜dm_reversal/choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値7,740｜💰77.4万円｜—｜📋カルテ窓 01/13(残10営業日)
- 7956 Pigeon Corporation｜choruko_reversal｜⚡好調｜🟡やや割高｜PASS｜終値2,235｜💰22.4万円｜指値2235（終値指値） SL2181｜✅即時可｜⚠日程不明 📐進捗 上振れ 19.4%
  > 📌【業態】育児用品最大手。小物に強み。マタニティ・介護用品や保育事業も。中国が拡大。
  > 📌【いま】終値2,235円・直近5日+0.70%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】🟡やや割高（2.0/7）— PER27.26倍・PEG2.05・52週73.3% ／ 💰単元22.4万円
  > 📌【戦略】当日終値2235円の指値で反転を取りにいく。SL2181円（直近5日安値）
- 3116 Toyota Boshoku Corp.｜choruko_reversal/sr_universe/sr_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,178｜💰21.8万円｜—｜⚠日程不明 📐進捗 遅れ -36.8%
- 4887 SAWAI GROUP HOLDINGS Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,628｜💰16.3万円｜—｜⚠日程不明 📐進捗 遅れ -57.3%
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,671｜💰26.7万円｜—｜⚠日程不明 📐進捗 上振れ 14.5%
- 2782 Seria Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,570｜💰35.7万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 20.0%
- 9069 SENKO Group Holdings Co.Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,111｜💰21.1万円｜—｜⚠日程不明
- 9621 CTI Engineering Co., Ltd.｜granville_oshime/choruko_reversal/granville_rebound｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,215｜💰32.1万円｜—｜⚠日程不明
- 9706 Japan Airport Terminal Co., Ltd.｜choruko_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値6,122｜💰61.2万円｜—｜⚠日程不明
- 7545 Nishimatsuya Chain Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,756｜💰17.6万円｜—｜📉決算反応日 12/25 📐進捗 遅れ -16.6% ⚡材料後出し
- 7350 Okinawa Financial Group, Inc.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値6,030｜💰60.3万円｜—｜⚠日程不明 📐進捗 上振れ 18.6%
- 7740 Tamron Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,191｜💰11.9万円｜—｜⚠日程不明 📐進捗 遅れ -18.3%
- 9536 SAIBU GAS HOLDINGS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,746｜💰27.5万円｜—｜⚠日程不明
- 4784 GMO internet,Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜PASS｜終値334｜💰3.3万円｜⛔提案なし(指名鮮度切れ 11営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 16.8% ⚡材料後出し
  > 📌【業態】GMOグループ再編でネットインフラ事業が主力に。ネット広告代理やネットメディアも継続。
  > 📌【いま】終値334円・直近5日+5.70%・📌(Addition of Numerical Data) Regarding the Numerical Data (XBRL) in "Notice Concerning Recording of Extraordinary Loss and Revisions to Full-Year Cons
  > 📌【調子】⚡好調（5/13）— ⚠減速・🔼進捗先行
  > 📌【水準】⚪妥当（4.2/7）— PER17.22倍・PEG1.903・52週3.9% ／ 💰単元3.3万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 7564 Workman Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,925｜💰49.2万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 21.4%
- 8022 Mizuno Corporation｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,765｜💰37.6万円｜—｜⚠日程不明
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値7,954｜💰79.5万円｜—｜⚠日程不明
- 6877 Obara Group Incorporated｜choruko_reversal｜⚡好調｜⏸判定不能（時価総額不整合）｜PASS｜終値6,330｜💰63.3万円｜指値6330（終値指値） SL6200｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明｜☑選抜（上位）
  > 📌【業態】自動車業界向け抵抗溶接機器の最大手。半導体向け研磨装置も展開。
  > 📌【いま】終値6,330円・直近5日-0.78%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】⏸判定不能（時価総額不整合）（—/7）— PER—・PEG—・52週68.9% ／ 💰単元63.3万円
  > 📌【戦略】当日終値6330円の指値で反転を取りにいく。SL6200円（直近5日安値）
- 8923 Tosei Corporation｜granville_oshime/choruko_reversal｜✅順調｜💎割安｜FAIL_INSEN｜終値1,610｜💰16.1万円｜—｜📋カルテ窓 01/13(残10営業日)
- 3291 Iida Group Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_UWAHIGE｜終値1,935｜💰19.4万円｜—｜⚠日程不明 📐進捗 上振れ 15.2%
- 6080 M&A Capital Partners Co. Ltd.｜granville_oshime/choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値4,305｜💰43.0万円｜—｜⚠日程不明
- 8233 Takashimaya Company, Limited｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,960｜💰19.6万円｜—｜📉決算反応日 12/25 ⚡材料後出し
- 3279 Activia Properties, Inc.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値133,000｜💰13.3万円｜—｜📋カルテ窓 01/18(残13営業日) ⚡材料後出し
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値3,710｜💰37.1万円｜—｜⚠日程不明 📐進捗 上振れ 12.4%
- 9024 Seibu Holdings, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,502｜💰35.0万円｜—｜⚠日程不明 📐進捗 上振れ 36.3%
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,360｜💰13.6万円｜—｜—
- 6412 Heiwa Holdings Inc.｜choruko_reversal｜✅順調｜⚪妥当｜PASS｜終値1,983｜💰19.8万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 遅れ -30.0% ⚡材料後出し
  > 📌【業態】パチンコ、パチスロ機大手。開発力に定評。傘下にゴルフ場運営のアコーディア、PGM。
  > 📌【いま】終値1,983円・直近5日+1.54%・📌「統合報告書2026」発行のお知らせ
  > 📌【調子】✅順調（3/13）— ⚠減速・⚠進捗遅れ
  > 📌【水準】⚪妥当（4.0/7）— PER9.64倍・PEG0.782・52週46.0% ／ 💰単元19.8万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 8111 Goldwin Inc.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,031.5｜💰20.3万円｜—｜⚠日程不明
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,641｜💰56.4万円｜—｜—
- 3097 The Monogatari Corporation｜granville_oshime/choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,120｜💰51.2万円｜—｜⚠日程不明 📐進捗 遅れ -49.4%
- 4776 Cybozu, Inc.｜choruko_reversal/granville_rebound｜✅順調｜🟡やや割高｜PASS｜終値2,493｜💰24.9万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明 📐進捗 上振れ 14.9%
  > 📌【業態】グループウエアのソフト開発が主力。企業の部門向け中心。クラウド、小規模が得意。
  > 📌【いま】終値2,493円・直近5日+0.61%（材料未確認）
  > 📌【調子】✅順調（3/13）— 質注意・⚠減速・🔼進捗先行
  > 📌【水準】🟡やや割高（2.0/7）— PER15.09倍・PEG3.828・52週37.8% ／ 💰単元24.9万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 3099 三越伊勢丹ホールディングス｜dm_reversal/choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値1,624.5｜💰16.2万円｜—｜⚠日程不明 📐進捗 上振れ 12.6% 🏠内需 🏬総合小売・百貨店
- 3880 Daio Paper Corporation｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値993｜💰9.9万円｜—｜⚠日程不明 📐進捗 上振れ 41.6%
- 4527 Rohto Pharmaceutical Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値2,506.5｜💰25.1万円｜—｜⚠日程不明
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値122,500｜💰12.2万円｜—｜📋カルテ窓 01/18(残13営業日)
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値2,736｜💰27.4万円｜—｜⚠日程不明
- 4751 CyberAgent Incorporated｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値1,250｜💰12.5万円｜—｜⚠日程不明
- 6463 TPR Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値1,480｜💰14.8万円｜—｜⚠日程不明
- 9627 Ain Holdings Inc.｜choruko_reversal｜➖横ばい｜🔴過熱｜PASS｜終値5,990｜💰59.9万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明
  > 📌【業態】調剤薬局首位。大型店を全国展開。女性向けドラッグストアも。雑貨フランフラン買収。
  > 📌【いま】終値5,990円・直近5日+1.01%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 質注意・⚠減速
  > 📌【水準】🔴過熱（1.4/7）— PER14.06倍・PEG2.519・52週55.0% ／ 💰単元59.9万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 3086 J.フロント リテイリング｜dm_reversal/granville_rebound/choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値2,878.5｜💰28.8万円｜—｜📉決算反応日 12/25 ⚡材料後出し
- 9843 ニトリホールディングス｜sr_momentum/dm_momentum/sr_universe/dm_reversal/sr_reversal/choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,304｜💰33.0万円｜—｜⚠日程不明
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,766｜💰27.7万円｜—｜🚨決算直前 12/28(残1営業日)
- 9869 Kato Sangyo Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値6,190｜💰61.9万円｜—｜⚠日程不明
- 2433 Hakuhodo Dy Holdings Incorporated｜choruko_reversal/granville_rebound｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値1,270.5｜💰12.7万円｜—｜⚠日程不明 📐進捗 遅れ -16.2%
- 9010 Fuji Kyuko Co., Ltd.｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,639｜💰26.4万円｜—｜⚠日程不明
- 6460 Sega Sammy Holdings Inc.｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値3,182｜💰31.8万円｜—｜⚠日程不明 📐進捗 上振れ 12.6%
- 9008 Keio Corporation｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値731.5｜💰7.3万円｜—｜⚠日程不明
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値1,939｜💰19.4万円｜—｜⚠日程不明 📐進捗 遅れ -18.2%
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal/granville_rebound｜🔻悪化｜🔴過熱｜PASS｜終値6,934｜💰69.3万円｜指値6934（終値指値） SL5895｜✅即時可｜⚠日程不明 ⚠業績基調が下向き（🔻悪化） ストップ高 📐進捗 遅れ -19.3% ⚠1単元でリスク枠超過（103,900円）
  > 📌【業態】芳香剤最大手。家庭用品を製造販売。医薬品・医療機器や健康食品も展開。
  > 📌【いま】終値6,934円・直近5日+13.82%（材料未確認）
  > 📌【調子】🔻悪化（0/13）— 質注意・⚠減速・⚠進捗遅れ
  > 📌【水準】🔴過熱（0.0/7）— PER51.55倍・PEG—・52週78.8% ／ 💰単元69.3万円
  > 📌【戦略】当日終値6934円の指値で反転を取りにいく。SL5895円（直近5日安値）／⚠1単元リスク103,900円（枠超過）
- 4506 Sumitomo Pharma Co.Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,824｜💰18.2万円｜—｜⚠日程不明
- 7322 San ju San Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,445｜💰14.4万円｜—｜⚠日程不明
- 7381 CCI Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_UWAHIGE｜終値887｜💰8.9万円｜—｜⚠日程不明 📐進捗 遅れ -13.8%
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,253｜💰12.5万円｜—｜⚠日程不明 📐進捗 遅れ -14.5%
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_UWAHIGE｜終値1,131｜💰11.3万円｜—｜⚠日程不明 📐進捗 上振れ 25.2%
- 8360 Yamanashi Chuo Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,001｜💰10.0万円｜—｜⚠日程不明
- 8361 Ogaki Kyoritsu Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,248｜💰12.5万円｜—｜⚠日程不明 ⚡材料後出し
- 5831 Shizuoka Financial Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値2,804.5｜💰28.0万円｜—｜⚠日程不明
- 8304 Aozora Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,759｜💰27.6万円｜—｜⚠日程不明 📐進捗 上振れ 11.0%
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値2,046.5｜💰20.5万円｜—｜⚠日程不明 📐進捗 上振れ 10.1% ⚡材料後出し
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,266｜💰22.7万円｜—｜⚠日程不明
- 8544 Keiyo Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,827｜💰18.3万円｜—｜⚠日程不明 📐進捗 遅れ -16.0%
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値826｜💰8.3万円｜—｜⚠日程不明
- 9166 GENDA Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値431｜💰4.3万円｜—｜⚠日程不明 ⚡材料後出し
- 7337 Hirogin Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値1,971｜💰19.7万円｜—｜⚠日程不明
- 8358 Suruga Bank Ltd.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,273｜💰22.7万円｜—｜⚠日程不明 📐進捗 上振れ 30.7%
- 4324 Dentsu Group Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値3,496｜💰35.0万円｜—｜⚠日程不明
- 8541 Ehime Bank, Ltd.｜granville_rebound/choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,483｜💰24.8万円｜—｜⚠日程不明 📐進捗 上振れ 58.2%
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値1,170.5｜💰11.7万円｜—｜⚠日程不明
- 7380 Juroku Financial Group,Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜⚪妥当｜FAIL_INSEN｜終値1,884.5｜💰18.8万円｜—｜⚠日程不明
- 7184 First Bank of Toyama Ltd.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,491｜💰24.9万円｜—｜⚠日程不明
- 8387 Shikoku Bank Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⚪妥当｜FAIL_INSEN｜終値2,823｜💰28.2万円｜—｜⚠日程不明
- 319A Next Generation Technology Group, Inc.｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜終値19,020｜💰190.2万円｜—｜⚠日程不明
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値606.4｜💰6.1万円｜—｜⚠日程不明
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可｜⏸判定不能｜FAIL_INSEN｜終値690｜💰6.9万円｜—｜⚠日程不明
- 8698 Monex Group, Inc.｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値554｜💰5.5万円｜—｜⚠日程不明
- 3131 Shinden Hightex Corp.｜granville_rebound/ai_reversal/stf_kakuhen/granville_oshime/ai_momentum｜🚀確変｜🟢値頃｜PASS｜終値7,630｜💰76.3万円｜逆指値7660（上限7736.6） SL7191・乖離+0.4%｜✅即時可｜⚠日程不明 📐進捗 上振れ 32.9% ⚠1単元でリスク枠超過（46,900円）
  > 📌【業態】液晶モジュール、半導体、電子機器、バッテリの専門商社。韓国LG、SK製品が主力。
  > 📌【いま】終値7,630円・直近5日-4.15%（材料未確認）
  > 📌【調子】🚀確変（13/13）— 🔼加速・🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER3.60倍・PEG0.004・52週78.0% ／ 💰単元76.3万円
  > 📌【戦略】当日高値超えの逆指値7660円で順張り参戦を検討。上限7736.6円・SL7191円目安／⚠1単元リスク46,900円（枠超過）
- 9308 乾汽船｜stf_kakuhen/granville_oshime｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値2,095｜💰20.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 446A Northsand, Inc.｜granville_oshime/stf_kakuhen｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,380｜💰33.8万円｜—｜⚠日程不明
- 460A Ｇ－ＢＲＡＮＵ｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,437｜💰14.4万円｜—｜⚠日程不明 ⚡材料後出し
- 3994 マネーフォワード｜stf_kakuhen/sr_reversal/sr_universe/granville_rebound｜🔥絶好調｜🟡やや割高｜PASS｜終値6,099｜💰61.0万円｜⛔提案なし(材料後出し)｜📋カルテ窓 01/14(残11営業日) ⚡材料後出し
  > 📌【業態】クラウド会計中心の法人向けバックオフィスSaaS事業が柱。個人向け家計簿アプリも。
  > 📌【いま】終値6,099円・直近5日+1.50%・📌Notice Regarding Changes in Consolidated Subsidiaries Share Transfer and Third-Party Allotment and Anticipated Recording of Special Profits
  > 📌【調子】🔥絶好調（9/13）
  > 📌【水準】🟡やや割高（2.8/7）— PER—・PEG—・52週63.3% ／ 💰単元61.0万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 5218 オハラ｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,033｜💰20.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,159｜💰41.6万円｜—｜⚠日程不明 📐進捗 遅れ -35.4% ⚡材料後出し
- 7921 ＴＡＫＡＲＡ＆ＣＯＭＰＡＮＹ（宝＆ＣＯ）｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜PASS｜終値1,579｜💰15.8万円｜⛔提案なし(材料後出し)｜📑TOPIX低減対象（次 01/29 第2回/8） 📉決算反応日 12/25 ⚡材料後出し
  > 📌【業態】ディスクロージャー大手。有価証券報告書の作成が主力。通訳・翻訳事業が拡大。
  > 📌【いま】終値1,579円・直近5日+11.99%・📊2027年５月期　第２四半期決算短信〔日本基準〕（連結）
  > 📌【調子】業績データ取得不可(経常益予想非開示)（—/13）— 🔼加速
  > 📌【水準】⚪妥当（3.0/7）— PER17.47倍・PEG—・52週97.1% ／ 💰単元15.8万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 9434 ソフトバンク｜ai_reversal/stf_kakuhen/sr_universe/granville_tenkan/ai_momentum/sr_momentum/dm_momentum｜取得不可｜⚪妥当｜FAIL_INSEN｜終値252｜💰2.5万円｜—｜⚠日程不明
## 🤖AI特需銘柄（SR・内需・アンソロのスキャン由来を含む）
- 波: 📡エネマネ・計量・❄️冷却・空調・🌐光通信・🔬基板・素材・🏢大型・指数寄与・25MA 上回り率 エネマネ 100.0%・冷却 83.3%・光 90.9%・基板 69.0%（①-S3 ai_scan 2026-12-25）
- 1961 三機工業｜ai_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,844｜💰28.4万円｜—｜⚠日程不明 📐進捗 上振れ 39.8%
- 1969 Takasago Thermal Engineering Co., Ltd.｜granville_tenkan/ai_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値4,953｜💰49.5万円｜—｜⚠日程不明 📐進捗 遅れ -20.4%
- 4063 信越化学工業｜ai_momentum/ai_reversal/sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,483｜💰54.8万円｜—｜⚠日程不明
- 1980 ダイダン｜ai_momentum｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,865｜💰38.6万円｜—｜⚠日程不明 📐進捗 上振れ 52.8%
- 6505 東洋電機製造｜ai_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,350｜💰33.5万円｜—｜📋カルテ窓 01/13(残10営業日)
- 4658 日本空調サービス｜ai_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値1,754｜💰17.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 17.2% 🤖AI特需 ❄️冷却・空調/下流
- 6367 ダイキン工業｜ai_momentum/sr_universe/sr_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値23,435｜💰234.3万円｜—｜⚠日程不明
- 9432 NTT｜ai_reversal/sr_universe/ai_momentum/dm_momentum/sr_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値182.5｜💰1.8万円｜—｜⚠日程不明 📐進捗 遅れ -10.3%
- 1982 Hibiya Engineering,Ltd.｜granville_tenkan/ai_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,515｜💰35.1万円｜—｜⚠日程不明 📐進捗 上振れ 14.1%
- 9433 KDDI｜sr_universe/ai_momentum/sr_momentum/dm_momentum｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値2,895｜💰28.9万円｜—｜⚠日程不明
- 6701 NEC｜ai_momentum/an_momentum｜業績データ取得不可(経常益予想非開示)｜🟡やや割高｜FAIL_UWAHIGE｜終値5,951｜💰59.5万円｜—｜⚠日程不明 🤖AI特需 🏢大型・指数寄与/電機SI 🧬アンソロ 🤝②提携・採用層
- 6861 キーエンス｜ai_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値15,480｜💰154.8万円｜—｜⚠日程不明
- 9501 東京電力ホールディングス｜sr_universe/ai_momentum/dm_momentum/sr_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値489.4｜💰4.9万円｜—｜⚠日程不明
- 4062 イビデン｜ai_reversal/sr_reversal/an_reversal/sr_universe｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値5,499｜💰55.0万円｜—｜⚠日程不明 📐進捗 遅れ -20.5%
- 6857 アドバンテスト｜ai_reversal/sr_universe/sr_reversal/an_reversal｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値26,625｜💰266.2万円｜—｜⚠日程不明
- 8035 東京エレクトロン｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜PASS_DOJI｜終値8,022｜💰80.2万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 📌【業態】半導体製造装置で世界的。前工程に強み。次世代微細加工に注力。
  > 📌【いま】終値8,022円・直近5日-6.79%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— ⚠下期依存
  > 📌【水準】💎割安（7.0/7）— PER20.97倍・PEG0.241・52週14.6% ／ 💰単元80.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 7433 伯東｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,571｜💰15.7万円｜—｜⚠日程不明
- 6613 QDレーザ｜ai_reversal｜🔥絶好調｜🔴過熱｜PASS｜終値1,672｜💰16.7万円｜⛔提案なし(指名鮮度切れ 21営業日)｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 織り込み済みの可能性（押し目待ち推奨圏） 📐進捗 上振れ 11.8%
  > 📌【業態】半導体レーザ、網膜走査型レーザアイウェアなどの開発・製造・販売を手掛ける。
  > 📌【いま】終値1,672円・直近5日-1.07%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— ⚠進捗遅れ・🔼加速
  > 📌【水準】🔴過熱（2.0/7）— PER160.77倍・PEG1.592・52週41.1% ／ 💰単元16.7万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 21営業日)）
- 6762 TDK｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,621｜💰26.2万円｜—｜⚠日程不明
- 6981 村田製作所｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値5,219｜💰52.2万円｜—｜⚠日程不明
- 7735 SCREENホールディングス｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜PASS｜終値7,254｜💰72.5万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明 📐進捗 遅れ -10.4%
  > 📌【業態】半導体・液晶製造装置が主力。ウエハ洗浄装置で世界首位。画像処理機器も。
  > 📌【いま】終値7,254円・直近5日-8.14%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— ⚠進捗遅れ
  > 📌【水準】💎割安（7.0/7）— PER11.94倍・PEG0.461・52週2.9% ／ 💰単元72.5万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 6758 ソニーグループ｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,261｜💰42.6万円｜—｜⚠日程不明
- 9960 トーテック｜ai_reversal/granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,430｜💰44.3万円｜—｜⚠日程不明 📐進捗 上振れ 11.8% 🤖AI特需 ❄️冷却・空調/下流
- 6988 日東電工｜ai_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,599｜💰36.0万円｜—｜⚠日程不明
- 6501 日立製作所｜ai_reversal/sr_universe/granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,897｜💰59.0万円｜—｜⚠日程不明
- 2802 味の素｜ai_reversal/sr_reversal/dm_reversal/sr_universe｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値4,202｜💰42.0万円｜—｜⚠日程不明
- 6146 ディスコ｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜PASS｜終値45,630｜💰456.3万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 📌【業態】半導体、電子部品の研削・切断・研磨装置で世界トップ。砥石等の消耗品も。
  > 📌【いま】終値45,630円・直近5日-2.14%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—・PEG—・52週15.5% ／ 💰単元456.3万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 6723 ルネサスエレクトロニクス｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜PASS｜終値2,524.5｜💰25.2万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 📌【業態】半導体大手。ルネサスとNECエレが統合。車載マイコン世界トップ級。FA、インフラ向けも。
  > 📌【いま】終値2,524.5円・直近5日-5.08%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—・PEG—・52週12.8% ／ 💰単元25.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 9984 ソフトバンクグループ｜ai_reversal/sr_universe｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値4,439｜💰44.4万円｜—｜⚠日程不明
- 5411 JFEホールディングス｜sr_universe/granville_tenkan/sr_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,923.5｜💰19.2万円｜—｜⚠日程不明
- 3407 旭化成｜sr_universe/sr_momentum/granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,621.5｜💰16.2万円｜—｜⚠日程不明 📐進捗 上振れ 15.2%
- 7267 本田技研工業｜sr_universe/sr_reversal/sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,870｜💰18.7万円｜—｜⚠日程不明
- 4307 野村総合研究所｜sr_universe/an_momentum/sr_momentum｜🔥絶好調｜⚪妥当｜PASS｜終値7,633｜💰76.3万円｜逆指値7634（上限7710.3） SL7175・乖離+0.0%｜✅即時可｜⚠日程不明 📐進捗 遅れ -31.2% 🧬アンソロ 🤝②提携・採用層 🧭SR ②ソフト・情報通信 ⚠1単元でリスク枠超過（45,900円）
  > 📌【業態】システム構築大手。コンサル・開発・運営と一貫。金融、流通に強み。野村証券系。
  > 📌【いま】終値7,633円・直近5日+6.87%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— ⚠進捗遅れ
  > 📌【水準】⚪妥当（3.0/7）— PER34.46倍・PEG0.165・52週99.4% ／ 💰単元76.3万円
  > 📌【戦略】当日高値超えの逆指値7634円で順張り参戦を検討。上限7710.3円・SL7175円目安／⚠1単元リスク45,900円（枠超過）
- 7013 IHI｜sr_universe/sr_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,703｜💰27.0万円｜—｜⚠日程不明 📐進捗 上振れ 10.8%
- 4502 武田薬品工業｜sr_universe/sr_momentum/sr_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値6,962｜💰69.6万円｜—｜⚠日程不明 🧭SR ④内需ディフェンシブ
- 7832 バンダイナムコホールディングス｜sr_momentum/sr_universe/sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値7,199｜💰72.0万円｜—｜⚠日程不明 🧭SR ⑤内需シクリカル
- 4452 花王｜sr_universe/dm_momentum/sr_momentum/dm_reversal/sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,099｜💰41.0万円｜—｜⚠日程不明 📐進捗 上振れ 10.7% 🏠内需 🥫食品・日用品 🧭SR ④内需ディフェンシブ
- 4684 オービック｜sr_universe/sr_momentum｜⚡好調｜🔴過熱｜PASS｜終値6,916｜💰69.2万円｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 📌【業態】独立系SI。企画から保守まで一貫。主力のERPは中小から大企業に拡大。
  > 📌【いま】終値6,916円・直近5日+1.84%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 🔼加速
  > 📌【水準】🔴過熱（1.0/7）— PER34.77倍・PEG2.394・52週97.9% ／ 💰単元69.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 1801 大成建設｜sr_universe/sr_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値12,540｜💰125.4万円｜—｜⚠日程不明 📐進捗 上振れ 22.2%
- 4568 第一三共｜granville_tenkan/sr_universe/sr_momentum｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値3,025｜💰30.2万円｜—｜⚠日程不明 📐進捗 遅れ -18.0%
- 7203 トヨタ自動車｜sr_universe/sr_reversal/sr_momentum｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値3,540｜💰35.4万円｜—｜⚠日程不明 📐進捗 上振れ 31.9%
- 9020 東日本旅客鉄道｜sr_universe/dm_reversal/sr_reversal/dm_momentum/sr_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,067｜💰40.7万円｜—｜⚠日程不明
- 8802 三菱地所｜sr_universe/dm_momentum/sr_momentum｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値4,298｜💰43.0万円｜—｜⚠日程不明 📐進捗 上振れ 69.2%
- 9983 ファーストリテイリング｜sr_universe/dm_momentum/sr_momentum/sr_reversal/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値76,420｜💰764.2万円｜—｜📋カルテ窓 01/14(残11営業日)
- 9202 ANAホールディングス｜sr_universe/sr_reversal/sr_momentum｜🔻悪化｜🔴過熱｜FAIL_INSEN｜終値3,565｜💰35.6万円｜—｜⚠日程不明 📐進捗 上振れ 26.0%
- 8801 三井不動産｜granville_tenkan/sr_universe/sr_momentum/dm_momentum｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値1,628｜💰16.3万円｜—｜⚠日程不明 📐進捗 遅れ -16.9%
- 9201 日本航空｜sr_universe/sr_momentum｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値3,707｜💰37.1万円｜—｜⚠日程不明
- 1812 鹿島建設｜sr_universe/sr_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値5,030｜💰50.3万円｜—｜⚠日程不明 📐進捗 上振れ 25.0% ⚡材料後出し
- 8952 ジャパンリアルエステイト投資法人｜sr_universe/sr_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値114,600｜💰11.5万円｜—｜⚠日程不明 ⚡材料後出し
- 8951 日本ビルファンド投資法人｜sr_universe/sr_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値128,700｜💰12.9万円｜—｜⚠日程不明
- 4716 日本オラクル｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⏸判定不能｜PASS｜終値11,375｜💰113.8万円｜逆指値11400（上限11514） SL10711.3・乖離+0.2%｜✅即時可｜⚠日程不明 🧭SR ②ソフト・情報通信 ⚠1単元でリスク枠超過（68,870円）
  > 📌【業態】米オラクルの日本法人。データベース管理ソフトに強み。ハードまで一貫。クラウド注力。
  > 📌【いま】終値11,375円・直近5日+4.12%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—・PEG—・52週62.6% ／ 💰単元113.8万円
  > 📌【戦略】当日高値超えの逆指値11400円で順張り参戦を検討。上限11514円・SL10711.3円目安／⚠1単元リスク68,870円（枠超過）
- 8309 三井住友トラストグループ｜sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,615.5｜💰16.2万円｜—｜⚠日程不明
- 8766 東京海上ホールディングス｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⏸判定不能｜PASS｜終値582.9｜💰5.8万円｜逆指値584.1（上限589.9） SL549・乖離+0.2%｜✅即時可｜⚠日程不明 🧭SR ③金融｜☑選抜（見ている銘柄）
  > 📌【業態】損保で首位級。東京海上日動を主体に生保、金融。海外保険事業を拡大。
  > 📌【いま】終値582.9円・直近5日+3.94%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER19.63倍・PEG—・52週86.4% ／ 💰単元5.8万円
  > 📌【戦略】当日高値超えの逆指値584.1円で順張り参戦を検討。上限589.9円・SL549円目安
- 5401 日本製鉄｜sr_universe/granville_tenkan/sr_reversal｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値712.1｜💰7.1万円｜—｜⚠日程不明
- 6963 ローム｜sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,169｜💰31.7万円｜—｜⚠日程不明 📐進捗 遅れ -54.3%
- 4005 住友化学｜granville_tenkan/sr_reversal/sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜終値476｜💰4.8万円｜—｜⚠日程不明
- 5367 Nikkato Corporation｜granville_rebound/sr_reversal/sr_universe｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,123｜💰11.2万円｜—｜⚠日程不明 📐進捗 上振れ 52.0%
- 4661 オリエンタルランド｜sr_universe/dm_reversal/sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値3,505｜💰35.0万円｜—｜⚠日程不明 📐進捗 上振れ 18.5%
- 1605 INPEX｜sr_reversal/sr_universe｜⚠減速｜💎割安｜FAIL_INSEN｜終値3,386｜💰33.9万円｜—｜⚠日程不明
- 3382 セブン&アイ・ホールディングス｜sr_universe/dm_reversal/sr_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,265｜💰22.6万円｜—｜📐進捗 上振れ 21.4%
- 8795 T&Dホールディングス｜sr_universe/granville_tenkan/sr_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値4,743｜💰47.4万円｜—｜⚠日程不明 📐進捗 上振れ 23.8%
- 2914 日本たばこ産業｜sr_reversal/dm_reversal/sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜終値6,143｜💰61.4万円｜—｜⚠日程不明
- 4478 freee K.K.｜sr_reversal/sr_universe/granville_rebound｜取得不可｜⚪妥当｜PASS｜終値2,981｜💰29.8万円｜指値2981（終値指値） SL2716｜✅即時可｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明｜☑選抜（見ている銘柄）
  > 📌【業態】スモールビジネス向けクラウドERPサービスの提供。会計や会社設立、開業支援など。
  > 📌【いま】終値2,981円・直近5日+4.41%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⚪妥当（4.0/7）— PER—・PEG—・52週37.6% ／ 💰単元29.8万円
  > 📌【戦略】当日終値2981円の指値で反転を取りにいく。SL2716円（直近5日安値）
- 4689 LINEヤフー｜sr_universe/sr_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値533.7｜💰5.3万円｜—｜⚠日程不明
- 8058 三菱商事｜sr_universe/sr_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値5,050｜💰50.5万円｜—｜⚠日程不明 🧭SR ⑥外需シクリカル
- 3391 Tsuruha Holdings Inc.｜granville_tenkan/dm_reversal/dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,390｜💰23.9万円｜—｜—
- 4680 ラウンドワン｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値1,523｜💰15.2万円｜—｜⚠日程不明
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値3,740｜💰37.4万円｜—｜⚠日程不明
- 9861 吉野家ホールディングス｜dm_momentum/granville_oshime/dm_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,884｜💰48.8万円｜—｜⚠日程不明 🏠内需 🍜外食 ⚡材料後出し
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,755｜💰17.6万円｜—｜⚠日程不明 📐進捗 上振れ 60.4%
- 8804 東京建物｜dm_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,550｜💰35.5万円｜—｜⚠日程不明 ⚡材料後出し
- 3028 アルペン｜dm_momentum/dm_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,681｜💰26.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 2809 キユーピー｜dm_momentum/dm_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,672｜💰46.7万円｜—｜📋カルテ窓 01/14(残11営業日)
- 1878 大東建託｜dm_momentum｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,437｜💰34.4万円｜—｜⚠日程不明
- 3092 ZOZO｜dm_reversal/dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,129｜💰11.3万円｜—｜⚠日程不明 ⚡材料後出し
- 8113 ユニ・チャーム｜dm_reversal/dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,045｜💰10.4万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品
- 3087 ドトール・日レスホールディングス｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,180｜💰41.8万円｜—｜📋カルテ窓 01/14(残11営業日) 📐進捗 上振れ 20.6% 🏠内需 🍜外食
- 8252 Marui Group Co., Ltd.｜granville_tenkan/dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値2,941｜💰29.4万円｜—｜⚠日程不明 📐進捗 上振れ 11.9%
- 2229 カルビー｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,401｜💰34.0万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品
- 2269 明治ホールディングス｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,785｜💰47.9万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品
- 2587 サントリー食品インターナショナル｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,165｜💰51.6万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品
- 2670 エービーシー・マート｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,206｜💰32.1万円｜—｜🏠内需 👕専門店・100均・家電・HC
- 2702 日本マクドナルドホールディングス｜dm_momentum/dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値9,994｜💰99.9万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 🏠内需 🍜外食 ⚡材料後出し
- 2801 キッコーマン｜dm_momentum/dm_reversal/granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,794｜💰17.9万円｜—｜⚠日程不明 📐進捗 上振れ 14.0%
- 9616 共立メンテナンス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,256｜💰42.6万円｜—｜⚠日程不明
- 8276 平和堂｜dm_momentum｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜終値2,538｜💰25.4万円｜—｜⚠日程不明
- 2875 東洋水産｜dm_momentum｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値10,985｜💰109.8万円｜—｜⚠日程不明 📐進捗 上振れ 15.8%
- 9531 東京ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値7,089｜💰70.9万円｜—｜⚠日程不明
- 9532 大阪ガス｜dm_momentum/dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値6,150｜💰61.5万円｜—｜⚠日程不明
- 9021 西日本旅客鉄道｜dm_reversal/dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値3,335｜💰33.4万円｜—｜⚠日程不明
- 2810 ハウス食品グループ本社｜dm_momentum/dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値4,759｜💰47.6万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品
- 4912 ライオン｜dm_momentum/dm_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,365｜💰23.6万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品
- 7649 Sugi Holdings Co.,Ltd.｜granville_tenkan/dm_momentum｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値1,418｜💰14.2万円｜—｜—
- 9948 アークス｜dm_momentum/dm_reversal｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜終値3,520｜💰35.2万円｜—｜—
- 9602 東宝｜dm_momentum/dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値1,868｜💰18.7万円｜—｜📋カルテ窓 01/14(残11営業日) 📐進捗 遅れ -18.8%
- 7419 Nojima Co.,Ltd.｜granville_tenkan/dm_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,313｜💰13.1万円｜—｜⚠日程不明 📐進捗 上振れ 31.8% 🏠内需 👕専門店・100均・家電・HC
- 2730 Edion Corporation｜granville_tenkan/granville_oshime/dm_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,534｜💰25.3万円｜—｜⚠日程不明 📐進捗 上振れ 15.4% 🏠内需 👕専門店・100均・家電・HC
- 3091 ブロンコビリー｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,844｜💰28.4万円｜—｜⚠日程不明
- 3397 トリドールホールディングス｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,092｜💰50.9万円｜—｜⚠日程不明 📐進捗 遅れ -38.3% 🏠内需 🍜外食
- 2502 アサヒグループホールディングス｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,780｜💰17.8万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品
- 3003 ヒューリック｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,982.5｜💰19.8万円｜—｜⚠日程不明 ⚡材料後出し
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,343.5｜💰23.4万円｜—｜⚠日程不明
- 8227 しまむら｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,327｜💰33.3万円｜—｜⚠日程不明
- 2503 キリンホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値2,978｜💰29.8万円｜—｜⚠日程不明
- 4927 ポーラ・オルビスホールディングス｜dm_reversal/granville_oshime/granville_tenkan｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,411｜💰14.1万円｜—｜⚠日程不明 📐進捗 上振れ 24.9%
- 417A BLUE ZONES HOLDINGS CO. LTD.｜granville_tenkan/dm_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値1,992｜💰19.9万円｜—｜⚠日程不明
- 3563 FOOD & LIFE COMPANIES｜dm_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値4,733｜💰47.3万円｜—｜⚠日程不明
- 9887 松屋フーズホールディングス｜dm_reversal｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値5,330｜💰53.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3050 DCMホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,594｜💰15.9万円｜—｜—
- 9041 近鉄グループホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,501｜💰35.0万円｜—｜⚠日程不明 📐進捗 上振れ 21.2% 🏠内需 🚃鉄道・通信・公益
- 9989 サンドラッグ｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値4,066｜💰40.7万円｜—｜⚠日程不明 🏠内需 💊ドラッグ・調剤
- 3088 マツキヨココカラ＆カンパニー｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値2,826.5｜💰28.3万円｜—｜⚠日程不明 🏠内需 💊ドラッグ・調剤
- 8218 コメリ｜dm_reversal/granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値3,955｜💰39.5万円｜—｜⚠日程不明
- 9022 東海旅客鉄道｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値4,462｜💰44.6万円｜—｜⚠日程不明 📐進捗 上振れ 12.3%
- 2002 日清製粉グループ本社｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値2,361｜💰23.6万円｜—｜⚠日程不明
- 3048 Bic Camera Inc.｜granville_oshime/dm_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値1,703｜💰17.0万円｜—｜📋カルテ窓 01/13(残10営業日)
- 9936 Ohsho Food Service Corp.｜granville_tenkan/dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,889｜💰28.9万円｜—｜⚠日程不明 📐進捗 遅れ -29.0%
- 7630 壱番屋｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値1,240｜💰12.4万円｜—｜📉決算反応日 12/25 ⚡材料後出し
- 8194 ライフコーポレーション｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,727｜💰27.3万円｜—｜🏠内需 🛒食品スーパー
- 4704 トレンドマイクロ｜an_momentum/an_reversal｜✅順調｜🔴過熱｜PASS｜終値8,309｜💰83.1万円｜逆指値8321（上限8404.2） SL7820.8・乖離+0.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 12.0% 🧬アンソロ 🤝②提携・採用層 ⚠1単元でリスク枠超過（50,020円）
  > 📌【業態】法人用ウイルス対策ソフトで国内首位。世界でも高シェア。「ウイルスバスター」が主力。
  > 📌【いま】終値8,309円・直近5日+5.93%（材料未確認）
  > 📌【調子】✅順調（3/13）— 質注意・🔼進捗先行
  > 📌【水準】🔴過熱（0.0/7）— PER35.16倍・PEG—・52週86.1% ／ 💰単元83.1万円
  > 📌【戦略】当日高値超えの逆指値8321円で順張り参戦を検討。上限8404.2円・SL7820.8円目安／⚠1単元リスク50,020円（枠超過）
## グランビル銘柄
- 3036 ALCONIX Corporation｜granville_tenkan｜🚀確変｜🟢値頃｜PASS｜終値3,310｜💰33.1万円｜逆指値3330（上限3363.3） SL3125.5・乖離+0.6%｜✅即時可｜⚠日程不明 📐進捗 上振れ 43.2%
  > 📌【業態】非鉄金属を製販。双日から分離。アルミ銅、レアメタルに強み。金属加工業に注力。
  > 📌【いま】終値3,310円・直近5日+7.82%（材料未確認）
  > 📌【調子】🚀確変（12/13）— 🔼加速・🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER7.67倍・PEG0.062・52週69.6% ／ 💰単元33.1万円
  > 📌【戦略】当日高値超えの逆指値3330円で順張り参戦を検討。上限3363.3円・SL3125.5円目安
- 7995 Valqua Ltd.｜granville_tenkan｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値6,250｜💰62.5万円｜—｜⚠日程不明
- 3205 Daidoh Limited｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値781｜💰7.8万円｜—｜⚠日程不明
- 6315 Towa Corporation｜granville_tenkan｜🔥絶好調｜⚪妥当｜PASS｜終値2,578｜💰25.8万円｜逆指値2606（上限2632.1） SL2448.7・乖離+1.1%｜✅即時可｜⚠日程不明
  > 📌【業態】半導体製造関連装置大手。樹脂封止装置が主力。精密金型製作にも強み。
  > 📌【いま】終値2,578円・直近5日+11.36%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）
  > 📌【水準】⚪妥当（4.0/7）— PER21.50倍・PEG0.257・52週44.9% ／ 💰単元25.8万円
  > 📌【戦略】当日高値超えの逆指値2606円で順張り参戦を検討。上限2632.1円・SL2448.7円目安
- 4027 Tayca Corporation｜granville_tenkan/granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,373｜💰23.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 63.0%
- 4587 Peptidream Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,021｜💰10.2万円｜—｜⚠日程不明 📐進捗 遅れ -40.6%
- 4406 New Japan Chemical Co., Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値244｜💰2.4万円｜—｜⚠日程不明 📐進捗 上振れ 13.9%
- 2678 ASKUL Corporation｜granville_tenkan｜🔥絶好調｜⚪妥当｜PASS｜終値1,320｜💰13.2万円｜逆指値1325（上限1338.2） SL1244.6・乖離+0.4%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】LINEヤフー傘下。オフィス用品宅配サービス先駆。個人向けEC運営。物流事業も。
  > 📌【いま】終値1,320円・直近5日+6.28%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— ⚠進捗遅れ・⚠下期依存
  > 📌【水準】⚪妥当（4.0/7）— PER29.60倍・PEG0.222・52週70.1% ／ 💰単元13.2万円
  > 📌【戦略】当日高値超えの逆指値1325円で順張り参戦を検討。上限1338.2円・SL1244.6円目安
- 6013 Takuma Co., Ltd.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,510｜💰35.1万円｜—｜⚠日程不明 📐進捗 上振れ 48.5%
- 8051 Yamazen Corporation｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,905｜💰19.1万円｜—｜⚠日程不明 📐進捗 上振れ 31.6%
- 4100 Toda Kogyo Corp.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,835｜💰18.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 6482 Yushin Company｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値754｜💰7.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7966 Lintec Corporation｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値5,400｜💰54.0万円｜—｜⚠日程不明 📐進捗 遅れ -12.9%
- 8012 Nagase & Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,251｜💰12.5万円｜—｜⚠日程不明 📐進捗 上振れ 26.1% ⚡材料後出し
- 8697 Japan Exchange Group, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,182.5｜💰21.8万円｜—｜⚠日程不明 📐進捗 上振れ 24.0%
- 1945 Tokyo Energy & Systems Inc.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,058｜💰20.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4023 Kureha Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値4,315｜💰43.1万円｜—｜⚠日程不明
- 7944 Roland Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値4,120｜💰41.2万円｜—｜⚠日程不明 📐進捗 上振れ 17.4%
- 9075 Fukuyama Transporting Co., Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値6,660｜💰66.6万円｜—｜⚠日程不明 📐進捗 上振れ 10.4%
- 8803 Heiwa Real Estate Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値2,380｜💰23.8万円｜—｜⚠日程不明 📐進捗 上振れ 24.6%
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,065｜💰30.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 1941 CHUDENKO CORPORATION｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,520｜💰55.2万円｜—｜⚠日程不明
- 6473 JTEKT Corporation｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,287｜💰22.9万円｜—｜⚠日程不明
- 3569 Seiren Co.,Ltd.｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,540｜💰35.4万円｜—｜⚠日程不明
- 6371 Tsubakimoto Chain Co.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,749｜💰27.5万円｜—｜⚠日程不明 📐進捗 上振れ 18.4%
- 6958 CMK Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値728｜💰7.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -42.9%
- 8081 Kanaden Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,663｜💰26.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9828 Genki Global Dining Concepts Corp｜granville_tenkan｜⚡好調｜⚪妥当｜PASS｜終値3,235｜💰32.4万円｜逆指値3240（上限3272.4） SL3040.9・乖離+0.2%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.5%
  > 📌【業態】「魚べい」「元気寿司」が主力。中国、東南アジアなどでFC展開。親会社は神明。
  > 📌【いま】終値3,235円・直近5日+1.09%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 質注意・⚠進捗遅れ・🔼加速
  > 📌【水準】⚪妥当（3.0/7）— PER17.32倍・PEG1.38・52週59.9% ／ 💰単元32.4万円
  > 📌【戦略】当日高値超えの逆指値3240円で順張り参戦を検討。上限3272.4円・SL3040.9円目安
- 3479 TKP Corporation｜granville_oshime/granville_tenkan｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値2,026｜💰20.3万円｜—｜📋カルテ窓 01/14(残11営業日) 📐進捗 上振れ 22.3%
- 3486 Global Link Management Inc.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値2,011｜💰20.1万円｜—｜⚠日程不明 📐進捗 遅れ -18.2% ⚡材料後出し
- 7972 ITOKI Corporation｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,473｜💰24.7万円｜—｜⚠日程不明
- 4914 Takasago International Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜PASS｜終値1,362｜💰13.6万円｜逆指値1364（上限1377.6） SL1281.2・乖離+0.1%｜✅即時可｜⚠日程不明
  > 📌【業態】香料の国内最大手。フレーバーなど海外での現地生産推進。ファインケミカルも注力。
  > 📌【いま】終値1,362円・直近5日+0.81%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】🟢値頃（5.0/7）— PER14.13倍・PEG0.676・52週56.1% ／ 💰単元13.6万円
  > 📌【戦略】当日高値超えの逆指値1364円で順張り参戦を検討。上限1377.6円・SL1281.2円目安
- 2206 Ezaki Glico Co., Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値5,174｜💰51.7万円｜—｜⚠日程不明 📐進捗 遅れ -23.3%
- 4403 NOF Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,671.5｜💰26.7万円｜—｜⚠日程不明
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,753｜💰17.5万円｜—｜⚠日程不明 📐進捗 上振れ 14.7%
- 4888 STELLA PHARMA CORPORATION｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値490｜💰4.9万円｜—｜⚠日程不明 📐進捗 遅れ -38.5%
- 8103 Meiwa Corporation｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値1,044｜💰10.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9302 MITSUI-SOKO HOLDINGS Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値3,271｜💰32.7万円｜—｜⚠日程不明
- 7716 Nakanishi Inc.｜granville_tenkan/granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,655｜💰16.6万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 32.3%
- 1417 MIRAIT ONE Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,743｜💰37.4万円｜—｜⚠日程不明 📐進捗 上振れ 59.5%
- 6284 日精エー・エス・ビー機械｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値8,730｜💰87.3万円｜—｜⚠日程不明
- 5013 Yushiro Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,160｜💰31.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7417 Nanyo Corp.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,803｜💰18.0万円｜—｜⚠日程不明 📐進捗 上振れ 16.0%
- 1820 Nishimatsu Construction Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値6,198｜💰62.0万円｜—｜⚠日程不明 📐進捗 上振れ 66.1%
- 6908 IRISO Electronics Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値2,885｜💰28.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 6965 Hamamatsu Photonics K.K.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値2,222｜💰22.2万円｜—｜⚠日程不明
- 9890 Makiya Co., Ltd.｜granville_tenkan｜✅順調｜⏸判定不能（時価総額不整合）｜FAIL_INSEN｜終値1,455｜💰14.6万円｜—｜⚠日程不明
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan/sr_universe｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値2,354｜💰23.5万円｜—｜⚠日程不明 📐進捗 上振れ 33.0%
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値2,455｜💰24.6万円｜—｜⚠日程不明
- 1928 積水ハウス｜granville_tenkan/sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,268｜💰32.7万円｜—｜⚠日程不明 📐進捗 上振れ 10.8%
- 5334 Niterra Co.,Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,903｜💰39.0万円｜—｜⚠日程不明 📐進捗 上振れ 75.4%
- 7988 Nifco Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値2,579.5｜💰25.8万円｜—｜⚠日程不明 📐進捗 上振れ 13.3%
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜✅順調｜⚪妥当｜PASS｜終値1,014｜💰10.1万円｜逆指値1017（上限1027.2） SL955・乖離+0.3%｜⏸位置不適(52週 12.6%)｜⚠日程不明
  > 📌【業態】埼玉地盤の食品スーパー。「マミーマート」が主力。低価格業態や生鮮強化店も。
  > 📌【いま】終値1,014円・直近5日+0.20%（材料未確認）
  > 📌【調子】✅順調（3/13）— 質注意
  > 📌【水準】⚪妥当（3.0/7）— PER8.89倍・PEG70.26・52週12.6% ／ 💰単元10.1万円
  > 📌【戦略】当日高値超えの逆指値1017円で順張り参戦を検討。上限1027.2円・SL955円目安
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値920.2｜💰9.2万円｜—｜⚠日程不明 📐進捗 遅れ -34.8%
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値2,023｜💰20.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -18.7%
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値2,581｜💰25.8万円｜—｜⚠日程不明 📐進捗 上振れ 18.6%
- 9031 Nishi-Nippon Railroad Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値3,096｜💰31.0万円｜—｜⚠日程不明 📐進捗 上振れ 38.4%
- 1860 Toda Corporation｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,572｜💰15.7万円｜—｜⚠日程不明 📐進捗 上振れ 64.9%
- 7984 Kokuyo Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値897.9｜💰9.0万円｜—｜⚠日程不明 📐進捗 上振れ 16.2%
- 4041 Nippon Soda Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,040｜💰40.4万円｜—｜⚠日程不明 📐進捗 上振れ 18.8%
- 8273 Izumi Co., Ltd.｜granville_tenkan｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値1,009｜💰10.1万円｜—｜—
- 6951 JEOL Ltd.｜granville_tenkan｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値7,085｜💰70.8万円｜—｜⚠日程不明 📐進捗 遅れ -52.9%
- 7745 A&D HOLON Holdings Company. Limited｜granville_tenkan｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値2,900｜💰29.0万円｜—｜⚠日程不明 📐進捗 遅れ -21.7%
- 4826 Computer Institute Of Japan, Ltd.｜granville_tenkan｜➖横ばい｜🔴過熱｜PASS｜終値556｜💰5.6万円｜⛔提案なし(材料後出し)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
  > 📌【業態】情報・通信業
  > 📌【いま】終値556円・直近5日+2.02%・📌株主優待の一部内容変更（優待品の変更）に関するお知らせ
  > 📌【調子】➖横ばい（2/13）
  > 📌【水準】🔴過熱（1.0/7）— PER16.70倍・PEG3.8・52週66.7% ／ 💰単元5.6万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 9468 Kadokawa Corporation｜granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,668｜💰36.7万円｜—｜⚠日程不明 📐進捗 遅れ -27.0%
- 6328 Ebara Jitsugyo Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,476｜💰24.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 2267 Yakult Honsha Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,784｜💰27.8万円｜—｜⚠日程不明
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値2,940｜💰29.4万円｜—｜⚠日程不明
- 9726 KNT-CT Holdings Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜PASS｜終値1,941｜💰19.4万円｜逆指値1942（上限1961.4） SL1824.5・乖離+0.1%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚠業績基調が下向き（⚠減速）
  > 📌【業態】近鉄系の旅行業界大手。国内外のパック旅行中心。クラブツーリズムと経営統合。
  > 📌【いま】終値1,941円・直近5日+0.67%（材料未確認）
  > 📌【調子】⚠減速（0/13）— 質注意
  > 📌【水準】🔴過熱（1.0/7）— PER11.23倍・PEG—・52週70.5% ／ 💰単元19.4万円
  > 📌【戦略】当日高値超えの逆指値1942円で順張り参戦を検討。上限1961.4円・SL1824.5円目安
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜終値1,428｜💰14.3万円｜—｜⚠日程不明 📐進捗 上振れ 38.6%
- 2432 DeNA Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,602｜💰26.0万円｜—｜⚠日程不明
- 8253 Credit Saison Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_INSEN｜終値4,906｜💰49.1万円｜—｜⚠日程不明
- 5101 Yokohama Rubber Co., Ltd.｜granville_tenkan｜取得不可｜⚪妥当｜FAIL_INSEN｜終値7,683｜💰76.8万円｜—｜⚠日程不明
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値2,823｜💰28.2万円｜—｜⚠日程不明
- 9344 Axis Consulting Corporation｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,450｜💰14.5万円｜—｜⚠日程不明 📐進捗 上振れ 37.9%
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値3,210｜💰32.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 23.8%
- 3053 Pepper Food Service Co., Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値210｜💰2.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5121 FUJIKURA COMPOSITES Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,325｜💰33.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3864 Mitsubishi Paper Mills, Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,294｜💰12.9万円｜—｜⚠日程不明
- 7846 PILOT Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,059｜💰20.6万円｜—｜⚠日程不明 📐進捗 上振れ 16.6%
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値4,355｜💰43.5万円｜—｜⚠日程不明 📐進捗 上振れ 36.2%
- 4919 Milbon Co., Ltd.｜granville_oshime｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値3,780｜💰37.8万円｜—｜⚠日程不明 📐進捗 上振れ 35.7%
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜終値2,914｜💰29.1万円｜—｜⚠日程不明
- 6036 KeePer Technical Laboratory Co.Ltd.｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,851｜💰18.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6730 Axell Corporation｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,515｜💰15.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -16.7%
- 2207 MEITO CO. LTD.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,985｜💰39.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -18.9%
- 8159 Tachibana Eletech Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,630｜💰46.3万円｜—｜⚠日程不明 📐進捗 上振れ 33.0%
- 4544 H.U.Group Holdings, Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,241｜💰42.4万円｜—｜⚠日程不明
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜PASS｜終値339.5｜💰3.4万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 📌【業態】セブンイレブン店舗内などにATMを全国展開。キャッシュレス化に備え非銀行と提携。
  > 📌【いま】終値339.5円・直近5日+2.54%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】⚪妥当（3.0/7）— PER17.23倍・PEG0.663・52週77.2% ／ 💰単元3.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 4417 Global Security Experts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値8,450｜💰84.5万円｜—｜⚠日程不明
- 1762 Takamatsu Construction Group Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,460｜💰44.6万円｜—｜⚠日程不明 📐進捗 上振れ 94.5%
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,103｜💰21.0万円｜—｜⚠日程不明 📐進捗 上振れ 32.3%
- 8158 Soda Nikka Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,570｜💰15.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4848 Fullcast Holdings Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜PASS｜終値1,839｜💰18.4万円｜指値1813 SL1801.5・乖離-1.4%・寄り前GD-2%超で取消｜⏸位置不適(25日線 下向き -0.14%)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明｜☑選抜（見ている銘柄）
  > 📌【業態】日雇い派遣からアルバイト紹介・給与管理代行に転換。警備請負、ラーメンチェーンも。
  > 📌【いま】終値1,839円・直近5日+2.05%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 質注意
  > 📌【水準】⚪妥当（3.0/7）— PER11.70倍・PEG0.908・52週78.2% ／ 💰単元18.4万円
  > 📌【戦略】1813円までの押し目を指値で待つ。SL1801.5円（25日線基準）
- 6947 Zuken Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値5,620｜💰56.2万円｜—｜⚠日程不明 📐進捗 上振れ 23.2%
- 7976 Mitsubishi Pencil Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,350｜💰33.5万円｜—｜⚠日程不明 📐進捗 上振れ 20.0%
- 2820 Yamami Co.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値8,080｜💰80.8万円｜—｜⚠日程不明
- 6238 FURYU CORP.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,833｜💰18.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -10.1%
- 7085 Curves Holdings Co., Ltd.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値1,030｜💰10.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 2805 S&B Foods Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値7,120｜💰71.2万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 24.6%
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値752｜💰7.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,010｜💰10.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 10.6%
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値2,127｜💰21.3万円｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】運用型広告・SEOコンサルなどデジタルマーケティング事業やアプリ開発。キャリア支援も。
  > 📌【いま】終値2,127円・直近5日+1.09%（材料未確認）
  > 📌【調子】⚡好調（5/13）— ⚠減速・⚠下期依存
  > 📌【水準】🔴過熱（1.4/7）— PER20.69倍・PEG1.737・52週79.4% ／ 💰単元21.3万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8153 Mos Food Services, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,695｜💰47.0万円｜—｜⚠日程不明
- 4972 Soken Chemical & Engineering Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値5,650｜💰56.5万円｜—｜⚠日程不明
- 8200 Ringer Hut Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値2,552｜💰25.5万円｜—｜📋カルテ窓 01/14(残11営業日) 📐進捗 上振れ 11.9%
- 8179 Royal Holdings Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,747｜💰17.5万円｜—｜⚠日程不明 📐進捗 遅れ -10.8%
- 4547 Kissei Pharmaceutical Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値4,645｜💰46.5万円｜—｜⚠日程不明
- 9470 Gakken Holdings Co., Ltd.｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,087｜💰10.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 436A CyberSolutions, Inc.｜granville_oshime｜✅順調｜⚪妥当｜PASS｜終値1,544｜💰15.4万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明
  > 📌【業態】法人向けクラウドメールサービス等コミュニケーションツールやサイバーセキュリティ事業を展開。
  > 📌【いま】終値1,544円・直近5日-0.83%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】⚪妥当（3.0/7）— PER20.48倍・PEG1.016・52週45.9% ／ 💰単元15.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime/granville_rebound｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値4,360｜💰43.6万円｜—｜⚠日程不明
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,870｜💰58.7万円｜—｜⚠日程不明 ⚡材料後出し
- 9889 JBCC Holdings Inc.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,232｜💰22.3万円｜—｜⚠日程不明
- 4418 Japan Data Science Consortium Co Ltd.｜granville_rebound/granville_oshime｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値1,234｜💰12.3万円｜—｜⚠日程不明 📐進捗 上振れ 74.9%
- 3762 TechMatrix Corporation｜granville_oshime｜✅順調｜🔴過熱｜PASS｜終値3,450｜💰34.5万円｜指値3300 SL3286・乖離-4.3%・寄り前GD-2%超で取消｜✅即時可｜⚠日程不明
  > 📌【業態】情報インフラ構築、アプリ開発。ネットセキュリティー関連や医療管理、コールセンター支援など。
  > 📌【いま】終値3,450円・直近5日+8.49%（材料未確認）
  > 📌【調子】✅順調（4/13）— 質注意
  > 📌【水準】🔴過熱（0.0/7）— PER25.41倍・PEG4.766・52週85.8% ／ 💰単元34.5万円
  > 📌【戦略】3300円までの押し目を指値で待つ。SL3286円（25日線基準）
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,620｜💰36.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/13(残10営業日) 📐進捗 上振れ 31.8%
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,400｜💰54.0万円｜—｜⚠日程不明 📐進捗 上振れ 24.4%
- 7128 UNISOL Holdings Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,984｜💰29.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 15.7%
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値1,931｜💰19.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8255 Axial Retailing, Inc.｜granville_oshime｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値1,405｜💰14.1万円｜—｜⚠日程不明 📐進捗 上振れ 16.7%
- 338A ZenmuTech,Inc.｜granville_oshime｜🔻悪化｜🔴過熱｜PASS｜終値3,845｜💰38.5万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】暗号技術を応用したセキュリティ技術開発・販売など情報漏洩対策を手掛ける。
  > 📌【いま】終値3,845円・直近5日-8.34%（材料未確認）
  > 📌【調子】🔻悪化（2/13）— 質注意・⚠進捗遅れ
  > 📌【水準】🔴過熱（1.0/7）— PER57.30倍・PEG—・52週49.5% ／ 💰単元38.5万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 2004 Showa Sangyo Co., Ltd.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,980｜💰39.8万円｜—｜⚠日程不明
- 8163 SRS HOLDINGS CO.,LTD.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値2,024｜💰20.2万円｜—｜⚠日程不明 📐進捗 遅れ -24.8%
- 9746 TKC Corporation｜granville_oshime｜➖横ばい｜🔴過熱｜PASS｜終値4,350｜💰43.5万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】情報処理大手。会計事務所と地方公共団体向けに特化。クラウドサービス拡大。
  > 📌【いま】終値4,350円・直近5日-1.36%（材料未確認）
  > 📌【調子】➖横ばい（2/13）
  > 📌【水準】🔴過熱（0.0/7）— PER16.65倍・PEG64.194・52週83.9% ／ 💰単元43.5万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3182 Oisix Inc.｜granville_oshime｜取得不可｜🟢値頃｜FAIL_INSEN｜終値1,747｜💰17.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3401 Teijin Limited｜granville_oshime｜業績データ取得不可(経常益予想非開示)｜🟢値頃｜FAIL_INSEN｜終値1,745｜💰17.4万円｜—｜⚠日程不明
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,244｜💰22.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3932 Akatsuki, Inc.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜終値1,572｜💰15.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 7616 Colowide Co., Ltd.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,397.5｜💰24.0万円｜—｜⚠日程不明
- 4565 Nxera Pharma Co., Ltd.｜granville_oshime｜業績データ取得不可(経常益予想非開示)｜🟡やや割高｜FAIL_INSEN｜終値2,022｜💰20.2万円｜—｜⚠日程不明
- 7360 ONDECK Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値883｜💰8.8万円｜—｜📋カルテ窓 01/13(残10営業日) 📐進捗 遅れ -17.6%
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,018｜💰10.2万円｜—｜📋カルテ窓 01/14(残11営業日)
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🔥絶好調｜💎割安｜PASS｜終値227｜💰2.3万円｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 📐進捗 遅れ -10.9%
  > 📌【業態】携帯端末の電子決済端末アプリサービス展開。マイナンバー対応やITコンサル・開発も。
  > 📌【いま】終値227円・直近5日+5.09%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— ⚠進捗遅れ・⚠下期依存
  > 📌【水準】💎割安（7.0/7）— PER13.84倍・PEG0.062・52週38.3% ／ 💰単元2.3万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜PASS｜終値3,155｜💰31.6万円｜指値3155（終値指値） SL2981｜✅即時可｜⚠日程不明 📐進捗 上振れ 10.7%｜☑選抜（見ている銘柄）
  > 📌【業態】小売店クラウド型POSレジ・スマホアプリ「スマレジ」開発販売。中小事業社需要に注力。
  > 📌【いま】終値3,155円・直近5日+2.94%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（3.0/7）— PER21.86倍・PEG0.852・52週54.6% ／ 💰単元31.6万円
  > 📌【戦略】当日終値3155円の指値で反転を取りにいく。SL2981円（直近5日安値）
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値432｜💰4.3万円｜—｜📋カルテ窓 01/13(残10営業日) 📐進捗 上振れ 12.1%
- 6184 Kamakura Shinsho, Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜終値562｜💰5.6万円｜指値562（終値指値） SL550｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明｜☑選抜（上位）
  > 📌【業態】ネットで葬儀や仏壇、お墓を中心としたサイト運営。出版も。介護、相続サイト拡大。
  > 📌【いま】終値562円・直近5日+1.44%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠下期依存
  > 📌【水準】⚪妥当（4.0/7）— PER21.05倍・PEG0.467・52週57.8% ／ 💰単元5.6万円
  > 📌【戦略】当日終値562円の指値で反転を取りにいく。SL550円（直近5日安値）
- 7083 AHC Group Inc｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,002｜💰10.0万円｜—｜📋カルテ窓 01/15(残12営業日) 📐進捗 遅れ -19.7%
- 4052 Ficha Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値577｜💰5.8万円｜—｜⚠日程不明 📐進捗 上振れ 32.0%
- 4840 TriIs Incorporated｜granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値775｜💰7.8万円｜—｜⚠日程不明 ⚡材料後出し
- 3843 FreeBit Co., Ltd.｜granville_rebound｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,915｜💰19.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -16.5%
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値1,294｜💰12.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3845 I-Freek Mobile Inc.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜終値260｜💰2.6万円｜—｜⚠日程不明 📐進捗 遅れ -10.6% ⚡材料後出し
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可｜💎割安｜FAIL_INSEN｜終値293｜💰2.9万円｜—｜⚠日程不明
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算)｜🟢値頃｜FAIL_UWAHIGE｜終値1,110｜💰11.1万円｜—｜📋カルテ窓 01/13(残10営業日)
- 4588 Oncolys BioPharma, Inc.｜granville_rebound｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値4,670｜💰46.7万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚡材料後出し
## 変化点銘柄
変化点の枝は 2026年12月23日 に停止（①-7 は状態の記録へ移行）
## 📡常駐観測（sr_universe のみ）
- 5020 ENEOSホールディングス｜sr_universe｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,221｜💰12.2万円｜—｜⚠日程不明 📐進捗 上振れ 65.3%
- 6594 ニデック｜sr_universe｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,128｜💰21.3万円｜—｜⚠日程不明
- 5802 住友電気工業｜sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,529.5｜💰15.3万円｜—｜⚠日程不明 📐進捗 上振れ 19.3%
- 7201 日産自動車｜sr_universe｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値281.3｜💰2.8万円｜—｜⚠日程不明
- 7011 三菱重工業｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,383｜💰33.8万円｜—｜⚠日程不明 📐進捗 上振れ 11.2%
- 8830 住友不動産｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,682｜💰36.8万円｜—｜⚠日程不明
- 8267 イオン｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,154.5｜💰11.5万円｜—｜📋カルテ窓 01/13(残10営業日) 📐進捗 遅れ -10.8%
- 5713 住友金属鉱山｜sr_universe｜⚡好調｜🟡やや割高｜PASS｜終値6,149｜💰61.5万円｜📡常駐観測（提案なし）｜⚠日程不明
  > 📌【業態】未取得（次回以降に取得）
  > 📌【いま】終値6,149円・直近5日-0.15%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 質注意
  > 📌【水準】🟡やや割高（2.8/7）— PER10.08倍・PEG5.967・52週11.7% ／ 💰単元61.5万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 9603 エイチ・アイ・エス｜sr_universe｜✅順調｜💎割安｜FAIL_INSEN｜終値923｜💰9.2万円｜—｜⚠日程不明
- 6301 小松製作所｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜終値6,135｜💰61.4万円｜—｜⚠日程不明 ⚡材料後出し
- 7012 川崎重工業｜sr_universe｜✅順調｜💎割安｜FAIL_INSEN｜終値1,934｜💰19.3万円｜—｜⚠日程不明 📐進捗 上振れ 52.4%
- 6920 レーザーテック｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜終値37,230｜💰372.3万円｜—｜⚠日程不明 📐進捗 遅れ -21.7%
- 3289 東急不動産ホールディングス｜sr_universe｜➖横ばい｜🟢値頃｜FAIL_INSEN｜終値1,240｜💰12.4万円｜—｜⚠日程不明 📐進捗 遅れ -14.4%
- 7182 ゆうちょ銀行｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,808｜💰28.1万円｜—｜⚠日程不明
- 4519 中外製薬｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜終値7,273｜💰72.7万円｜—｜⚠日程不明 ⚡材料後出し
- 7741 HOYA｜sr_universe｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_UWAHIGE｜終値24,925｜💰249.2万円｜—｜⚠日程不明
- 8031 三井物産｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値4,763｜💰47.6万円｜—｜⚠日程不明
- 8306 三菱UFJフィナンシャル・グループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値3,040｜💰30.4万円｜—｜⚠日程不明
- 8316 三井住友フィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値2,945｜💰29.4万円｜—｜⚠日程不明
- 8411 みずほフィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値7,477｜💰74.8万円｜—｜⚠日程不明
- 8591 オリックス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値5,368｜💰53.7万円｜—｜⚠日程不明
- 8601 大和証券グループ本社｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,698｜💰17.0万円｜—｜⚠日程不明 ⚡材料後出し
- 8604 野村ホールディングス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,420.5｜💰14.2万円｜—｜⚠日程不明
## その他（分類不明）
## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 1436 GreenEnergy & Company｜FAIL_INSEN｜12-25 15:30 山口県美祢市における系統用蓄電所　引渡のお知らせ
- 146A Columbia Works Inc.｜PASS｜12-25 16:00 神奈川県横浜市南区におけるコリビング賃貸住宅の竣工に関するお知らせ
- 1812 鹿島建設｜FAIL_INSEN｜12-25 16:30 株式会社不動テトラ株式（証券コード：1813）に対する公開買付けの開始に関するお知らせ
- 212A FIT EASY Inc.｜FAIL_INSEN｜12-25 15:30 北海道で自動車ディーラー事業を展開するアンビシャスグループ北海道のAGHビジネスサポート株式会社とのフランチャイズ契約締結に関するお知らせ
- 2702 日本マクドナルドホールディングス｜FAIL_INSEN｜12-25 15:30 取締役の辞任に関するお知らせ
- 3003 ヒューリック｜FAIL_INSEN｜12-26 00:30 Integrated Report 2026
- 3028 アルペン｜FAIL_UWAHIGE｜12-25 15:30 主要株主及び親会社以外の支配株主の異動に関するお知らせ
- 3086 J.フロント リテイリング｜FAIL_INSEN｜12-25 15:30 2027年２月期　第３四半期決算短信〔ＩＦＲＳ〕（連結）
- 3092 ZOZO｜FAIL_INSEN｜12-25 16:00 格付取得に関するお知らせ
- 3279 Activia Properties, Inc.｜FAIL_INSEN｜12-25 17:00 資金の借入れに関するお知らせ
- 3475 Good Com Asset Co.,Ltd.｜FAIL_UWAHIGE｜12-25 15:30 販売用不動産（東京都世田谷区玉堤）取得に伴う資金借入に関するお知らせ
- 3486 Global Link Management Inc.｜FAIL_UWAHIGE｜12-25 15:30 日興アイ・アール「2026年度 全上場企業ホームページ充実度ランキング」にて最高評価の「総合部門 最優秀サイト」に初選出
- 3845 I-Freek Mobile Inc.｜FAIL_UWAHIGE｜12-25 16:00 中長期成長戦略に基づくサイバーセキュリティ事業への進出に関するお知らせ
- 3932 Akatsuki, Inc.｜FAIL_INSEN｜12-25 15:31 法定事後開示書類（株式交換）（株式会社サニーサイドアップグループ）
- 3994 マネーフォワード｜PASS｜12-25 15:30 連結子会社の異動（株式譲渡、第三者割当増資）および特別利益の計上見込みに関するお知らせ
- 4053 Sun Asterisk, Inc.｜PASS｜12-25 16:30 連結子会社の配当決定に関するお知らせ
- 4100 Toda Kogyo Corp.｜FAIL_INSEN｜12-26 00:30 ESG BOOK 2026 English Version
- 4175 ＣＯＬＹ｜FAIL_INSEN｜12-25 17:00 『ディズニー スパークリンク・スターズ』aMazINC.の楽曲PVを12月25日20時より公式YouTubeチャンネルにてプレミア公開！さらにホリデーメッセージも公開中！
- 4519 中外製薬｜FAIL_INSEN｜12-25 17:12 コーポレート・ガバナンスに関する報告書 2026/12/25
- 4588 Oncolys BioPharma, Inc.｜FAIL_INSEN｜12-25 15:30 お問い合わせへの回答に関するお知らせ
- 460A Ｇ－ＢＲＡＮＵ｜FAIL_UWAHIGE｜12-25 18:00 ［Delayed］［Summary］Fisical year ended October 2026
- 4784 GMO internet,Inc.｜PASS｜12-25 15:31 （数値データ追加）2026年12月21日開示の「特別損失の計上並びに通期連結業績予想及び期末配当予想の修正に関するお知らせ」における数値データ（XBRL）について
- 4826 Computer Institute Of Japan, Ltd.｜PASS｜12-25 16:00 株主優待の一部内容変更（優待品の変更）に関するお知らせ
- 4840 TriIs Incorporated｜FAIL_INSEN｜12-25 15:30 株主・投資家の皆様からのお問い合わせについてのご回答(2026年12月)
- 5136 tripla Co.,Ltd.｜FAIL_INSEN｜12-25 15:30 【Delayed】Consolidated Financial Results for the Fiscal Year Ended October 31, 2026 (under Japanese GAAP)
- 618A KOMPEITO Inc.｜FAIL_UWAHIGE｜12-25 16:00 あおぞら銀行による当社へのエンゲージメント投資の開始に関するお知らせ
- 6264 Marumae Co., Ltd.｜FAIL_INSEN｜12-25 15:30 2027年8月期 第1四半期決算短信[日本基準](連結)
- 6301 小松製作所｜FAIL_INSEN｜12-25 15:00 Corporate Governance Report
- 6412 Heiwa Holdings Inc.｜PASS｜12-25 17:00 当社連結子会社による「沖縄アニメーションフェスティバル2027」への特別協賛のお知らせ
- 6908 IRISO Electronics Co., Ltd.｜FAIL_INSEN｜12-25 16:00 重要人事に関するお知らせ
- 7545 Nishimatsuya Chain Co., Ltd.｜FAIL_INSEN｜12-25 16:30 2027年２月期 第３四半期決算短信〔日本基準〕(連結)
- 7630 壱番屋｜FAIL_INSEN｜12-25 15:30 2027年2月期 第3四半期決算短信〔日本基準〕（連結）
- 7685 BuySell Technologies Co., Ltd.｜FAIL_INSEN｜12-25 15:30 （訂正）「自己株式の取得に係る事項の決定に関するお知らせ」の一部訂正について
- 7747 アサヒインテック｜FAIL_INSEN｜12-25 16:00 朝日インテックグループ「統合報告書2026」発行に関するお知らせ
- 7921 ＴＡＫＡＲＡ＆ＣＯＭＰＡＮＹ（宝＆ＣＯ）｜PASS｜12-25 15:00 2027年５月期　第２四半期決算短信〔日本基準〕（連結）
- 8012 Nagase & Co., Ltd.｜FAIL_INSEN｜12-25 16:00 自社株投資会を通じた株式付与としての自己株式処分に関するお知らせ
- 8233 Takashimaya Company, Limited｜FAIL_INSEN｜12-25 15:30 2027年2月期 第3四半期 決算短信〔日本基準〕（連結）
- 8359 Hachijuni Nagano Bank, Ltd.｜FAIL_INSEN｜12-25 15:30 自己株式の取得状況及び取得終了に関するお知らせ
- 8361 Ogaki Kyoritsu Bank, Ltd.｜FAIL_INSEN｜12-25 16:00 自己株式取得に係る事項の決定に関するお知らせ
- 8601 大和証券グループ本社｜FAIL_INSEN｜12-25 16:00 あおぞら銀行「みらい彩りラップ（愛称：あおぞらみらい彩りラップ）」契約資産残高1,000億円到達について
- 8804 東京建物｜FAIL_INSEN｜12-25 15:10 コーポレート・ガバナンスに関する報告書 2026/12/25
- 8952 ジャパンリアルエステイト投資法人｜FAIL_INSEN｜12-25 16:10 不動産投資信託証券に関する発行者等の運用体制に関する報告書 2026/12/25
- 9166 GENDA Inc.｜FAIL_INSEN｜12-25 15:30 よくある質問と回答（2026年12月）
- 9211 f-code Inc.｜FAIL_INSEN｜12-25 16:05 当社主要株主である筆頭株主による当社株式の売却終了に関するお知らせ
- 9470 Gakken Holdings Co., Ltd.｜FAIL_INSEN｜12-25 15:30 当社取締役会の実効性の分析・評価結果等の概要に関するお知らせ
- 9560 PROGRIT, Inc.｜PASS｜12-25 15:30 譲渡制限付株式報酬としての自己株式処分の割当完了に関するお知らせ
- 9678 Kanamoto Co., Ltd.｜FAIL_INSEN｜12-25 15:30 役員人事・執行役員人事および人事異動に関するお知らせ
- 9861 吉野家ホールディングス｜FAIL_INSEN｜12-25 18:00 組織再編ならびに当社役員・本部長・部門長の人事異動に関するお知らせ
## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&date=20261227（掲載なし）・date=20261226&page=1〜3・date=20261225&page=1〜56・date=20261224&page=1（20:41 以降）・フォールバックなし・①-9へ引き渡し 0件（📊 の銘柄は土曜①-9 で再計算済み）
- 📊 7921 宝＆ＣＯ｜12-25 15:00｜2027年５月期　第２四半期決算短信〔日本基準〕（連結）
- 📊 3086 Ｊフロント｜12-25 15:30｜2027年２月期　第３四半期決算短信〔ＩＦＲＳ〕（連結）
- 📊 6264 マルマエ｜12-25 15:30｜2027年8月期 第1四半期決算短信[日本基準](連結)
- 📊 7630 壱番屋｜12-25 15:30｜2027年2月期 第3四半期決算短信〔日本基準〕（連結）
- 📊 8233 高島屋｜12-25 15:30｜2027年2月期 第3四半期 決算短信〔日本基準〕（連結）
- 📊 7545 西松屋チェ｜12-25 16:30｜2027年２月期 第３四半期決算短信〔日本基準〕(連結)
- 🔁 7685 バイセル｜12-25 15:30｜（訂正）「自己株式の取得に係る事項の決定に関するお知らせ」の一部訂正について
- 🔁 8359 八十二長野｜12-25 15:30｜自己株式の取得状況及び取得終了に関するお知らせ
- 🔁 8361 大垣共立｜12-25 16:00｜自己株式取得に係る事項の決定に関するお知らせ
- 🔁 7545 西松屋チェ｜12-25 16:30｜自己株式取得に係る事項の決定に関するお知らせ
- 👥 3028 アルペン｜12-25 15:30｜主要株主及び親会社以外の支配株主の異動に関するお知らせ
- 📌 4041 日曹達｜12-25 00:30｜Nippon Soda Group Integrated Report 2026
- 📌 4041 日曹達｜12-25 00:30｜日本曹達グループ 統合報告書 2026
- 📌 4041 日曹達｜12-25 00:30｜Nippon Soda Group ESG Data Book 2026
- 📌 4041 日曹達｜12-25 00:30｜日本曹達グループ ESGデータ集 2026
- 📌 2914 ＪＴ｜12-25 08:00｜Update: Statement Regarding a Possible Offer for Imperial Brands PLC
- 📌 2914 ＪＴ｜12-25 08:00｜（第2報）Imperial Brands PLCに対する買収提案の可能性について
- 📌 9603 ＨＩＳ｜12-25 08:00｜Notice of Convocation Annual General Meeting 2027
- 📌 9603 ＨＩＳ｜12-25 08:00｜2027年定時株主総会招集通知 交付書面非記載事項
- 📌 9603 ＨＩＳ｜12-25 08:00｜2027年定時株主総会招集通知
- 📌 4418 ＪＤＳＣ｜12-25 10:00｜JDSC、国土交通省の「建設分野のフィジカルAI活用推進コンソーシアム」に参画
- 📌 4888 ステラファ｜12-25 10:00｜中国・海南島医療特区における再発髄膜腫を対象としたBNCT治療開始のお知らせ
- 📌 4972 綜研化学｜12-25 10:00｜スポンサードリサーチレポート発行のお知らせ
- 📌 3028 アルペン｜12-25 10:30｜Notice Regarding Results of Share Acquisition by the Trust via ToSTNeT-2 in Connection with Establishment of Share Float Enhancement Trust
- 📌 3028 アルペン｜12-25 10:30｜株式流通支援信託の設定につき信託が行う当社株式の立会外終値取引（ToSTNeT-2）による取得結果に関するお知らせ
- 📌 3696 セレス｜12-25 11:00｜studio15が日本初※１のTikTokミニドラマ向けディストリビューションサービスを開始～コンテンツホルダーの作品配信・広告収益化を支援～
- 📌 3843 フリービット｜12-25 11:00｜フリービットグループ、ラスベガスで開催されるCES 2027で特許出願中のワイヤレスセンシング技術「Wi-Fi AETHRA（エスラ）」を初公開
- 📌 7630 壱番屋｜12-25 11:00｜「カレーハウスCoCo壱番屋」オーストラリア１号店オープンのお知らせ
- 📌 7972 イトーキ｜12-25 11:00｜イトーキ、WICI ジャパン 統合リポート・アウォード2026において「Silver Award」受賞、3年連続で選出
- 📌 8173 Ｊｏｓｈｉｎ｜12-25 11:00｜Joshin’s Net-Zero GHG Emissions Target Validated by SBTi
- 📌 8173 Ｊｏｓｈｉｎ｜12-25 11:00｜温室効果ガス（GHG）排出量削減目標について 国際的なイニシアチブSBTiより「ネットゼロ目標」認定を取得
- 📌 6301 コマツ｜12-25 11:09｜コーポレート・ガバナンスに関する報告書 2026/12/25
- 📌 7381 ＣＣＩＧ｜12-25 13:00｜Notice Regarding Reappointment of Officers at Our Company and Subsidiaries
- 📌 7381 ＣＣＩＧ｜12-25 13:00｜当社および子会社における役員の再任に関するお知らせ
- 📌 8591 オリックス｜12-25 13:00｜Results of the Tender Offer for Internetworking & Broadband Consulting Co., Ltd. (IBC)(Code: 3920) by OPI IT Holdings Corporation, an ORIX Subsidiary
- 📌 8591 オリックス｜12-25 13:00｜オリックス株式会社の子会社（OPI・ITホールディングス株式会社）によるアイビーシー株式会社（証券コード：3920）に対する公開買付けの結果について
- 📌 9344 アクシスＣ｜12-25 13:00｜IRサイトリニューアルに伴う新コンテンツのご紹介（2/2）～代表取締役会長CEO・社長COOによる対談インタビューおよび株主還元方針～
- 📌 9936 王将フード｜12-25 13:00｜「新春 生ビールキャンペーン」実施のお知らせ
- 📌 7972 イトーキ｜12-25 13:35｜コーポレート・ガバナンスに関する報告書 2026/12/25
- 📌 8173 Ｊｏｓｈｉｎ｜12-25 13:35｜コーポレート・ガバナンスに関する報告書 2026/12/25
- 📌 8173 Ｊｏｓｈｉｎ｜12-25 13:37｜Corporate Governance Report　2026
- 📌 1860 戸田建｜12-25 13:51｜コーポレート・ガバナンスに関する報告書 2026/12/25
- 📌 1860 戸田建｜12-25 14:00｜Corporate Governance Report
- 📌 6371 椿本チ｜12-25 14:00｜スポンサードリサーチレポート発行のお知らせ
- 📌 6301 コマツ｜12-25 15:00｜Corporate Governance Report
- 📌 7921 宝＆ＣＯ｜12-25 15:00｜Notice Concerning Distribution of Retained Earnings (Interim Dividend) and Revision to Dividend Forecast
- 📌 7921 宝＆ＣＯ｜12-25 15:00｜剰余金の配当（中間配当）および配当予想の修正に関するお知らせ
- 📌 7921 宝＆ＣＯ｜12-25 15:00｜Consolidated Financial Results for the Six Months Ended November 30, 2026 [Japanese GAAP]
- 📌 8804 東建物｜12-25 15:10｜コーポレート・ガバナンスに関する報告書 2026/12/25
- 📌 9470 学研ＨＤ｜12-25 15:29｜コーポレート・ガバナンスに関する報告書 2026/12/25
- 📌 1436 グリーンエナ｜12-25 15:30｜山口県美祢市における系統用蓄電所　引渡のお知らせ
- 📌 212A ＦＥＡＳＹ｜12-25 15:30｜北海道で自動車ディーラー事業を展開するアンビシャスグループ北海道のAGHビジネスサポート株式会社とのフランチャイズ契約締結に関するお知らせ
- 📌 2702 マクドナルド｜12-25 15:30｜取締役の辞任に関するお知らせ
- 📌 3028 アルペン｜12-25 15:30｜Notice Concerning Changes in Major Shareholder and Controlling Shareholder Other Than Parent Company
- 📌 3086 Ｊフロント｜12-25 15:30｜Reference Data on Financial Results for Third Quarter of Fiscal Year Ending February 28, 2027
- 📌 3086 Ｊフロント｜12-25 15:30｜Supplementary Information to Financial Results for the First Nine Months of the Fiscal Year Ending February 28, 2027
- 📌 3086 Ｊフロント｜12-25 15:30｜Consolidated Financial Results for the First Nine Months of the Fiscal Year Ending February 28, 2027 (under IFRS)
- 📌 3086 Ｊフロント｜12-25 15:30｜2027年２月期　第３四半期決算説明会＜参考資料＞
- 📌 3086 Ｊフロント｜12-25 15:30｜2027年２月期　第３四半期　業績説明資料
- 📌 3475 グッドコムＡ｜12-25 15:30｜販売用不動産（東京都世田谷区玉堤）取得に伴う資金借入に関するお知らせ
- 📌 3475 グッドコムＡ｜12-25 15:30｜販売用不動産（東京都台東区清川）取得に伴う資金借入に関するお知らせ
- 📌 3486 グロバルＬＭ｜12-25 15:30｜日興アイ・アール「2026年度 全上場企業ホームページ充実度ランキング」にて最高評価の「総合部門 最優秀サイト」に初選出
- 📌 3486 グロバルＬＭ｜12-25 15:30｜販売用不動産の仕入に関するお知らせ－東京都品川区
- 📌 3994 マネフォ｜12-25 15:30｜Notice Regarding Changes in Consolidated Subsidiaries Share Transfer and Third-Party Allotment and Anticipated Recording of Special Profits
- 📌 3994 マネフォ｜12-25 15:30｜連結子会社の異動（株式譲渡、第三者割当増資）および特別利益の計上見込みに関するお知らせ
- 📌 4100 戸田工｜12-25 15:30｜Corporate Governance Report
- 📌 4588 オンコリス｜12-25 15:30｜お問い合わせへの回答に関するお知らせ
- 📌 4840 トライアイズ｜12-25 15:30｜株主・投資家の皆様からのお問い合わせについてのご回答(2026年12月)
- 📌 5136 トリプラ｜12-25 15:30｜【Delayed】Consolidated Financial Results for the Fiscal Year Ended October 31, 2026 (under Japanese GAAP)
- 📌 6264 マルマエ｜12-25 15:30｜Q1 FY2027 Consolidated Financial Results Presentation
- 📌 6264 マルマエ｜12-25 15:30｜Q1 FY2027 Consolidated Financial Results Summary
- 📌 6264 マルマエ｜12-25 15:30｜2027年8月期 第1四半期決算 補足資料
- 📌 6412 平和ＨＤ｜12-25 15:30｜「統合報告書2026」発行のお知らせ
- 📌 7630 壱番屋｜12-25 15:30｜[Summary]Consolidated Financial Results for the Nine Months Ended November 30,2026 (Under Japanese GAAP)
- 📌 7685 バイセル｜12-25 15:30｜(Correction) Notice Regarding Partial Correction of “Notice Regarding the Determination of Matters Related to the Acquisition of Own Shares”
- 📌 8233 高島屋｜12-25 15:30｜Financial Results for the Third Quarter of the Fiscal Year Ending February 28, 2027 Presentation
- 📌 8233 高島屋｜12-25 15:30｜Summary of Consolidated Financial Results for the Nine Months Ended November 30, 2026
- 📌 8233 高島屋｜12-25 15:30｜2027年2月期 第3四半期 決算説明会資料
- 📌 8359 八十二長野｜12-25 15:30｜Notice Concerning Status and Completion of Acquisition of Treasury Stock
- 📌 8601 大和｜12-25 15:30｜Daiwa Securities Group Inc. Received the Highest rating of “AAA” in the MSCI ESG Rating for five consecutive years
- 📌 8601 大和｜12-25 15:30｜MSCI ESG格付けにおいて、5年連続最上位の「AAA」を獲得
- 📌 9166 ＧＥＮＤＡ｜12-25 15:30｜よくある質問と回答（2026年12月）
- 📌 9470 学研ＨＤ｜12-25 15:30｜Notice Regarding Summary of Analysis and Evaluation Results of Board of Directors’ Effectiveness and Other Related Matters
- 📌 9470 学研ＨＤ｜12-25 15:30｜当社取締役会の実効性の分析・評価結果等の概要に関するお知らせ
- 📌 9560 プログリット｜12-25 15:30｜譲渡制限付株式報酬としての自己株式処分の割当完了に関するお知らせ
- 📌 9678 カナモト｜12-25 15:30｜Notice Regarding Changes to Executives, Corporate Officers, and Other Personnel
- 📌 9678 カナモト｜12-25 15:30｜役員人事・執行役員人事および人事異動に関するお知らせ
- 📌 9678 カナモト｜12-25 15:30｜Notice Regarding Dividend of Surplus
- 📌 9678 カナモト｜12-25 15:30｜剰余金の配当に関するお知らせ
- 📌 9678 カナモト｜12-25 15:30｜Notice Regarding Executive Changes
- 📌 9678 カナモト｜12-25 15:30｜役員の異動に関するお知らせ
- 📌 3932 アカツキ｜12-25 15:31｜法定事後開示書類（株式交換）（株式会社サニーサイドアップグループ）
- 📌 4784 ＧＭＯインタ｜12-25 15:31｜(Addition of Numerical Data) Regarding the Numerical Data (XBRL) in "Notice Concerning Recording of Extraordinary Loss and Revisions to Full-Year Cons
- 📌 4784 ＧＭＯインタ｜12-25 15:31｜（数値データ追加）2026年12月21日開示の「特別損失の計上並びに通期連結業績予想及び期末配当予想の修正に関するお知らせ」における数値データ（XBRL）について
- 📌 146A コロンビア｜12-25 16:00｜神奈川県横浜市南区におけるコリビング賃貸住宅の竣工に関するお知らせ
- 📌 3092 ＺＯＺＯ｜12-25 16:00｜Notice Concerning Obtaining a Credit Rating
- 📌 3092 ＺＯＺＯ｜12-25 16:00｜格付取得に関するお知らせ
- 📌 3845 アイフリーク｜12-25 16:00｜中長期成長戦略に基づくサイバーセキュリティ事業への進出に関するお知らせ
- 📌 4826 ＣＩＪ｜12-25 16:00｜株主優待の一部内容変更（優待品の変更）に関するお知らせ
- 📌 618A コンペイトウ｜12-25 16:00｜あおぞら銀行による当社へのエンゲージメント投資の開始に関するお知らせ
- 📌 6908 イリソ電子｜12-25 16:00｜Notice Regarding Key Personnel Changes
- 📌 6908 イリソ電子｜12-25 16:00｜重要人事に関するお知らせ
- 📌 7747 朝日インテク｜12-25 16:00｜Notice Regarding Publication of Asahi Intecc Group "Integrated Report 2026"
- 📌 7747 朝日インテク｜12-25 16:00｜朝日インテックグループ「統合報告書2026」発行に関するお知らせ
- 📌 8012 長瀬産｜12-25 16:00｜Notice Concerning the Disposal of Treasury Stock as Grants via an Employee Stock Ownership Plan
- 📌 8012 長瀬産｜12-25 16:00｜自社株投資会を通じた株式付与としての自己株式処分に関するお知らせ
- 📌 8361 大垣共立｜12-25 16:00｜Notice Concerning Determination of Matters Related to Purchase of Treasury Shares
- 📌 8601 大和｜12-25 16:00｜あおぞら銀行「みらい彩りラップ（愛称：あおぞらみらい彩りラップ）」契約資産残高1,000億円到達について
- 📌 9211 エフ・コード｜12-25 16:05｜当社主要株主である筆頭株主による当社株式の売却終了に関するお知らせ
- 📌 8952 ジャパンＲＥ｜12-25 16:10｜不動産投資信託証券に関する発行者等の運用体制に関する報告書 2026/12/25
- 📌 1812 鹿島｜12-25 16:30｜株式会社不動テトラ株式（証券コード：1813）に対する公開買付けの開始に関するお知らせ
- 📌 4053 サンアスタ｜12-25 16:30｜Notice Regarding Dividend Declaration by a Consolidated Subsidiary
- 📌 4053 サンアスタ｜12-25 16:30｜連結子会社の配当決定に関するお知らせ
- 📌 7545 西松屋チェ｜12-25 16:30｜Notice of Personnel Change
- 📌 7545 西松屋チェ｜12-25 16:30｜Notice Concerning Determination of Matters Pertaining to Repurchase of Own Shares
- 📌 7545 西松屋チェ｜12-25 16:30｜[Summery]Consolidated Financial Results for the Nine Months Ended November 20, 2026 (Under Japanese GAAP)
- 📌 7545 西松屋チェ｜12-25 16:30｜人事異動に関するお知らせ
- 📌 3279 ＡＰＩ｜12-25 17:00｜Notice Concerning Borrowing of Funds
- 📌 3279 ＡＰＩ｜12-25 17:00｜資金の借入れに関するお知らせ
- 📌 4175 コリー｜12-25 17:00｜『ディズニー スパークリンク・スターズ』aMazINC.の楽曲PVを12月25日20時より公式YouTubeチャンネルにてプレミア公開！さらにホリデーメッセージも公開中！
- 📌 6412 平和ＨＤ｜12-25 17:00｜当社連結子会社による「沖縄アニメーションフェスティバル2027」への特別協賛のお知らせ
- 📌 4519 中外薬｜12-25 17:12｜コーポレート・ガバナンスに関する報告書 2026/12/25
- 📌 4519 中外薬｜12-25 17:30｜Corporate Governance Report
- 📌 460A ＢＲＡＮＵ｜12-25 18:00｜［Delayed］［Summary］Fisical year ended October 2026
- 📌 7685 バイセル｜12-25 18:00｜[Delayed]Corporate Governance Report
- 📌 9861 吉野家ＨＤ｜12-25 18:00｜組織再編ならびに当社役員・本部長・部門長の人事異動に関するお知らせ
- 📌 3003 ヒューリック｜12-26 00:30｜Integrated Report 2026
- 📌 4100 戸田工｜12-26 00:30｜ESG BOOK 2026 English Version
- 📌 4100 戸田工｜12-26 00:30｜Integrated Report 2026 (Part 2 of 2)
- 📌 4100 戸田工｜12-26 00:30｜Integrated Report 2026 (Part 1 of 2)
- 📌 4100 戸田工｜12-26 00:30｜ESG BOOK 2026（日本語）
- 📌 4100 戸田工｜12-26 00:30｜統合報告書2026（後編）
- 📌 4100 戸田工｜12-26 00:30｜統合報告書2026（前編）
- 📌 8012 長瀬産｜12-26 00:30｜Integrated Report 2026
- 📌 8233 高島屋｜12-26 00:30｜Takashimaya Group Integrated Report 2026
- 📌 9678 カナモト｜12-26 08:00｜Report of Business Operations for the 62nd Business Period
- 📌 9678 カナモト｜12-26 08:00｜Notice of Convocation Annual General Meeting 2027
- 📌 9678 カナモト｜12-26 08:00｜連結注記表　個別注記表
- 📌 9678 カナモト｜12-26 08:00｜第62期事業報告書
- 📌 9678 カナモト｜12-26 08:00｜2027年定時株主総会招集通知
## 総当りゲート
- **5手法・スキャン**（278）
  - PASS 34: 3374 5027 3915 6071 146A 4053 3556 4058 558A 9560 4441 3798 4743 4259 7956 4784 6877 6412 4776 9627 4967 3131 3994 7921 6613 7735 6146 6723 4307 4684 4716 8766 4478 4704
  - PASS_DOJI 1: 8035
  - FAIL_UWAHIGE 36: 6167 3475 3696 9556 6387 7047 5038 618A 9621 9536 3291 6080 7381 8343 460A 4658 6367 9432 9433 6701 7267 9983 5401 3391 3028 8252 2269 8276 9021 9948 7419 9064 8227 3088 8218 2002
  - FAIL_INSEN 207: 4249 6998 6570 7480 6862 4238 6264 421A 4434 9341 1436 8704 135A 212A 5537 6418 656A 4286 147A 3675 7318 9211 286A 4771 1435 5892 7678 3496 8151 4477 7409 277A 5136 4255 150A 3560 1960 4175 7685 8346 3498 5741 3186 4188 7261 8386 8392 8388 8524 7550 8344 8393 7581 3116 4887 8919 2782 9069 9706 7545 7350 7740 7564 8022 3769 8923 8233 3279 9336 9024 2726 8111 3349 3097 3099 3880 4527 8966 3038 4751 6463 3086 9843 2685 9869 2433 9010 6460 9008 7821 4506 7322 7389 8360 8361 5831 8304 8359 8399 8544 8600 9166 7337 8358 4324 8541 7173 7380 7184 8387 319A 4755 8616 8698 9308 446A 5218 7747 9434 1961 1969 4063 1980 6505 1982 6861 9501 4062 6857 7433 6762 6981 6758 9960 6988 6501 2802 9984 5411 3407 7013 4502 7832 4452 1801 4568 7203 9020 8802 9202 8801 9201 1812 8952 8951 8309 6963 4005 5367 4661 1605 3382 8795 2914 4689 8058 4680 3197 9861 8282 8804 2809 1878 3092 8113 3087 2229 2587 2670 2702 2801 9616 2875 9531 9532 2810 4912 7649 9602 2730 3091 3397 2502 3003 2503 4927 417A 3563 9887 3050 9041 9989 9022 3048 9936 7630 8194
- **グランビル**（145）
  - PASS 18: 3036 6315 2678 9828 4914 9823 4826 9726 8410 4848 6533 436A 3762 338A 9746 3753 4431 6184
  - FAIL_UWAHIGE 23: 4587 6482 2429 3479 3486 2206 9302 6965 7984 2001 4994 3864 6947 6238 2805 9889 4418 8255 4616 3377 3843 3845 3077
  - FAIL_INSEN 104: 7995 3205 4027 4406 6013 8051 4100 7966 8012 8697 1945 4023 7944 9075 8803 1941 6473 3569 6371 6958 8081 7972 4403 9882 4888 8103 7716 1417 6284 5013 7417 1820 6908 9890 1925 7239 1928 5334 7988 3231 5461 9003 9031 1860 4041 8273 6951 7745 9468 6328 2267 8425 2432 8253 5101 3765 9344 3053 5121 7846 8173 4919 153A 6036 6730 2207 8159 4544 4417 1762 2602 8158 7976 2820 7085 4228 3661 8153 4972 8200 8179 4547 9470 3399 9678 4343 7504 7128 6196 2004 8163 3182 3401 4933 3932 7616 4565 7360 7083 4052 4840 8070 4192 4588
- **変化点**（0）
- **常駐観測**（23）
  - PASS 1: 5713
  - FAIL_UWAHIGE 1: 7741
  - FAIL_INSEN 21: 5020 6594 5802 7201 7011 8830 8267 9603 6301 7012 6920 3289 7182 4519 8031 8306 8316 8411 8591 8601 8604
- 除籍（first_seen から30暦日超・SBIグループ登録解除候補）0件（同じ base_day の金曜夜に 8件を除籍済み）
## 機械詳細
- 評価 446（pool 446）・SKIP 0・log 置換 1件（同一 base_day）
- 判定: PASS 53／PASS_DOJI 1／FAIL_UWAHIGE 60／FAIL_INSEN 332／SKIP 0・金曜実行の verdict と 445/445 一致・1306 取得 可（12/21 のみ補完）
- 候補収集: 土曜 STF 週次採点の stf_kakuhen 1件（7921）を新規指名として取り込み・他の手法／枠／スキャンは金曜と同一・除籍 0・未マージPR由来 0（直近24時間のブランチはすべて main に反映済み）・熟成由来の候補 0件（うちPASS 0。8793 は 12/28 指名のため月曜夜の対象）
- ヘッドライン: PASS 全 54 件に付与（抜粋なし）・通知は選抜 10件のみ（ラウンドロビン抜粋は通知では不使用）
- gate_history: gate_history/2026-12-25.json は既存のためスキップ（作成後不変。今夜加わった 7921 は verdicts／nominations に載らない）
- grades.json 1310銘柄/797KB・業種別PER中央値 30業種（母数不足 5）・spm 付与 1251件
- method_score 保持 66件／null 380件
- kabutan 新規取得: 決算ページ 4件・トップページ 2件（業種埋め戻し 0）・50件上限の打ち切り 0
- profile_cache 総数 1284・本夜追加 0・業態「未取得」で出た件数 2・業種 付与済み446／未付与0
- earnings_log 総数 543／本夜追記 1／リターン補完 0（base_day が金曜と同じ）・gyoseki history 退避 0
- pool_bars.json 448銘柄/377KB（1306 含む）
- 鮮度ゲート: 鮮度切れ除外 15件・nom_age分布 0-2:164/3-10:143/11+:139・last_seen欠損 0件
- トレンド文脈: ctx 合致80／不一致127／レンジ214／判定不能25・PASS のうち ctx 合致 7件・形態が付いた銘柄 206件
- 3日ルール: 判定3銘柄・streak≥3 1・streak=2 0・判定不可0
- 開示の分類別件数: {'📊': 6, '🔁': 4, '👥': 1, '📌': 129}・⚡材料後出し 48件（金曜夜からの追加 2件）
- 権利情報: rights_cache 総数 762・本夜 配当更新 1件／優待取得 0件（優待ページが取得拒否のため 1件で打ち切り）・優待は不明のまま
- 次回決算日: 付与 226件（一覧 132/個別 94）／未発表 1084件・前年同期発表日 付与 908件・earnings_calendar.json 1310銘柄/211KB（目安200KB超。過去発表日の本数は減らしていない）
- STEP 4.8 週末ブリーフ: 実行（week_open=true）
- master.json 変更行数: +4834/-4621
