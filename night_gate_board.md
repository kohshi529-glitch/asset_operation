# 夜間ゲート 2026-12-18（週初準備: 翌営業日 12/21 月）
## サマリー
- 評価 440 / PASS 97（PASS_DOJI 2）/ 発注可能提案 65件 / 市場: 堅調（2026-12-18）
- 実行モード: 通常（本日 2026-12-18 金 営業日・翌日 12/19 土 非営業日）/ base_day 2026-12-18 / week_open true（翌営業日 12/21 月＝週初）
- 📆 翌営業日 12/21: なし（T+2 12/22: なし）
- 📑指数: 低減対象 提案6件／PASS13件／プール53件・新規採用 9件（index_flags 2026-10-07 公表分）・次の低減日 01/29 第2回/8（あと27営業日・10営業日超先のため予告なし）
- 業績グレードはキャッシュ値（本夜の再計算なし・要再計算は①-9へ引き渡し）。値頃感は PASS/PASS_DOJI を当日終値で再計算（results のみ）
## 検証結果
- V1: ✅ proposals 65＝results entry_price 65＝模擬行 65＝通知母数 65
- V2: ✅ PASS+DOJI 97＝提案 65＋除外 29＋常駐観測 3・order_status null 0件
- V3: ✅ code重複 0件
- V4: ✅ 既存 static 変更 0件（valuation_cache 全体不変）
- V5: ✅ 変更キー ['earnings_log', 'gyoseki_cache', 'night_gate', 'pipeline', 'profile_cache']・night_gate 内 ['log', 'pool', 'results']・pipeline は runs.night_gate のみ True・profile 既存書換 0・gyoseki は next_earnings 以外不変 True
- V6: ✅ 絵文字不整合 0件
- V7: ✅ 必須セクション存在（week_open=true のため📅今週のカタリストを含む）
- V8: ✅ 模擬行 65行: ｜後ろ空・単元記載・カンマなし
- V9: ✅ gate_history/2026-12-18.json 新規作成・verdicts/nominations 除去後 today と一致
- V10: ✅ base_day 4箇所 ['2026-12-18']
- V11: ✅ master.json +10943/-11076（W=2 往復一致・.new 経由で差し替え）・上限70,000行以内
- V12: ✅ proposals/模擬行/results の順序一致（STEP 5.2(1) のキー）
- V13: ✅ grades 1288銘柄（和集合 1288）/784KB ≤800KB・20キー True・型 True・nx一致 True・業種中央値 母数≥5 True（pg 範囲外 0件はキャッシュ値の写し）
- V14: ✅ 出所不明/写し違い 0・保持 64件 {'kenmo_momentum': 16, 'kenmo_newhigh': 1, 'choruko_reversal': 26, 'sr_momentum': 5, 'stf_kakuhen': 1, 'ai_momentum': 2, 'ai_reversal': 1, 'dm_momentum': 4, 'dm_reversal': 3, 'granville_tenkan': 2, 'granville_oshime': 3}／null 376件
- V15: ✅ PASS 97件中 97件付与・5キー True・4項目に未取得/取得不可 11件（業績キャッシュのグレード値そのものが「取得不可」のもの）
- V16: ✅ 📊 当夜 0件（未記録 0・本夜追記 0）・grade_before は再計算前（本夜の再計算なし）・history最大 3・earnings_log 534件
- V17: ✅ pool_bars 443銘柄・先読みゼロ True・保有3銘柄すべて収録 True・3日ルール 判定/判定不可 記録 3件
- V18: ✅ 鮮度切れ 14件すべて nom_age>10・誤除外0・全件 nom_age 保持
- V19: ✅ verdicts 440＝評価 440・12要素 True・nominations 83＝last_seen==base_day 83・写し漏れなし True・profile 既存書換 0・ctx 判定不能 3件
- V20: ✅ 1297銘柄・nx非null 254（過去日 115＝kabutan 次回決算日の過去値を保持）・hist有 1232・pxd 867・211KB・出典文字列なし True
- V21: ✅ recent_pass 493銘柄・出所あり・当夜提案全件含む・保有情報不使用（保有のみ銘柄の混入 0件）
- V22: ✅ PASS_DOJI 2件 規則どおり True・⏸位置不適の条件成立/誤通過0 True・トラップ True・RS20 付与 440/440（足21本未満の新規上場等を除く）・RSタグ整合 True
- 公開物: ✅ 保有のみ銘柄のコード混入 0件・保有語 0件
## 保有アラート
- 保有3銘柄・アラート8件（詳細は通知）
## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 493・日程不明（❓）443・🚨0／📉1／⏰7／📋41（保有情報は使っていない）
- 📉決算反応日 12/17 2678 ASKUL Corporation｜最後の提案 12/18（momentum 1253・✅即時可）｜当夜 PASS
- ⏰決算 12/25(残5営業日) 7545 Nishimatsuya Chain Co., Ltd.｜最後の提案 12/18（reversal 1759・✅即時可）｜当夜 PASS
- ⏰決算 12/22(残2営業日) 4716 日本オラクル｜最後の提案 12/17（momentum 10875・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/25(残5営業日) 6264 Marumae Co., Ltd.｜最後の提案 12/17（momentum 1516・⏸位置不適(52週 25.8%)）｜当夜 FAIL_INSEN
- ⏰決算 12/25(残5営業日) 8233 Takashimaya Company, Limited｜最後の提案 12/17（momentum 1976.5・⏳確認足待ち）｜当夜 FAIL_INSEN
- ⏰決算 12/24(残4営業日) 8276 平和堂｜最後の提案 12/14（momentum 2668・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 12/25(残5営業日) 3086 J.フロント リテイリング｜最後の提案 12/10（reversal 3178・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 12/25(残5営業日) 7630 壱番屋｜最後の提案 12/07（momentum 1242・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/06(残11営業日) 2670 エービーシー・マート｜最後の提案 12/18（momentum 3275・⏸位置不適(25MA下 -0.51%)）｜当夜 PASS
- 📋カルテ窓 01/12(残14営業日) 2726 PAL GROUP Holdings Co., Ltd.｜最後の提案 12/18（reversal 1350・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残16営業日) 2809 キユーピー｜最後の提案 12/18（momentum 4709・⏸位置不適(25MA下 -3.28%)）｜当夜 PASS
- 📋カルテ窓 01/14(残16営業日) 3087 ドトール・日レスホールディングス｜最後の提案 12/18（momentum 4265・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/18(残18営業日) 3279 Activia Properties, Inc.｜最後の提案 12/18（reversal 127700・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/12(残14営業日) 3349 COSMOS Pharmaceutical Corporation｜最後の提案 12/18（reversal 5787・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/07(残12営業日) 3382 セブン&アイ・ホールディングス｜最後の提案 12/18（reversal 2189・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残16営業日) 3479 TKP Corporation｜最後の提案 12/18（momentum 2032・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残16営業日) 4434 Serverworks Co., Ltd.｜最後の提案 12/18（momentum 3305・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/18(残18営業日) 8966 HEIWA REAL ESTATE REIT Inc.｜最後の提案 12/18（reversal 119900・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残16営業日) 9602 東宝｜最後の提案 12/18（momentum 1877・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残16営業日) 135A VRAIN Solution,Inc.｜最後の提案 12/17（momentum 3495・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/05(残10営業日) 3186 Nextage Co., Ltd.｜最後の提案 12/17（reversal 2457・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残16営業日) 3915 TerraSky Co., Ltd.｜最後の提案 12/17（momentum 2151・⏸位置不適(52週 29.5%)）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残15営業日) 4343 AEON Fantasy Co.,LTD.｜最後の提案 12/17（oshime 3160・⏳待機: 到達まで乖離-9.3%）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残15営業日) 6136 OSG CORP｜最後の提案 12/17（changepoint 3358・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残16営業日) 618A KOMPEITO Inc.｜最後の提案 12/17（momentum 1754・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残15営業日) 7581 サイゼリヤ｜最後の提案 12/17（reversal 8280・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残15営業日) 6505 東洋電機製造｜最後の提案 12/16（momentum 3255・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残16営業日) 9983 ファーストリテイリング｜最後の提案 12/16（momentum 75890・⏸位置不適(25MA下 -7.22%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残16営業日) 4616 Kawakami Paint Mfg.Co.,Ltd.｜最後の提案 12/15（reversal 1000・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残15営業日) 3048 Bic Camera Inc.｜最後の提案 12/14（reversal 1748.5・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/14(残16営業日) 3498 Kasumigaseki Capital Co., Ltd.｜最後の提案 12/14（reversal 6180・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残15営業日) 7360 ONDECK Co., Ltd.｜最後の提案 12/14（reversal 874・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残16営業日) 9560 PROGRIT, Inc.｜最後の提案 12/14（momentum 1010・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残15営業日) 3377 BIKE-O & Co., Ltd.｜最後の提案 12/11（reversal 434・✅即時可）｜当夜 PASS
- 📋カルテ窓 01/08(残13営業日) 3391 Tsuruha Holdings Inc.｜最後の提案 12/11（reversal 2520・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/07(残12営業日) 7649 Sugi Holdings Co.,Ltd.｜最後の提案 12/11（momentum 1367・⏸位置不適(25MA下 -0.85%／52週 21.1%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残16営業日) 3697 SHIFT, Inc.｜最後の提案 12/10（oshime 1143・⏳待機: 到達まで乖離-9.9%）｜当夜 評価外
- 📋カルテ窓 01/14(残16営業日) 3994 マネーフォワード｜最後の提案 12/10（momentum 6270・⏸位置不適(25MA下 -9.64%)）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/07(残12営業日) 428A Cypress Holdings Co., Ltd.｜最後の提案 12/10（reversal 1419・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/12(残14営業日) 8194 ライフコーポレーション｜最後の提案 12/10（reversal 2750・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/12(残14営業日) 7713 Sigma Koki Co., Ltd.｜最後の提案 12/09（reversal 2762・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/13(残15営業日) 6432 Takeuchi Mfg.Co., Ltd.｜最後の提案 12/08（reversal 7040・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/14(残16営業日) 6474 Nachi-Fujikoshi Corp.｜最後の提案 12/08（reversal 984・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/14(残16営業日) 3547 UNISIA HOLDINGS CO.｜最後の提案 12/04（oshime 1931・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/12(残14営業日) 7516 コーナン商事｜最後の提案 12/04（reversal 4900・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/07(残12営業日) 9948 アークス｜最後の提案 12/04（momentum 3705・✅即時可）｜当夜 FAIL_UWAHIGE
- 📋カルテ窓 01/13(残15営業日) 3077 Horiifoodservice Co., Ltd.｜最後の提案 12/03（reversal 1010・✅即時可）｜当夜 FAIL_INSEN
- 📋カルテ窓 01/13(残15営業日) 5246 ＥＬＥＭＥＮＴＳ｜最後の提案 12/03（momentum 894・⏸位置不適(25MA下 -0.37%)）｜当夜 評価外
- 📋カルテ窓 01/15(残17営業日) 7083 AHC Group Inc｜最後の提案 12/03（reversal 1080・✅即時可）｜当夜 FAIL_INSEN
## 📅今週のカタリスト
- (a) 今週のカタリスト（PASS/PASS_DOJI 銘柄の決算・catalyst_schedule）
  - 12/21(月) 687A/249A — コスモルート(687A)名証ネクスト・ヒューマンアジャスト(249A)福証Q-Board 上場予定
  - 12/22(火) 711A — ユニテックフーズ(711A) 東証スタンダード上場予定
  - 12/25(金) 7545 Nishimatsuya Chain Co., Ltd. — 決算（第3四半期）
- (b) 今週の市場イベント（日付計算）
  - 12/21〜12/25 はカレンダーイベントなし
  - （翌週）12/28(月) 権利付き最終日（12月・重要）
  - （翌週）12/29(火) 権利落ち日（12月・重要）
  - （翌週）12/30(水) 月末・四半期末最終営業日・連休前最終営業日
  - （翌週）01/04(月) 雇用統計明け
  - 市場イベント（WebSearch）: 取得不可（WebSearch に 12/21 週の日程スニペット未掲載。推定で埋めない）
- (c) 週末の材料（base_day 大引け以降・PASS 銘柄の開示見出し。⚡材料後出しとして提案なし）
  - 📌 4771 Ｆ＆Ｍ｜12-18 16:00｜三菱UFJ銀行の法人向けデジタル金融サービス「BizMO」利用企業に「F&M Club for BizMO」を提供へ
  - 📌 9007 小田急｜12-18 15:30｜(November) Monthly Report of Operations (preliminary figures)
  - 📌 9007 小田急｜12-18 15:30｜2026年11月　月次営業概況（速報）に関するお知らせ
  - 📌 4704 トレンド｜12-18 16:15｜Trend Micro Announces Final Terms of Stock Acquisition Rights to be issued as Stock Options
  - 📌 4704 トレンド｜12-18 16:15｜ストックオプション（新株予約権）の発行内容確定に関するお知らせ
  - 📌 3252 地主｜12-18 15:30｜個人投資家向けIRセミナー書き起こし記事（Q＆A含む）公開のお知らせ
  - 📌 6594 ニデック｜12-18 18:00｜Notice Regarding Non-Compliance with Material Standards under the Food Sanitation Act for Subsidiary Ice Maker Pump Components
  - 📌 6594 ニデック｜12-18 18:00｜当社子会社の冷蔵庫製氷機用給水ポンプの一部部品における食品衛生法に基づく材質規格不適合に関するお知らせとお詫びについて
- (d) theme_watch / changepoint_watch の点灯
  - changepoint: 🔔🔔 5136 tripla Co., Ltd.／🔔🔔 4431 Smaregi, Inc.／🔔🔔 593A Tier IV, Inc.／🔔 8704 Traders Holdings Co.,Ltd.／🔔🔔 4187 Osaka Organic Chemical Industry Ltd.／🔔 6080 M&A Capital Partners Co.,Ltd.／🔔 9308 Inui Global Logistics Co., Ltd.
  - theme_watch: 🔔 4418 Japan Data Science Consortium Co Ltd.（saas_naiseika）／🔔 4375 Safie Inc.（saas_naiseika）
- カタリストは日程であって売買理由ではない。跨ぐか手仕舞うかは事前に決める（教訓⑲）
## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-12-17 の提案 95件 → 約定 60・不約定 35・判定不能 0（判定日 2026-12-18）
- 3374 momentum 注文2016 → 約定@2020・終値 1985（-1.73%）
- 6998 momentum 注文3095 → 約定@3105・終値 3045（-1.93%）
- 6570 momentum 注文3450 → 不約定
- 4238 momentum 注文2033 → 約定@2038・終値 2017（-1.03%）
- 5027 momentum 注文623 → 不約定
- 4434 momentum 注文3280 → 約定@3280・終値 3290（+0.30%）
- 6264 momentum 注文1516 → 不約定
- 135A momentum 注文3495 → 不約定
- 3915 momentum 注文2151 → 不約定
- 6387 momentum 注文6750 → 不約定
- 558A momentum 注文6730 → 約定@6740・終値 6770（+0.45%）
- 7409 momentum 注文1176 → 不約定
- 5136 momentum 注文2473 → 約定@2473・終値 2592（+4.81%）
- 618A momentum 注文1754 → 不約定
- 4259 momentum 注文538 → 約定@539・終値 531（-1.48%）
- 8346 reversal 注文750 → 約定@750・終値 746（-0.53%）
- 3186 reversal 注文2457 → 約定@2457・終値 2456（-0.04%）
- 4188 reversal 注文1064.5 → 約定@1064.5・終値 1056.5（-0.75%）
- 5741 reversal 注文1658 → 不約定
- 7550 momentum 注文12255 → 不約定
- 8393 reversal 注文2016 → 約定@2016・終値 1998（-0.89%）
- 4887 reversal 注文1511 → 約定@1511・終値 1524（+0.86%）
- 2782 reversal 注文3595 → 約定@3580・終値 3580（+0.00%）
- 4784 reversal 注文312 → 約定@312・終値 316（+1.28%）
- 3769 reversal 注文7748 → 約定@7746・終値 7800（+0.70%）
- 8233 momentum 注文1976.5 → 約定@1976.5・終値 1956.5（-1.01%）
- 9336 reversal 注文3685 → 約定@3670・終値 3655（-0.41%）
- 3097 momentum 注文5270 → 不約定
- 6460 reversal 注文3171 → 約定@3154・終値 3180（+0.82%）
- 7389 reversal 注文1367 → 約定@1367・終値 1358（-0.66%）
- 8304 reversal 注文2692.5 → 不約定
- 8359 reversal 注文2062 → 不約定
- 8399 reversal 注文2268 → 約定@2268・終値 2254（-0.62%）
- 8600 reversal 注文851 → 約定@851・終値 841（-1.18%）
- 4324 momentum 注文3465 → 不約定
- 4755 reversal 注文572.1 → 約定@572.1・終値 578.3（+1.08%）
- 8698 reversal 注文529 → 約定@529・終値 528（-0.19%）
- 9962 momentum 注文3879 → 不約定
- 9434 momentum 注文244.9 → 約定@244.9・終値 245.9（+0.41%）
- 1961 momentum 注文2765 → 不約定
- 4063 momentum 注文5611 → 約定@5650・終値 5638（-0.21%）
- 9501 momentum 注文490.5 → 約定@491.3・終値 482.9（-1.71%）
- 4062 reversal 注文5935 → 約定@5925・終値 6027（+1.72%）
- 6857 reversal 注文27905 → 不約定
- 8035 reversal 注文8593 → 約定@8593・終値 8606（+0.15%）
- 6981 reversal 注文5598 → 約定@5598・終値 5573（-0.45%）
- 7735 reversal 注文7975 → 約定@7975・終値 7897（-0.98%）
- 6501 reversal 注文5599 → 不約定
- 6146 reversal 注文46810 → 約定@46810・終値 46630（-0.38%）
- 6723 reversal 注文2891.5 → 約定@2891.5・終値 2659.5（-8.02%）
- 9984 reversal 注文4189 → 約定@4189・終値 4229（+0.95%）
- 3407 momentum 注文1593 → 約定@1605・終値 1610（+0.31%）
- 4307 momentum 注文7218 → 約定@7218・終値 7142（-1.05%）
- 4684 momentum 注文6743 → 約定@6743・終値 6791（+0.71%）
- 8802 momentum 注文4141 → 約定@4141・終値 4153（+0.29%）
- 8309 momentum 注文1593.5 → 不約定
- 4716 momentum 注文10875 → 不約定
- 6963 reversal 注文3102 → 約定@3102・終値 3103（+0.03%）
- 5367 reversal 注文1080 → 約定@1080・終値 1068（-1.11%）
- 4005 reversal 注文464.6 → 不約定
- 1605 reversal 注文3218 → 不約定
- 2914 reversal 注文5960 → 約定@5950・終値 5950（+0.00%）
- 4478 reversal 注文2854 → 約定@2854・終値 2855（+0.04%）
- 4689 reversal 注文513.5 → 不約定
- 4680 momentum 注文1524.5 → 不約定
- 9532 momentum 注文5936 → 約定@5958・終値 5980（+0.37%）
- 7581 reversal 注文8280 → 約定@8140・終値 8110（-0.37%）
- 3563 momentum 注文4903 → 約定@4903・終値 4935（+0.65%）
- 9022 reversal 注文4346 → 約定@4346・終値 4366（+0.46%）
- 7995 momentum 注文6450 → 不約定
- 4027 momentum 注文2454 → 約定@2454・終値 2444（-0.41%）
- 4587 momentum 注文964 → 不約定
- 3252 momentum 注文2850 → 約定@2870・終値 2884（+0.49%）
- 2429 momentum 注文3000 → 約定@3000・終値 3010（+0.33%）
- 3479 momentum 注文2019 → 約定@2019・終値 2031（+0.59%）
- 4888 momentum 注文455 → 約定@458・終値 444（-3.06%）
- 9279 momentum 注文2244 → 約定@2244・終値 2257（+0.58%）
- 1860 momentum 注文1501 → 約定@1505・終値 1502（-0.20%）
- 8253 momentum 注文4667 → 約定@4699・終値 4732（+0.70%）
- 8103 momentum 注文989 → 不約定
- 4994 oshime 注文3235.5 → 約定@3235.5・終値 3255（+0.60%）
- 3864 oshime 注文1244.3 → 不約定
- 153A oshime 注文2268.4 → 不約定
- 4343 oshime 注文3160 → 不約定
- 9824 oshime 注文7030.6 → 不約定
- 150A reversal 注文787 → 約定@787・終値 818（+3.94%）
- 4431 reversal 注文2929 → 不約定
- 6184 reversal 注文545 → 約定@545・終値 554（+1.65%）
- 3845 reversal 注文281 → 約定@274・終値 282（+2.92%）
- 8541 reversal 注文2586 → 約定@2586・終値 2568（-0.70%）
- 6254 changepoint 注文2363 → 不約定
- 6866 changepoint 注文8880 → 不約定
- 4368 changepoint 注文2912 → 約定@2912・終値 2931（+0.65%）
- 6136 changepoint 注文3358 → 不約定
- 546A changepoint 注文2170 → 約定@2170・終値 2153（-0.78%）
## 模擬テンプレ
```
# base_day 2026-12-18 ／ 提案65件
# 使い方: 参戦する0〜3銘柄の行だけをコピーし、｜の後ろに参戦理由を書いてポジション株PJへ送る。
# 選ばなかった行は送らなくてよい（全行に理由を書く必要はない）。見送りは末尾の1行で足りる。
# 特定銘柄を理由つきで見送る場合のみ『模擬 見送り {code} ｜{理由}』を送る。
模擬 4434 kenmo_momentum 逆指値3305 SL3102 単元100 ｜
模擬 7047 kenmo_momentum 逆指値1299 SL1220.1 単元100 ｜
模擬 5136 kenmo_momentum 逆指値2614 SL2456.2 単元100 ｜
模擬 4743 kenmo_momentum 逆指値1596 SL1499.3 単元100 ｜
模擬 1960 kenmo_newhigh 逆指値1961 SL1842.4 単元100 ｜
模擬 7261 choruko_reversal 指値991.5 SL970.4 単元100 ｜
模擬 7545 choruko_reversal 指値1759 SL1726 単元100 ｜
模擬 3279 choruko_reversal 指値127700 SL119400 単元1 ｜
模擬 2726 choruko_reversal 指値1350 SL1325 単元100 ｜
模擬 6412 choruko_reversal 指値1953 SL1921 単元100 ｜
模擬 3349 choruko_reversal 指値5787 SL5681 単元100 ｜
模擬 7956 choruko_reversal 指値2219.5 SL2198 単元100 ｜
模擬 8966 choruko_reversal 指値119900 SL116200 単元1 ｜
模擬 3880 choruko_reversal 指値975 SL961 単元100 ｜
模擬 4967 choruko_reversal 指値6092 SL6044 単元100 ｜
模擬 9166 choruko_reversal 逆指値443 SL401 単元100 ｜
模擬 9433 ai_momentum 逆指値2879 SL2705.3 単元100 ｜
模擬 9432 ai_reversal 指値176.2 SL172.1 単元100 ｜
模擬 3407 sr_momentum 逆指値1612 SL1514.3 単元100 ｜
模擬 7832 sr_momentum 逆指値7172 SL6732.3 単元100 ｜
模擬 4452 sr_momentum 逆指値4122 SL3870 単元100 ｜
模擬 4568 sr_momentum 逆指値2981 SL2801.2 単元100 ｜
模擬 9020 sr_momentum 逆指値4018 SL3772.2 単元100 ｜
模擬 9201 sr_momentum 逆指値3664 SL3439.5 単元100 ｜
模擬 8766 sr_momentum 逆指値563.5 SL528.8 単元100 ｜
模擬 5401 sr_reversal 指値673.7 SL664 単元100 ｜
模擬 4661 sr_reversal 指値3526 SL3432 単元100 ｜
模擬 7203 sr_reversal 指値3314 SL3250 単元100 ｜
模擬 8795 sr_reversal 指値4591 SL4328 単元100 ｜
模擬 3382 sr_reversal 指値2189 SL2149.5 単元100 ｜
模擬 4689 sr_reversal 指値524.6 SL502.8 単元100 ｜
模擬 3197 dm_momentum 逆指値3728 SL3499.6 単元100 ｜
模擬 9861 dm_momentum 逆指値4938 SL4637 単元100 ｜
模擬 8804 dm_momentum 逆指値3422 SL3212 単元100 ｜
模擬 2809 dm_momentum 逆指値4709 SL4421.8 単元100 ｜
模擬 3087 dm_momentum 逆指値4265 SL4004.4 単元100 ｜
模擬 2801 dm_momentum 逆指値1779.5 SL1671.8 単元100 ｜
模擬 2670 dm_momentum 逆指値3275 SL3073.8 単元100 ｜
模擬 9042 dm_momentum 逆指値5023 SL4712.2 単元100 ｜
模擬 4912 dm_momentum 逆指値2357.5 SL2215.1 単元100 ｜
模擬 9602 dm_momentum 逆指値1877 SL1763.4 単元100 ｜
模擬 2502 dm_reversal 指値1791.5 SL1757.5 単元100 ｜
模擬 3003 dm_reversal 指値1941.5 SL1916.5 単元100 ｜
模擬 9064 dm_reversal 指値2358 SL2317.5 単元100 ｜
模擬 2503 dm_reversal 指値3031 SL2976.5 単元100 ｜
模擬 9887 dm_reversal 指値5320 SL5260 単元100 ｜
模擬 9936 dm_reversal 指値2915 SL2881 単元100 ｜
模擬 2678 granville_tenkan 逆指値1253 SL1176.9 単元100 ｜
模擬 3479 granville_tenkan 逆指値2032 SL1909.1 単元100 ｜
模擬 1925 granville_tenkan 逆指値2292.5 SL2154 単元100 ｜
模擬 1928 granville_tenkan 逆指値3219 SL3021.2 単元100 ｜
模擬 7988 granville_tenkan 逆指値2548 SL2394.2 単元100 ｜
模擬 8801 granville_tenkan 逆指値1558 SL1463.6 単元100 ｜
模擬 8253 granville_tenkan 逆指値4738 SL4449 単元100 ｜
模擬 9890 granville_tenkan 逆指値1441 SL1353.6 単元100 ｜
模擬 3864 granville_oshime 指値1246 SL1240.7 単元100 ｜
模擬 4919 granville_oshime 指値3780 SL3762.4 単元100 ｜
模擬 456A granville_oshime 指値1852 SL1843.4 単元100 ｜
模擬 3661 granville_oshime 指値939 SL934.5 単元100 ｜
模擬 338A granville_oshime 指値3745 SL3729.1 単元100 ｜
模擬 7504 granville_oshime 指値5700 SL5680 単元100 ｜
模擬 8163 granville_oshime 指値2023 SL2013.5 単元100 ｜
模擬 8179 granville_oshime 指値1686 SL1677.9 単元100 ｜
模擬 150A granville_rebound 指値818 SL676 単元100 ｜
模擬 6184 granville_rebound 指値554 SL534 単元100 ｜
模擬 見送り ｜
```
## PASS内訳
- PASS 97件 = 提案 65件（✅即時可48／⏳待機・確認足待ち2／⏸位置不適15／⏸トラップ疑い0） + 常駐観測（提案なし）3件 + 除外 29件（型不一致10（うち十字線0）/材料後出し4/鮮度切れ14/その他1）
- 除外 4771 F&M Co., Ltd.｜⛔提案なし(材料後出し)
- 除外 7747 アサヒインテック｜⛔提案なし(手法ブランチ不明)
- 除外 9007 Odakyu Electric Railway Co., Ltd.｜⛔提案なし(材料後出し)
- 除外 3397 トリドールホールディングス｜⛔型不一致(既に支持帯以下)
- 除外 4704 トレンドマイクロ｜⛔提案なし(材料後出し)
- 除外 3252 JINUSHI Co.,Ltd.｜⛔提案なし(材料後出し)
- 除外 4417 Global Security Experts Inc.｜⛔型不一致(既に支持帯以下)
- 除外 6238 FURYU CORP.｜⛔型不一致(既に支持帯以下)
- 除外 7085 Curves Holdings Co., Ltd.｜⛔型不一致(既に支持帯以下)
- 除外 8200 Ringer Hut Co., Ltd.｜⛔型不一致(既に支持帯以下)
- 除外 8153 Mos Food Services, Inc.｜⛔型不一致(既に支持帯以下)
- 除外 9470 Gakken Holdings Co., Ltd.｜⛔型不一致(既に支持帯以下)
- 除外 436A CyberSolutions, Inc.｜⛔型不一致(既に支持帯以下)
- 除外 3182 Oisix Inc.｜⛔型不一致(既に支持帯以下)
- 除外 7616 Colowide Co., Ltd.｜⛔型不一致(既に支持帯以下)
- 鮮度切れ（コード(nom_age)）: 9303(16) 9627(11) 7157(12) 2229(17) 3048(11) 2001(16) 2432(11) 3765(12) 2326(21) 5133(11) 2664(19) 9104(20) 3377(15) 4493(20)
- 常駐観測（提案なし）: 6594 3289 4519
## 5手法銘柄
- 3374 Naigai Tec Corporation｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値1,985｜💰18.4万円｜—｜⚠日程不明
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値1,168｜💰12.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値3,045｜💰29.1万円｜—｜⚠日程不明
- 6570 Kyowa Corporation Co. Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値3,500｜💰36.3万円｜—｜⚠日程不明
- 7480 Suzuden Corporation｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,750｜💰36.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6862 Minato Holdings Inc.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜終値3,080｜💰28.1万円｜—｜⚠日程不明 ⚡材料後出し
- 4238 Miraial Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値2,017｜💰18.9万円｜—｜⚠日程不明
- 5027 AnyMind Group Inc.｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値620｜💰6.3万円｜—｜⚠日程不明
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,550｜💰33.6万円｜—｜⚠日程不明
- 4434 Serverworks Co., Ltd.｜kenmo_momentum｜🚀確変｜⚪妥当｜PASS｜終値3,290｜💰32.9万円｜逆指値3305（上限3338.1）SL3102・乖離+0.5%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残16営業日)
  > 📌【業態】アマゾンのクラウド「AWS」に特化。インフラ基盤構築、リセール、保守・運用代行。
  > 📌【いま】終値3,290円・直近5日+10.51%（材料未確認）
  > 📌【調子】🚀確変（11/13）
  > 📌【水準】⚪妥当（3.0/7）— PER15.92倍・PEG0.112・52週99.4% ／ 💰単元32.9万円
  > 📌【戦略】当日高値超えの逆指値3305円で順張り参戦を検討。上限3338.1円・SL3102円目安
- 3475 Good Com Asset Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,027｜💰10.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,527｜💰14.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⏰決算 12/25(残5営業日) ⚡材料後出し
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,214｜💰11.8万円｜—｜⚠日程不明
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,450｜💰32.9万円｜—｜📋カルテ窓 01/14(残16営業日)
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,132｜💰21.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/14(残16営業日)
- 212A FIT EASY Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,415｜💰29.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4286 CL Holdings Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,927｜💰17.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,145｜💰30.9万円｜—｜⚠日程不明
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,620｜💰15.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 🎯2手法一致｜🎯
- 147A SORACOM,INC.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,093｜💰10.3万円｜—｜⚠日程不明
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値523｜💰5.3万円｜—｜⚠日程不明
- 9211 f-code Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,048｜💰10.5万円｜—｜⚠日程不明
- 286A EUCALIA Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値765｜💰8.0万円｜—｜⚠日程不明
- 4377 Ｇ－ワンキャリア｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,577｜💰25.3万円｜—｜⚠日程不明
- 146A Columbia Works Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値2,996｜💰30.1万円｜—｜⚠日程不明 ⚡材料後出し
- 7047 PORT INC.｜kenmo_momentum｜🔥絶好調｜💎割安｜PASS｜終値1,297｜💰13.0万円｜逆指値1299（上限1312）SL1220.1・乖離+0.2%｜⏸位置不適(52週 14.9%)｜⚠日程不明
  > 📌【業態】サービス業
  > 📌【いま】終値1,297円・直近5日+12.10%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）
  > 📌【水準】💎割安（7.0/7）— PER5.14倍・PEG0.159・52週14.9% ／ 💰単元13.0万円
  > 📌【戦略】当日高値超えの逆指値1299円で順張り参戦を検討。上限1312円・SL1220.1円目安
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,653｜💰17.2万円｜—｜⚠日程不明 ⚡材料後出し
- 4771 F&M Co., Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜PASS｜終値3,330｜💰33.3万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 上振れ 68.0% ⚡材料後出し
  > 📌【業態】中小企業向け管理等のサービス、士業向け支援サービスを展開。生保記帳代行も。
  > 📌【いま】終値3,330円・直近5日+8.82%・📌三菱UFJ銀行の法人向けデジタル金融サービス「BizMO」利用企業に「F&M Club for BizMO」を提供へ
  > 📌【調子】🔥絶好調（8/13）
  > 📌【水準】⚪妥当（4.0/7）— PER14.29倍・PEG0.486・52週99.2% ／ 💰単元33.3万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 4053 Sun Asterisk, Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値580｜💰6.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値811｜💰8.5万円｜—｜⚠日程不明
- 4058 Toyokumo, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,066｜💰21.2万円｜—｜⚠日程不明
- 6387 SAMCO, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値6,950｜💰62.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 558A SQUEEZE Inc.｜kenmo_momentum｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値6,770｜💰67.4万円｜—｜⚠日程不明
- 7678 ASAKUMA CO.,LTD.｜kenmo_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値4,765｜💰47.2万円｜—｜⚠日程不明
- 8151 TOYO Corporation｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,882｜💰18.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,211｜💰11.2万円｜—｜⚠日程不明
- 9560 PROGRIT, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,007｜💰10.3万円｜—｜📋カルテ窓 01/14(残16営業日)
- 4441 Tobila Systems, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,436｜💰15.1万円｜—｜⚠日程不明
- 5136 tripla Co.,Ltd.｜kenmo_momentum｜⚡好調｜⚪妥当｜PASS｜終値2,592｜💰25.9万円｜逆指値2614（上限2640.1）SL2456.2・乖離+0.8%｜✅即時可｜⚠日程不明
  > 📌【業態】宿泊予約システムや会話ツールのAIチャットボットシステム提供。決済システムも。アジアに拡大。
  > 📌【いま】終値2,592円・直近5日+2.65%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】⚪妥当（3.0/7）— PER15.38倍・PEG1.27・52週86.3% ／ 💰単元25.9万円
  > 📌【戦略】当日高値超えの逆指値2614円で順張り参戦を検討。上限2640.1円・SL2456.2円目安
- 3798 ULS Group Incorporated｜kenmo_momentum｜✅順調｜💎割安｜FAIL_INSEN｜終値523｜💰5.3万円｜—｜⚠日程不明
- 4743 ITFOR Inc.｜kenmo_momentum｜✅順調｜💎割安｜PASS｜終値1,594｜💰15.9万円｜逆指値1596（上限1612）SL1499.3・乖離+0.1%｜⏸位置不適(52週 28.4%)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.4%
  > 📌【業態】未取得（次回以降に取得）
  > 📌【いま】終値1,594円・直近5日+2.05%（材料未確認）
  > 📌【調子】✅順調（4/13）— ⚠進捗遅れ・⚠下期依存
  > 📌【水準】💎割安（6.0/7）— PER12.43倍・PEG0.596・52週28.4% ／ 💰単元15.9万円
  > 📌【戦略】当日高値超えの逆指値1596円で順張り参戦を検討。上限1612円・SL1499.3円目安
- 618A KOMPEITO Inc.｜kenmo_momentum｜取得不可｜💎割安｜FAIL_UWAHIGE｜終値1,720｜💰15.6万円｜—｜📋カルテ窓 01/14(残16営業日)
- 4259 ExaWizards Inc.｜kenmo_momentum｜取得不可｜⚪妥当｜FAIL_INSEN｜終値531｜💰4.9万円｜—｜⚠日程不明
- 1960 Sanyo Engineering & Construction Inc.｜kenmo_newhigh｜⚡好調｜⚪妥当｜PASS｜終値1,960｜💰19.6万円｜逆指値1961（上限1980.6）SL1842.4・乖離+0.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 62.5%
  > 📌【業態】独立系の電気工事大手。電力・民間・公共に展開。海外工事でも実績。
  > 📌【いま】終値1,960円・直近5日+11.43%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 質注意・⚠下期依存
  > 📌【水準】⚪妥当（4.0/7）— PER9.71倍・PEG0.718・52週100.0% ／ 💰単元19.6万円
  > 📌【戦略】当日高値超えの逆指値1961円で順張り参戦を検討。上限1980.6円・SL1842.4円目安
- 3560 ほぼ日｜kenmo_newhigh｜—｜—｜FAIL_INSEN｜終値6,270｜💰—｜—｜📋カルテ窓 01/13(残15営業日)
- 4175 ＣＯＬＹ｜kenmo_newhigh｜—｜—｜FAIL_INSEN｜終値2,999｜💰—｜—｜⚠日程不明
- 7685 BuySell Technologies Co., Ltd.｜choruko_reversal｜🚀確変｜💎割安｜FAIL_INSEN｜終値1,951｜💰19.0万円｜—｜⚠日程不明
- 8336 Musashino Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,200｜💰21.8万円｜—｜⚠日程不明
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値746｜💰7.4万円｜—｜⚠日程不明
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値5,960｜💰60.7万円｜—｜📋カルテ窓 01/14(残16営業日)
- 5741 UACJ Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,677｜💰16.3万円｜—｜⚠日程不明
- 6474 Nachi-Fujikoshi Corp.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,052｜💰9.8万円｜—｜📋カルテ窓 01/14(残16営業日)
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,456｜💰24.3万円｜—｜📋カルテ窓 01/05(残10営業日)
- 4188 三菱ケミカルグループ｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,056.5｜💰10.5万円｜—｜⚠日程不明
- 6914 OPTEX GROUP Company Limited｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値3,065｜💰29.7万円｜—｜⚠日程不明
- 7261 Mazda Motor Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜PASS｜終値991.5｜💰9.9万円｜終値指値991.5 SL970.4｜✅即時可｜⚠日程不明
  > 📌【業態】自動車メーカー中堅。輸出比率高い。独自技術に特徴。トヨタと資本提携。
  > 📌【いま】終値991.5円・直近5日-1.00%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）
  > 📌【水準】💎割安（7.0/7）— PER6.95倍・PEG0.325・52週5.0% ／ 💰単元9.9万円
  > 📌【戦略】当日終値991.5円の指値で反転を取りにいく。SL970.4円（直近5日安値）
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,300｜💰23.1万円｜—｜⚠日程不明
- 7550 ゼンショーホールディングス｜choruko_reversal｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値12,100｜💰121.6万円｜—｜⚠日程不明
- 4061 Denka Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値3,071｜💰29.6万円｜—｜⚠日程不明
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,998｜💰19.8万円｜—｜⚠日程不明
- 3116 Toyota Boshoku Corp.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値2,066.5｜💰21.0万円｜—｜⚠日程不明
- 4887 SAWAI GROUP HOLDINGS Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,524｜💰15.0万円｜—｜⚠日程不明
- 7545 Nishimatsuya Chain Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜PASS｜終値1,759｜💰17.6万円｜終値指値1759 SL1726｜✅即時可｜⏰決算 12/25(残5営業日) 📐進捗 遅れ -10.2%
  > 📌【業態】ベビー・子供用品専門店を全国展開。低価格戦略、PB商品充実。EC拡大へ。
  > 📌【いま】終値1,759円・直近5日-0.57%（材料未確認）
  > 📌【調子】⚡好調（6/13）— ⚠進捗遅れ
  > 📌【水準】💎割安（6.0/7）— PER12.51倍・PEG0.543・52週5.9% ／ 💰単元17.6万円
  > 📌【戦略】当日終値1759円の指値で反転を取りにいく。SL1726円（直近5日安値）
- 1968 Taihei Dengyo Kaisha, Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,340｜💰23.1万円｜—｜⚠日程不明
- 8919 KATITAS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,739｜💰27.4万円｜—｜⚠日程不明
- 2782 Seria Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,580｜💰36.5万円｜—｜📑TOPIX新規採用（10/30 組入） ⚠日程不明
- 4633 Sakata Inx Corp.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,472｜💰24.7万円｜—｜⚠日程不明
- 9069 SENKO Group Holdings Co.Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,110｜💰21.7万円｜—｜⚠日程不明
- 9621 CTI Engineering Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,205｜💰30.2万円｜—｜⚠日程不明
- 8022 Mizuno Corporation｜choruko_reversal｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値3,870｜💰41.2万円｜—｜⚠日程不明
- 6432 Takeuchi Mfg.Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値6,900｜💰67.8万円｜—｜📋カルテ窓 01/13(残15営業日)
- 4784 GMO internet,Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値316｜💰3.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7564 Workman Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,905｜💰50.2万円｜—｜📑TOPIX新規採用（10/30 組入） ⚠日程不明
- 9536 SAIBU GAS HOLDINGS CO. LTD.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,688｜💰28.2万円｜—｜⚠日程不明
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値7,800｜💰76.2万円｜—｜⚠日程不明
- 8233 Takashimaya Company, Limited｜choruko_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値1,956.5｜💰20.3万円｜—｜⏰決算 12/25(残5営業日)
- 6877 Obara Group Incorporated｜choruko_reversal｜⚡好調｜⏸判定不能（時価総額不整合）｜FAIL_INSEN｜終値6,380｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3291 Iida Group Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,870.5｜💰19.1万円｜—｜⚠日程不明
- 4272 Nippon Kayaku Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,856｜💰18.5万円｜—｜⚠日程不明
- 8923 Tosei Corporation｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,681｜💰17.3万円｜—｜📋カルテ窓 01/13(残15営業日)
- 3279 Activia Properties, Inc.｜choruko_reversal｜✅順調｜⚪妥当｜PASS｜終値127,700｜💰12.8万円｜終値指値127700 SL119400｜✅即時可｜📋カルテ窓 01/18(残18営業日)
  > 📌【業態】東急不動産系の複合型リート。都市型商業施設、東京オフィスを重点的に投資。
  > 📌【いま】終値127,700円・直近5日+6.95%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】⚪妥当（4.2/7）— PER35.15倍・PEG2.1・52週31.4% ／ 💰単元12.8万円
  > 📌【戦略】当日終値127700円の指値で反転を取りにいく。SL119400円（直近5日安値）
- 4975 JCU Corporation｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜終値5,380｜💰52.2万円｜—｜⚠日程不明
- 6080 M&A Capital Partners Co. Ltd.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜終値4,235｜💰43.2万円｜—｜⚠日程不明 ⚡材料後出し
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値3,655｜💰36.6万円｜—｜⚠日程不明
- 9024 Seibu Holdings, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,367｜💰36.9万円｜—｜⚠日程不明
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜PASS｜終値1,350｜💰13.5万円｜終値指値1350 SL1325｜✅即時可｜📋カルテ窓 01/12(残14営業日)
  > 📌【業態】10-20代向けファッション衣料、雑貨で多ブランド展開。雑貨店「3コインズ」が拡大。
  > 📌【いま】終値1,350円・直近5日-0.30%（材料未確認）
  > 📌【調子】✅順調（3/13）— ⚠減速
  > 📌【水準】🟢値頃（5.0/7）— PER12.30倍・PEG1.47・52週4.4% ／ 💰単元13.5万円
  > 📌【戦略】当日終値1350円の指値で反転を取りにいく。SL1325円（直近5日安値）
- 1662 Japan Petroleum Exploration Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値1,465｜💰14.7万円｜—｜⚠日程不明
- 6412 Heiwa Holdings Inc.｜choruko_reversal｜✅順調｜⚪妥当｜PASS｜終値1,953｜💰19.5万円｜終値指値1953 SL1921｜✅即時可｜⚠日程不明 📐進捗 遅れ -30.0%
  > 📌【業態】パチンコ、パチスロ機大手。開発力に定評。傘下にゴルフ場運営のアコーディア、PGM。
  > 📌【いま】終値1,953円・直近5日-0.26%（材料未確認）
  > 📌【調子】✅順調（3/13）— ⚠減速・⚠進捗遅れ
  > 📌【水準】⚪妥当（4.0/7）— PER9.49倍・PEG0.77・52週40.0% ／ 💰単元19.5万円
  > 📌【戦略】当日終値1953円の指値で反転を取りにいく。SL1921円（直近5日安値）
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜PASS｜終値5,787｜💰57.9万円｜終値指値5787 SL5681｜✅即時可｜📋カルテ窓 01/12(残14営業日)
  > 📌【業態】九州地盤にドラッグストアを展開。郊外型大型店、食品や低価格戦略が強み。
  > 📌【いま】終値5,787円・直近5日-0.31%（材料未確認）
  > 📌【調子】✅順調（3/13）— 質注意
  > 📌【水準】🟡やや割高（2.8/7）— PER14.94倍・PEG6.14・52週7.2% ／ 💰単元57.9万円
  > 📌【戦略】当日終値5787円の指値で反転を取りにいく。SL5681円（直近5日安値）
- 3097 The Monogatari Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,200｜💰52.1万円｜—｜⚠日程不明
- 4095 Nihon Parkerizing Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値1,800｜💰17.1万円｜—｜⚠日程不明
- 9303 Sumitomo Warehouse Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜PASS｜終値3,815｜💰38.1万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 📐進捗 上振れ 17.0%
  > 📌【業態】倉庫大手で総合物流を志向。海運子会社売却で物流、不動産賃貸に集中。
  > 📌【いま】終値3,815円・直近5日+0.79%（材料未確認）
  > 📌【調子】✅順調（3/13）
  > 📌【水準】🟡やや割高（2.0/7）— PER16.68倍・PEG9.03・52週38.2% ／ 💰単元38.1万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 4776 Cybozu, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,478｜💰25.9万円｜—｜⚠日程不明
- 7956 Pigeon Corporation｜choruko_reversal｜✅順調｜🔴過熱｜PASS｜終値2,219.5｜💰22.2万円｜終値指値2219.5 SL2198｜✅即時可｜⚠日程不明
  > 📌【業態】育児用品最大手。小物に強み。マタニティ・介護用品や保育事業も。中国が拡大。
  > 📌【いま】終値2,219.5円・直近5日-2.42%（材料未確認）
  > 📌【調子】✅順調（3/13）
  > 📌【水準】🔴過熱（1.0/7）— PER29.01倍・PEG8.46・52週71.6% ／ 💰単元22.2万円
  > 📌【戦略】当日終値2219.5円の指値で反転を取りにいく。SL2198円（直近5日安値）
- 4043 Tokuyama Corporation｜choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値3,777｜💰37.0万円｜—｜⚠日程不明
- 8966 HEIWA REAL ESTATE REIT Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜PASS｜終値119,900｜💰12.0万円｜終値指値119900 SL116200｜✅即時可｜📋カルテ窓 01/18(残18営業日)
  > 📌【業態】東京都区内の中規模オフィスビルや住宅などに投資。運用:平和不動産系。
  > 📌【いま】終値119,900円・直近5日+3.36%（材料未確認）
  > 📌【調子】➖横ばい（2/13）
  > 📌【水準】🟡やや割高（2.8/7）— PER27.65倍・PEG10.6・52週12.5% ／ 💰単元12.0万円
  > 📌【戦略】当日終値119900円の指値で反転を取りにいく。SL116200円（直近5日安値）
- 9627 Ain Holdings Inc.｜choruko_reversal｜➖横ばい｜🟡やや割高｜PASS｜終値5,930｜💰59.3万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 📌【業態】調剤薬局首位。大型店を全国展開。女性向けドラッグストアも。雑貨フランフラン買収。
  > 📌【いま】終値5,930円・直近5日+5.33%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 質注意・⚠減速
  > 📌【水準】🟡やや割高（2.8/7）— PER13.92倍・PEG2.49・52週52.0% ／ 💰単元59.3万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値2,806.5｜💰28.6万円｜—｜⚠日程不明
- 3099 三越伊勢丹ホールディングス｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値1,641.5｜💰17.8万円｜—｜⚠日程不明
- 6463 TPR Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値1,437｜💰14.3万円｜—｜⚠日程不明
- 9843 ニトリホールディングス｜choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,348｜💰33.4万円｜—｜⚠日程不明
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,819｜💰29.4万円｜—
- 3880 Daio Paper Corporation｜choruko_reversal｜🔻悪化｜⚪妥当｜PASS｜終値975｜💰9.8万円｜終値指値975 SL961｜✅即時可｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】総合製紙大手。家庭用で首位級。新聞用、板紙に強み。北越コーポの持分会社。
  > 📌【いま】終値975円・直近5日-2.01%（材料未確認）
  > 📌【調子】🔻悪化（1/13）— 質注意
  > 📌【水準】⚪妥当（3.0/7）— PER12.53倍・PEG—・52週23.4% ／ 💰単元9.8万円
  > 📌【戦略】当日終値975円の指値で反転を取りにいく。SL961円（直近5日安値）
- 3086 J.フロント リテイリング｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値2,911｜💰29.4万円｜—｜⏰決算 12/25(残5営業日)
- 6460 Sega Sammy Holdings Inc.｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値3,180｜💰32.2万円｜—｜⚠日程不明
- 9008 Keio Corporation｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値719.8｜💰7.4万円｜—｜⚠日程不明
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal｜🔻悪化｜🟡やや割高｜PASS｜終値6,092｜💰60.9万円｜終値指値6092 SL6044｜✅即時可｜⚠日程不明 📐進捗 遅れ -19.3% ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】芳香剤最大手。家庭用品を製造販売。医薬品・医療機器や健康食品も展開。
  > 📌【いま】終値6,092円・直近5日-0.68%（材料未確認）
  > 📌【調子】🔻悪化（0/13）— 質注意・⚠減速・⚠進捗遅れ
  > 📌【水準】🟡やや割高（2.8/7）— PER45.29倍・PEG—・52週39.8% ／ 💰単元60.9万円
  > 📌【戦略】当日終値6092円の指値で反転を取りにいく。SL6044円（直近5日安値）
- 7821 Maeda Kosen Co., Ltd.｜choruko_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値1,902｜💰19.3万円｜—｜⚠日程不明
- 7381 CCI Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値881｜💰8.8万円｜—｜⚠日程不明
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,358｜💰13.6万円｜—｜⚠日程不明
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜終値1,154｜💰11.4万円｜—｜⚠日程不明
- 8304 Aozora Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,718｜💰26.9万円｜—｜⚠日程不明
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値2,067｜💰20.4万円｜—｜⚠日程不明
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,254｜💰22.2万円｜—｜⚠日程不明
- 9166 GENDA Inc.｜choruko_reversal｜取得不可｜💎割安｜PASS_DOJI｜終値434｜💰4.3万円｜逆指値443（上限447.4）SL401・乖離+2.1%｜⏳確認足待ち｜⚠日程不明 ⚠市場に劣後 RS20 -37.6pt
  > 📌【業態】「GiGO」ブランドを主としたアミューズメント施設の運営。M&Aで成長。
  > 📌【いま】終値434円・直近5日-20.80%・📌“『モンスターハンターワイルズ』”のぬいぐるみを北米拠点にて展開開始
  > 📌【調子】取得不可（—/13）
  > 📌【水準】💎割安（6.0/7）— PER—倍・PEG—・52週6.8% ／ 💰単元4.3万円
  > 📌【戦略】当日高値超えの逆指値443円で順張り参戦を検討。上限447.4円・SL401円目安
- 4324 Dentsu Group Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値3,367｜💰35.1万円｜—｜⚠日程不明
- 5831 Shizuoka Financial Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜🟢値頃｜FAIL_INSEN｜終値2,803｜💰31.1万円｜—｜⚠日程不明
- 6141 DMG MORI CO., LTD.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値2,660.5｜💰24.9万円｜—｜⚠日程不明
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値841｜💰8.4万円｜—｜⚠日程不明
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値1,180｜💰11.8万円｜—｜⚠日程不明
- 8544 Keiyo Bank, Ltd.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値1,890｜💰26.5万円｜—｜⚠日程不明
- 319A Next Generation Technology Group, Inc.｜choruko_reversal｜取得不可｜🟡やや割高｜FAIL_INSEN｜終値18,730｜💰165.1万円｜—｜⚠日程不明
- 2433 Hakuhodo Dy Holdings Incorporated｜choruko_reversal｜—｜—｜FAIL_UWAHIGE｜終値1,241.5｜💰—｜—｜⚠日程不明 🎯2手法一致｜🎯
- 4506 Sumitomo Pharma Co.Ltd.｜choruko_reversal｜—｜—｜FAIL_UWAHIGE｜終値1,785.5｜💰—｜—｜⚠日程不明
- 4527 Rohto Pharmaceutical Co., Ltd.｜choruko_reversal｜—｜—｜FAIL_INSEN｜終値2,520｜💰—｜—｜⚠日程不明
- 4751 CyberAgent Incorporated｜choruko_reversal｜—｜—｜FAIL_INSEN｜終値1,226｜💰—｜—｜⚠日程不明 ⚡材料後出し
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値578.3｜💰5.6万円｜—｜⚠日程不明
- 7157 Lifenet Insurance Company｜choruko_reversal｜取得不可｜⏸判定不能｜PASS｜終値1,151｜💰11.5万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明
  > 📌【業態】インターネット専業生保の草分け。簡素化、割安な保険料に特色。KDDIと提携。
  > 📌【いま】終値1,151円・直近5日+0.35%（材料未確認）
  > 📌【調子】取得不可（—/13）— ⚠減速
  > 📌【水準】⏸判定不能（—/7）— PER11.28倍・PEG—・52週2.5% ／ 💰単元11.5万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 7337 Hirogin Holdings, Inc.｜choruko_reversal｜—｜—｜FAIL_INSEN｜終値1,927.5｜💰—｜—｜⚠日程不明 ⚡材料後出し
- 8358 Suruga Bank Ltd.｜choruko_reversal｜—｜—｜FAIL_INSEN｜終値2,292｜💰—｜—｜⚠日程不明
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可｜⏸判定不能｜FAIL_INSEN｜終値674｜💰6.7万円｜—｜⚠日程不明
- 8698 Monex Group, Inc.｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値528｜💰5.2万円｜—｜⚠日程不明
- 3131 Shinden Hightex Corp.｜stf_kakuhen｜🚀確変｜💎割安｜FAIL_INSEN｜終値7,960｜💰72.5万円｜—｜⚠日程不明
- 9308 乾汽船｜stf_kakuhen｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値2,160｜💰20.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 446A Northsand, Inc.｜stf_kakuhen｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,200｜💰30.6万円｜—｜⚠日程不明
- 3994 マネーフォワード｜stf_kakuhen｜🔥絶好調｜🟡やや割高｜FAIL_UWAHIGE｜終値6,009｜💰58.6万円｜—｜📋カルテ窓 01/14(残16営業日)
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜PASS｜終値4,094｜💰40.9万円｜⛔提案なし(手法ブランチ不明)｜⚠日程不明 📐進捗 遅れ -35.4%
  > 📌【業態】医療用器具を製造。カテーテル治療用ガイドワイヤなど。産業用ワイヤも。海外生産。
  > 📌【いま】終値4,094円・直近5日+0.54%（材料未確認）
  > 📌【調子】⚡好調（5/13）— ⚠進捗遅れ
  > 📌【水準】🔴過熱（1.0/7）— PER28.71倍・PEG1.75・52週77.9% ／ 💰単元40.9万円
  > 📌【戦略】発注対象外（⛔提案なし(手法ブランチ不明)）
- 9434 ソフトバンク｜stf_kakuhen｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値245.9｜💰2.5万円｜—｜⚠日程不明
## 🔭スキャン由来銘柄（AI特需・SR・内需・アンソロ）
- 波: 📡エネマネ・計量・❄️冷却・空調・🌐光通信・🔬基板・素材・🏢大型・指数寄与／25MA 上回り率 📡エネマネ・計量 100.0%・❄️冷却・空調 83.3%・🌐光通信 90.9%・🔬基板・素材 85.7%・🏢大型・指数寄与 89.7%
- 1961 三機工業｜ai_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,760｜💰26.0万円｜—｜⚠日程不明
- 1969 Takasago Thermal Engineering Co., Ltd.｜ai_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値4,819｜💰46.7万円｜—｜⚠日程不明
- 4063 信越化学工業｜ai_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,638｜💰53.8万円｜—｜⚠日程不明
- 1980 ダイダン｜ai_momentum｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値3,870｜💰36.5万円｜—｜⚠日程不明
- 6505 東洋電機製造｜ai_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,235｜💰32.0万円｜—｜📋カルテ窓 01/13(残15営業日)
- 6367 ダイキン工業｜ai_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値23,285｜💰234.2万円｜—｜⚠日程不明
- 6861 キーエンス｜ai_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値15,380｜💰146.8万円｜—｜⚠日程不明
- 9433 KDDI｜ai_momentum｜取得不可｜⏸判定不能｜PASS｜終値2,878｜💰28.8万円｜逆指値2879（上限2907.8）SL2705.3・乖離+0.0%｜✅即時可｜⚠日程不明
  > 📌【業態】総合通信会社。携帯「au」ブランド主体にライフデザイン事業。パートナー企業と連携。
  > 📌【いま】終値2,878円・直近5日+0.58%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER14.50倍・PEG—・52週61.3% ／ 💰単元28.8万円
  > 📌【戦略】当日高値超えの逆指値2879円で順張り参戦を検討。上限2907.8円・SL2705.3円目安
- 9501 東京電力ホールディングス｜ai_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値482.9｜💰4.6万円｜—｜⚠日程不明
- 6834 精工技研｜ai_reversal｜🚀確変｜💎割安｜FAIL_INSEN｜終値4,590｜💰41.4万円｜—｜📑TOPIX新規採用（10/30 組入） ⚠日程不明
- 4062 イビデン｜ai_reversal｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値6,027｜💰55.9万円｜—｜⚠日程不明
- 6857 アドバンテスト｜ai_reversal｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値29,285｜💰257.2万円｜—｜⚠日程不明
- 7433 伯東｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,552｜💰15.1万円｜—｜⚠日程不明
- 8035 東京エレクトロン｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値8,606｜💰78.2万円｜—｜⚠日程不明
- 6613 QDレーザ｜ai_reversal｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜終値1,690｜💰14.9万円｜—｜📑TOPIX新規採用（10/30 組入） ⚠日程不明
- 6779 日本電波工業｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,907｜💰17.6万円｜—｜⚠日程不明
- 6762 TDK｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,602.5｜💰24.6万円｜—｜⚠日程不明
- 6981 村田製作所｜ai_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値5,573｜💰52.4万円｜—｜⚠日程不明
- 7735 SCREENホールディングス｜ai_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値7,897｜💰72.2万円｜—｜⚠日程不明
- 6752 パナソニックHD｜ai_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,949｜💰28.6万円｜—｜⚠日程不明
- 6758 ソニーグループ｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値4,084｜💰41.5万円｜—｜⚠日程不明
- 9960 トーテック｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,445｜💰44.9万円｜—｜⚠日程不明
- 6988 日東電工｜ai_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,618｜💰36.1万円｜—｜⚠日程不明
- 5208 有沢製作所｜ai_reversal｜✅順調｜⚪妥当｜FAIL_INSEN｜終値2,180｜💰21.3万円｜—｜⚠日程不明
- 6501 日立製作所｜ai_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,689｜💰54.2万円｜—｜⚠日程不明
- 2802 味の素｜ai_reversal｜➖横ばい｜⚪妥当｜FAIL_INSEN｜終値4,239｜💰41.8万円｜—｜⚠日程不明
- 9432 NTT｜ai_reversal｜➖横ばい｜🔴過熱｜PASS｜終値176.2｜💰1.8万円｜終値指値176.2 SL172.1｜✅即時可｜⚠日程不明 📐進捗 遅れ -10.3%
  > 📌【業態】国内通信事業最大手。持ち株会社制で地域電話独占。携帯、光回線高シェア。
  > 📌【いま】終値176.2円・直近5日+0.28%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 税引前代替・質注意・⚠進捗遅れ
  > 📌【水準】🔴過熱（1.0/7）— PER14.33倍・PEG—・52週86.8% ／ 💰単元1.8万円
  > 📌【戦略】当日終値176.2円の指値で反転を取りにいく。SL172.1円（直近5日安値）
- 6146 ディスコ｜ai_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値46,630｜💰438.9万円｜—｜⚠日程不明
- 6723 ルネサスエレクトロニクス｜ai_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値2,659.5｜💰27.4万円｜—｜⚠日程不明
- 9984 ソフトバンクグループ｜ai_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値4,229｜💰35.1万円｜—｜⚠日程不明
- 3407 旭化成｜sr_momentum｜🔥絶好調｜🟢値頃｜PASS｜終値1,610｜💰16.1万円｜逆指値1612（上限1628.1）SL1514.3・乖離+0.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 15.2%
  > 📌【業態】総合化学企業。繊維、住宅、化学品、建材、医療、電子部材など事業多数。
  > 📌【いま】終値1,610円・直近5日+5.02%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）
  > 📌【水準】🟢値頃（5.0/7）— PER12.41倍・PEG0.544・52週45.2% ／ 💰単元16.1万円
  > 📌【戦略】当日高値超えの逆指値1612円で順張り参戦を検討。上限1628.1円・SL1514.3円目安
- 4307 野村総合研究所｜sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値7,142｜💰71.0万円｜—｜⚠日程不明
- 4502 武田薬品工業｜sr_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値6,787｜💰71.2万円｜—｜⚠日程不明
- 7832 バンダイナムコホールディングス｜sr_momentum｜⚡好調｜🔴過熱｜PASS｜終値7,162｜💰71.6万円｜逆指値7172（上限7243.7）SL6732.3・乖離+0.1%｜⏸位置不適(25MA下 -0.05%)｜⚠日程不明 ⚠1単元でリスク枠超過（43,970円）
  > 📌【業態】総合娯楽企業。玩具で首位級。人気キャラクターやゲーム、映像、娯楽施設など。
  > 📌【いま】終値7,162円・直近5日+1.04%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】🔴過熱（1.0/7）— PER28.36倍・PEG1.63・52週90.2% ／ 💰単元71.6万円
  > 📌【戦略】当日高値超えの逆指値7172円で順張り参戦を検討。上限7243.7円・SL6732.3円目安／⚠1単元リスク43,970円（枠超過）
- 4452 花王｜sr_momentum｜⚡好調｜🔴過熱｜PASS｜終値4,117｜💰41.2万円｜逆指値4122（上限4163.2）SL3870・乖離+0.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 10.7%
  > 📌【業態】家庭用品の総合企業。化学品も。トイレタリーで国内トップ。傘下にカネボウ化粧品。
  > 📌【いま】終値4,117円・直近5日-0.82%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 税引前代替
  > 📌【水準】🔴過熱（1.0/7）— PER27.59倍・PEG2.02・52週89.5% ／ 💰単元41.2万円
  > 📌【戦略】当日高値超えの逆指値4122円で順張り参戦を検討。上限4163.2円・SL3870円目安
- 4684 オービック｜sr_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値6,791｜💰65.9万円｜—｜⚠日程不明
- 1801 大成建設｜sr_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値12,075｜💰115.2万円｜—｜⚠日程不明
- 4568 第一三共｜sr_momentum｜✅順調｜🟡やや割高｜PASS｜終値2,975｜💰29.8万円｜逆指値2981（上限3010.8）SL2801.2・乖離+0.2%｜✅即時可｜⚠日程不明 📐進捗 遅れ -18.0%
  > 📌【業態】国内製薬大手。循環器と感染症に強み。がん新薬で英アストラゼネカと提携。
  > 📌【いま】終値2,975円・直近5日+1.88%（材料未確認）
  > 📌【調子】✅順調（4/13）— 税引前代替・⚠進捗遅れ
  > 📌【水準】🟡やや割高（2.0/7）— PER21.59倍・PEG1.52・52週47.4% ／ 💰単元29.8万円
  > 📌【戦略】当日高値超えの逆指値2981円で順張り参戦を検討。上限3010.8円・SL2801.2円目安
- 9020 東日本旅客鉄道｜sr_momentum｜✅順調｜🔴過熱｜PASS｜終値4,004｜💰40.0万円｜逆指値4018（上限4058.2）SL3772.2・乖離+0.3%｜⏸位置不適(25MA下 -0.43%)｜⚠日程不明
  > 📌【業態】国内最大の鉄道会社。駅ナカ物販事業や不動産賃貸が成長。「Suica」注力。
  > 📌【いま】終値4,004円・直近5日-0.55%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】🔴過熱（1.0/7）— PER17.05倍・PEG2.28・52週78.6% ／ 💰単元40.0万円
  > 📌【戦略】当日高値超えの逆指値4018円で順張り参戦を検討。上限4058.2円・SL3772.2円目安
- 8802 三菱地所｜sr_momentum｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値4,153｜💰41.5万円｜—｜⚠日程不明
- 9983 ファーストリテイリング｜sr_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値76,550｜💰769.1万円｜—｜📋カルテ窓 01/14(残16営業日) ⚡材料後出し
- 9202 ANAホールディングス｜sr_momentum｜🔻悪化｜🔴過熱｜FAIL_INSEN｜終値3,455｜💰34.6万円｜—｜⚠日程不明
- 1812 鹿島建設｜sr_momentum｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜終値4,909｜💰47.5万円｜—｜⚠日程不明
- 9201 日本航空｜sr_momentum｜🔻悪化｜⏸判定不能｜PASS｜終値3,650｜💰36.5万円｜逆指値3664（上限3700.6）SL3439.5・乖離+0.4%｜✅即時可｜⚠日程不明 ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】国際線、国内線2位。傘下にLCCジップエア、豪・中国系格安航空。マイレージ事業も。
  > 📌【いま】終値3,650円・直近5日+2.27%（材料未確認）
  > 📌【調子】🔻悪化（2/13）— 税引前代替・質注意
  > 📌【水準】⏸判定不能（—/7）— PER14.27倍・PEG—・52週90.9% ／ 💰単元36.5万円
  > 📌【戦略】当日高値超えの逆指値3664円で順張り参戦を検討。上限3700.6円・SL3439.5円目安
- 8952 ジャパンリアルエステイト投資法人｜sr_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値111,800｜💰11.2万円｜—｜⚠日程不明
- 4716 日本オラクル｜sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値10,925｜💰103.5万円｜—｜⏰決算 12/22(残2営業日)
- 8309 三井住友トラストグループ｜sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,614.5｜💰15.7万円｜—｜⚠日程不明
- 8766 東京海上ホールディングス｜sr_momentum｜取得不可｜⏸判定不能｜PASS｜終値560.8｜💰5.6万円｜逆指値563.5（上限569.1）SL528.8・乖離+0.5%｜⏸位置不適(25MA下 -3.92%)｜⚠日程不明
  > 📌【業態】損保で首位級。東京海上日動を主体に生保、金融。海外保険事業を拡大。
  > 📌【いま】終値560.8円・直近5日-3.91%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER18.88倍・PEG—・52週77.5% ／ 💰単元5.6万円
  > 📌【戦略】当日高値超えの逆指値563.5円で順張り参戦を検討。上限569.1円・SL528.8円目安
- 5401 日本製鉄｜sr_reversal｜🔥絶好調｜⏸判定不能｜PASS｜終値673.7｜💰6.7万円｜終値指値673.7 SL664｜✅即時可｜⚠日程不明
  > 📌【業態】粗鋼生産世界大手・国内首位。技術・高級鋼板に強み。25年USスチール買収。
  > 📌【いま】終値673.7円・直近5日+0.55%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— 税引前代替
  > 📌【水準】⏸判定不能（—/7）— PER8.00倍・PEG—・52週76.2% ／ 💰単元6.7万円
  > 📌【戦略】当日終値673.7円の指値で反転を取りにいく。SL664円（直近5日安値）
- 6963 ローム｜sr_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,103｜💰29.2万円｜—｜⚠日程不明
- 7267 本田技研工業｜sr_reversal｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,783｜💰18.6万円｜—｜⚠日程不明
- 4005 住友化学｜sr_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値467.6｜💰4.6万円｜—｜⚠日程不明
- 5367 Nikkato Corporation｜sr_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,068｜💰10.3万円｜—｜⚠日程不明
- 4661 オリエンタルランド｜sr_reversal｜⚡好調｜🔴過熱｜PASS｜終値3,526｜💰35.3万円｜終値指値3526 SL3432｜✅即時可｜⚠日程不明 📐進捗 上振れ 18.5%
  > 📌【業態】東京ディズニーランド・シーを運営。入園者数世界有数。ホテルや商業施設なども。
  > 📌【いま】終値3,526円・直近5日-3.48%（材料未確認）
  > 📌【調子】⚡好調（6/13）
  > 📌【水準】🔴過熱（0.0/7）— PER43.32倍・PEG2.81・52週75.3% ／ 💰単元35.3万円
  > 📌【戦略】当日終値3526円の指値で反転を取りにいく。SL3432円（直近5日安値）
- 7203 トヨタ自動車｜sr_reversal｜✅順調｜🟡やや割高｜PASS｜終値3,314｜💰33.1万円｜終値指値3314 SL3250｜✅即時可｜⚠日程不明 📐進捗 上振れ 31.8%
  > 📌【業態】世界首位級の自動車メーカー。国内も高シェア。環境技術で優位。提携を加速。
  > 📌【いま】終値3,314円・直近5日-1.52%（材料未確認）
  > 📌【調子】✅順調（4/13）— 税引前代替・質注意
  > 📌【水準】🟡やや割高（2.0/7）— PER10.89倍・PEG—・52週47.8% ／ 💰単元33.1万円
  > 📌【戦略】当日終値3314円の指値で反転を取りにいく。SL3250円（直近5日安値）
- 1605 INPEX｜sr_reversal｜⚠減速｜💎割安｜FAIL_INSEN｜終値3,252｜💰32.3万円｜—｜⚠日程不明
- 8795 T&Dホールディングス｜sr_reversal｜⚠減速｜🟡やや割高｜PASS｜終値4,591｜💰45.9万円｜終値指値4591 SL4328｜✅即時可｜⚠日程不明 📐進捗 上振れ 23.8% ⚠業績基調が下向き（⚠減速）
  > 📌【業態】中核に個人向け太陽・中小企業向け大同生命。T&Dフィナンシャル生命譲渡へ。
  > 📌【いま】終値4,591円・直近5日-1.23%（材料未確認）
  > 📌【調子】⚠減速（3/13）— 減収・質注意
  > 📌【水準】🟡やや割高（2.0/7）— PER16.10倍・PEG—・52週64.8% ／ 💰単元45.9万円
  > 📌【戦略】当日終値4591円の指値で反転を取りにいく。SL4328円（直近5日安値）
- 3382 セブン&アイ・ホールディングス｜sr_reversal｜⚠減速｜🔴過熱｜PASS｜終値2,189｜💰21.9万円｜終値指値2189 SL2149.5｜✅即時可｜📋カルテ窓 01/07(残12営業日) 📐進捗 上振れ 21.4% ⚠業績基調が下向き（⚠減速）
  > 📌【業態】流通大手。日米セブンイレブンが中核。百貨店売却。スーパー、金融も連結外へ。
  > 📌【いま】終値2,189円・直近5日-0.59%（材料未確認）
  > 📌【調子】⚠減速（3/13）— 減収
  > 📌【水準】🔴過熱（1.0/7）— PER17.85倍・PEG5.35・52週62.4% ／ 💰単元21.9万円
  > 📌【戦略】当日終値2189円の指値で反転を取りにいく。SL2149.5円（直近5日安値）
- 2914 日本たばこ産業｜sr_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値5,950｜💰61.1万円｜—｜⚠日程不明 ⚡材料後出し
- 4478 freee K.K.｜sr_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,855｜💰27.9万円｜—｜📑TOPIX新規採用（10/30 組入） ⚠日程不明
- 4689 LINEヤフー｜sr_reversal｜取得不可｜⚪妥当｜PASS｜終値524.6｜💰5.2万円｜終値指値524.6 SL502.8｜✅即時可｜⚠日程不明
  > 📌【業態】ソフトバンク系ネットサービス。EC、広告が主体。傘下にヤフー、LINE、PayPay、ZOZOなど。
  > 📌【いま】終値524.6円・直近5日+2.32%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⚪妥当（3.0/7）— PER—倍・PEG—・52週77.5% ／ 💰単元5.2万円
  > 📌【戦略】当日終値524.6円の指値で反転を取りにいく。SL502.8円（直近5日安値）
- 3391 Tsuruha Holdings Inc.｜dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,368｜💰24.8万円｜—｜📋カルテ窓 01/08(残13営業日)
- 4911 資生堂｜dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値4,007｜💰41.8万円｜—｜⚠日程不明
- 4680 ラウンドワン｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値1,509.5｜💰15.3万円｜—｜⚠日程不明
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜PASS｜終値3,704｜💰37.0万円｜逆指値3728（上限3765.3）SL3499.6・乖離+0.6%｜✅即時可｜⚠日程不明
  > 📌【業態】ファミレス最大手。「ガスト」が主力。国内重視で強みの郊外から都市部に進出。
  > 📌【いま】終値3,704円・直近5日+2.41%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 税引前代替
  > 📌【水準】🔴過熱（0.0/7）— PER41.11倍・PEG2.9・52週85.2% ／ 💰単元37.0万円
  > 📌【戦略】当日高値超えの逆指値3728円で順張り参戦を検討。上限3765.3円・SL3499.6円目安
- 9861 吉野家ホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜PASS｜終値4,919｜💰49.2万円｜逆指値4938（上限4987.4）SL4637・乖離+0.4%｜⏸位置不適(25MA下 -1.26%)｜⚠日程不明 ⚠1単元でリスク枠超過（30,100円）
  > 📌【業態】牛丼屋老舗。収益柱「吉野家」と「はなまるうどん」を全国展開。ラーメン店も。
  > 📌【いま】終値4,919円・直近5日-0.83%（材料未確認）
  > 📌【調子】⚡好調（6/13）
  > 📌【水準】🔴過熱（0.0/7）— PER52.84倍・PEG2.91・52週86.2% ／ 💰単元49.2万円
  > 📌【戦略】当日高値超えの逆指値4938円で順張り参戦を検討。上限4987.4円・SL4637円目安／⚠1単元リスク30,100円（枠超過）
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,735｜💰17.5万円｜—｜⚠日程不明
- 8804 東京建物｜dm_momentum｜⚡好調｜⚪妥当｜PASS｜終値3,406｜💰34.1万円｜逆指値3422（上限3456.2）SL3212・乖離+0.5%｜⏸位置不適(52週 25.0%)｜⚠日程不明
  > 📌【業態】総合不動産。ビル賃貸が主力。マンション分譲やシニア向け住宅、駐車場なども。
  > 📌【いま】終値3,406円・直近5日+1.13%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】⚪妥当（4.0/7）— PER10.85倍・PEG1.6・52週25.0% ／ 💰単元34.1万円
  > 📌【戦略】当日高値超えの逆指値3422円で順張り参戦を検討。上限3456.2円・SL3212円目安
- 3028 アルペン｜dm_momentum｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,637｜💰27.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9143 SG Holdings Co., Ltd.｜dm_momentum｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,651｜💰16.8万円｜—｜⚠日程不明
- 2809 キユーピー｜dm_momentum｜⚡好調｜🔴過熱｜PASS｜終値4,697｜💰47.0万円｜逆指値4709（上限4756.1）SL4421.8・乖離+0.3%｜⏸位置不適(25MA下 -3.28%)｜📋カルテ窓 01/14(残16営業日)
  > 📌【業態】マヨネーズ・ドレッシング最大手。サラダ・惣菜も。医・介護食やファインケミカルにも展開。
  > 📌【いま】終値4,697円・直近5日-2.75%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】🔴過熱（1.0/7）— PER24.87倍・PEG3.56・52週72.9% ／ 💰単元47.0万円
  > 📌【戦略】当日高値超えの逆指値4709円で順張り参戦を検討。上限4756.1円・SL4421.8円目安
- 3092 ZOZO｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値1,172｜💰12.2万円｜—｜⚠日程不明
- 8113 ユニ・チャーム｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値1,049.5｜💰10.8万円｜—｜⚠日程不明
- 3087 ドトール・日レスホールディングス｜dm_momentum｜✅順調｜🔴過熱｜PASS｜終値4,260｜💰42.6万円｜逆指値4265（上限4307.6）SL4004.4・乖離+0.1%｜✅即時可｜📋カルテ窓 01/14(残16営業日) 📐進捗 上振れ 20.6%
  > 📌【業態】ドトールと日本レストランが統合。コーヒーやパスタ店に強み。新業態のチェーン化加速。
  > 📌【いま】終値4,260円・直近5日+2.53%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】🔴過熱（0.0/7）— PER23.25倍・PEG3.76・52週93.2% ／ 💰単元42.6万円
  > 📌【戦略】当日高値超えの逆指値4265円で順張り参戦を検討。上限4307.6円・SL4004.4円目安
- 8252 Marui Group Co., Ltd.｜dm_momentum｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,866｜💰28.7万円｜—｜⚠日程不明
- 2801 キッコーマン｜dm_momentum｜✅順調｜🔴過熱｜PASS｜終値1,778.5｜💰17.8万円｜逆指値1779.5（上限1797.3）SL1671.8・乖離+0.1%｜⏸位置不適(25MA下 -0.43%)｜⚠日程不明 📐進捗 上振れ 14.0%
  > 📌【業態】醤油で首位。酒類や食品も展開。北米事業が収益。アジアでデルモンテ商標権。
  > 📌【いま】終値1,778.5円・直近5日+0.82%（材料未確認）
  > 📌【調子】✅順調（3/13）— 質注意
  > 📌【水準】🔴過熱（1.4/7）— PER26.47倍・PEG19.7・52週73.6% ／ 💰単元17.8万円
  > 📌【戦略】当日高値超えの逆指値1779.5円で順張り参戦を検討。上限1797.3円・SL1671.8円目安
- 2229 カルビー｜dm_momentum｜✅順調｜🔴過熱｜PASS｜終値3,390｜💰33.9万円｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 📌【業態】スナック菓子首位。ポテトチップス主力、えびせん、シリアル製品も。海外でEコマース拡大。
  > 📌【いま】終値3,390円・直近5日-0.73%（材料未確認）
  > 📌【調子】✅順調（3/13）— 質注意
  > 📌【水準】🔴過熱（0.0/7）— PER23.57倍・PEG—・52週86.8% ／ 💰単元33.9万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 2269 明治ホールディングス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,805｜💰48.6万円｜—｜⚠日程不明
- 2587 サントリー食品インターナショナル｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,188｜💰52.9万円｜—｜⚠日程不明
- 2670 エービーシー・マート｜dm_momentum｜✅順調｜🔴過熱｜PASS｜終値3,261｜💰32.6万円｜逆指値3275（上限3307.8）SL3073.8・乖離+0.4%｜⏸位置不適(25MA下 -0.51%)｜📋カルテ窓 01/06(残11営業日)
  > 📌【業態】靴小売店「ABCマート」を全国展開。スポーツ、カジュアルが軸。海外出店を強化。
  > 📌【いま】終値3,261円・直近5日-1.21%（材料未確認）
  > 📌【調子】✅順調（3/13）
  > 📌【水準】🔴過熱（0.0/7）— PER16.93倍・PEG4.3・52週87.7% ／ 💰単元32.6万円
  > 📌【戦略】当日高値超えの逆指値3275円で順張り参戦を検討。上限3307.8円・SL3073.8円目安
- 2702 日本マクドナルドホールディングス｜dm_momentum｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値9,570｜💰97.6万円｜—｜📑TOPIX新規採用（10/30 組入） ⚠日程不明
- 9616 共立メンテナンス｜dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,344｜💰43.4万円｜—｜⚠日程不明
- 9007 Odakyu Electric Railway Co., Ltd.｜dm_momentum｜➖横ばい｜🔴過熱｜PASS｜終値1,765｜💰17.6万円｜⛔提案なし(材料後出し)｜⚠日程不明 ⚡材料後出し
  > 📌【業態】新宿拠点で箱根、江ノ島など観光も強み。複々線で沿線強化。新宿再開発。
  > 📌【いま】終値1,765円・直近5日-0.45%・📌(November) Monthly Report of Operations (preliminary figures)
  > 📌【調子】➖横ばい（2/13）— 質注意
  > 📌【水準】🔴過熱（1.4/7）— PER15.43倍・PEG—・52週68.0% ／ 💰単元17.6万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 9531 東京ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値6,992｜💰69.9万円｜—｜⚠日程不明
- 9532 大阪ガス｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値5,980｜💰60.0万円｜—｜⚠日程不明
- 2875 東洋水産｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値11,290｜💰116.5万円｜—｜⚠日程不明
- 9021 西日本旅客鉄道｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値3,209｜💰33.0万円｜—｜⚠日程不明
- 2810 ハウス食品グループ本社｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値4,661｜💰46.4万円｜—｜⚠日程不明
- 7630 壱番屋｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値1,240｜💰12.4万円｜—｜⏰決算 12/25(残5営業日)
- 7649 Sugi Holdings Co.,Ltd.｜dm_momentum｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値1,403.5｜💰13.7万円｜—｜📋カルテ窓 01/07(残12営業日)
- 8276 平和堂｜dm_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値2,534｜💰26.5万円｜—｜⏰決算 12/24(残4営業日)
- 9948 アークス｜dm_momentum｜⚠減速｜🟡やや割高｜FAIL_UWAHIGE｜終値3,480｜💰37.0万円｜—｜📋カルテ窓 01/07(残12営業日)
- 9042 Hankyu Hanshin Holdings, Inc.｜dm_momentum｜⚠減速｜🔴過熱｜PASS｜終値5,013｜💰50.1万円｜逆指値5023（上限5073.2）SL4712.2・乖離+0.2%｜✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（31,080円） ⚠業績基調が下向き（⚠減速）
  > 📌【業態】阪急阪神グループの持株会社。鉄道主軸にホテル、エンタメ等多角。梅田再開発。
  > 📌【いま】終値5,013円・直近5日-0.06%（材料未確認）
  > 📌【調子】⚠減速（1/13）— 質注意
  > 📌【水準】🔴過熱（1.0/7）— PER12.85倍・PEG—・52週87.3% ／ 💰単元50.1万円
  > 📌【戦略】当日高値超えの逆指値5023円で順張り参戦を検討。上限5073.2円・SL4712.2円目安／⚠1単元リスク31,080円（枠超過）
- 4912 ライオン｜dm_momentum｜⚠減速｜⏸判定不能｜PASS｜終値2,353.5｜💰23.5万円｜逆指値2357.5（上限2381.1）SL2215.1・乖離+0.2%｜✅即時可｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
  > 📌【業態】家庭用品大手。歯磨きで国内首位級。薬品「バファリン」に強み。機能性食品も。
  > 📌【いま】終値2,353.5円・直近5日-1.84%（材料未確認）
  > 📌【調子】⚠減速（1/13）— 税引前代替・質注意
  > 📌【水準】⏸判定不能（—/7）— PER25.53倍・PEG—・52週89.0% ／ 💰単元23.5万円
  > 📌【戦略】当日高値超えの逆指値2357.5円で順張り参戦を検討。上限2381.1円・SL2215.1円目安
- 9602 東宝｜dm_momentum｜⚠減速｜🔴過熱｜PASS｜終値1,872.5｜💰18.7万円｜逆指値1877（上限1895.8）SL1763.4・乖離+0.2%｜✅即時可｜📋カルテ窓 01/14(残16営業日) 📐進捗 遅れ -18.8% ⚠業績基調が下向き（⚠減速）
  > 📌【業態】阪急系の邦画配給最大手。テレビ放送・動画配信に強み。不動産賃貸高収益。
  > 📌【いま】終値1,872.5円・直近5日-0.66%（材料未確認）
  > 📌【調子】⚠減速（0/13）— 減収・質注意・⚠減速・⚠進捗遅れ
  > 📌【水準】🔴過熱（0.0/7）— PER32.45倍・PEG—・52週90.4% ／ 💰単元18.7万円
  > 📌【戦略】当日高値超えの逆指値1877円で順張り参戦を検討。上限1895.8円・SL1763.4円目安
- 7419 Nojima Co.,Ltd.｜dm_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,305｜💰13.2万円｜—｜⚠日程不明
- 2730 Edion Corporation｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,553｜💰25.5万円｜—｜⚠日程不明
- 3397 トリドールホールディングス｜dm_reversal｜⚡好調｜⚪妥当｜PASS｜終値5,167｜💰51.7万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明 📐進捗 遅れ -38.3%
  > 📌【業態】低価格うどん店「丸亀製麺」全国展開。海外は多業態でグローバルに出店拡大。
  > 📌【いま】終値5,167円・直近5日+3.51%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 税引前代替・⚠進捗遅れ
  > 📌【水準】⚪妥当（3.0/7）— PER64.91倍・PEG0.888・52週74.9% ／ 💰単元51.7万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 7581 サイゼリヤ｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値8,110｜💰82.0万円｜—｜📋カルテ窓 01/13(残15営業日)
- 2502 アサヒグループホールディングス｜dm_reversal｜⚡好調｜⚪妥当｜PASS｜終値1,791.5｜💰17.9万円｜終値指値1791.5 SL1757.5｜✅即時可｜⚠日程不明
  > 📌【業態】ビール事業大手。傘下にアサヒ飲料、カルピス、ニッカなど。欧州ビール事業は再編。
  > 📌【いま】終値1,791.5円・直近5日-1.75%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 税引前代替
  > 📌【水準】⚪妥当（4.0/7）— PER13.51倍・PEG0.256・52週83.9% ／ 💰単元17.9万円
  > 📌【戦略】当日終値1791.5円の指値で反転を取りにいく。SL1757.5円（直近5日安値）
- 3003 ヒューリック｜dm_reversal｜⚡好調｜⚪妥当｜PASS｜終値1,941.5｜💰19.4万円｜終値指値1941.5 SL1916.5｜✅即時可｜⚠日程不明
  > 📌【業態】不動産投資会社。都区内に好物件所有、物件多角化へ。私募ファンドも運用。
  > 📌【いま】終値1,941.5円・直近5日-0.41%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 質注意
  > 📌【水準】⚪妥当（4.0/7）— PER11.70倍・PEG1.19・52週67.8% ／ 💰単元19.4万円
  > 📌【戦略】当日終値1941.5円の指値で反転を取りにいく。SL1916.5円（直近5日安値）
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜PASS｜終値2,358｜💰23.6万円｜終値指値2358 SL2317.5｜✅即時可｜⚠日程不明
  > 📌【業態】宅配便最大手。集配網と配送品質に定評。物流増で生産性の改革を強化。
  > 📌【いま】終値2,358円・直近5日+0.73%（材料未確認）
  > 📌【調子】⚡好調（6/13）— ⚠減速・⚠進捗遅れ
  > 📌【水準】🟡やや割高（2.0/7）— PER46.69倍・PEG0.779・52週94.9% ／ 💰単元23.6万円
  > 📌【戦略】当日終値2358円の指値で反転を取りにいく。SL2317.5円（直近5日安値）
- 2503 キリンホールディングス｜dm_reversal｜⚡好調｜🔴過熱｜PASS｜終値3,031｜💰30.3万円｜終値指値3031 SL2976.5｜✅即時可｜⚠日程不明
  > 📌【業態】ビール大手。ビール類で首位級。医薬品強化し多角化推進。豪、アジアに展開。
  > 📌【いま】終値3,031円・直近5日-3.26%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】🔴過熱（1.4/7）— PER14.89倍・PEG1.68・52週77.6% ／ 💰単元30.3万円
  > 📌【戦略】当日終値3031円の指値で反転を取りにいく。SL2976.5円（直近5日安値）
- 4927 ポーラ・オルビスホールディングス｜dm_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,412.5｜💰14.6万円｜—｜⚠日程不明
- 3563 FOOD & LIFE COMPANIES｜dm_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値4,935｜💰48.8万円｜—｜⚠日程不明
- 9887 松屋フーズホールディングス｜dm_reversal｜🔻悪化｜🟡やや割高｜PASS｜終値5,320｜💰53.2万円｜終値指値5320 SL5260｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】「牛めし」「とんかつ」店を首都圏中心に全国展開。鮨やカレー、ラーメン業態も。
  > 📌【いま】終値5,320円・直近5日+0.38%（材料未確認）
  > 📌【調子】🔻悪化（3/13）— 質注意
  > 📌【水準】🟡やや割高（2.8/7）— PER54.79倍・PEG—・52週37.0% ／ 💰単元53.2万円
  > 📌【戦略】当日終値5320円の指値で反転を取りにいく。SL5260円（直近5日安値）
- 3050 DCMホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値1,570｜💰16.2万円｜—｜📋カルテ窓 01/08(残13営業日)
- 9041 近鉄グループホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,468｜💰35.4万円｜—｜⚠日程不明
- 2695 くら寿司｜dm_reversal｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜終値1,638｜💰16.6万円｜—｜⚠日程不明
- 7516 コーナン商事｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値4,770｜💰49.5万円｜—｜📋カルテ窓 01/12(残14営業日)
- 8218 コメリ｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,875｜💰40.6万円｜—｜⚠日程不明
- 9022 東海旅客鉄道｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値4,366｜💰44.5万円｜—｜⚠日程不明
- 2002 日清製粉グループ本社｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値2,343.5｜💰24.2万円｜—｜⚠日程不明
- 3088 マツキヨココカラ＆カンパニー｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値2,770｜💰28.6万円｜—｜⚠日程不明
- 3048 Bic Camera Inc.｜dm_reversal｜⚠減速｜🟡やや割高｜PASS｜終値1,730｜💰17.3万円｜⛔提案なし(指名鮮度切れ 11営業日)｜📋カルテ窓 01/13(残15営業日) ⚠業績基調が下向き（⚠減速）
  > 📌【業態】家電量販店大手。首都圏駅前に大型店を展開。ネット販売も。傘下にコジマ。
  > 📌【いま】終値1,730円・直近5日+0.26%（材料未確認）
  > 📌【調子】⚠減速（1/13）— 質注意
  > 📌【水準】🟡やや割高（2.0/7）— PER13.97倍・PEG9.23・52週45.4% ／ 💰単元17.3万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 9936 Ohsho Food Service Corp.｜dm_reversal｜⚠減速｜🔴過熱｜PASS｜終値2,915｜💰29.1万円｜終値指値2915 SL2881｜✅即時可｜⚠日程不明 📐進捗 遅れ -29.0% ⚠業績基調が下向き（⚠減速）
  > 📌【業態】関西地盤で中華店「餃子の王将」をチェーン展開。のれん分けでFC店も。
  > 📌【いま】終値2,915円・直近5日+0.07%（材料未確認）
  > 📌【調子】⚠減速（1/13）— 質注意・⚠減速・⚠進捗遅れ
  > 📌【水準】🔴過熱（1.0/7）— PER26.14倍・PEG—・52週46.4% ／ 💰単元29.1万円
  > 📌【戦略】当日終値2915円の指値で反転を取りにいく。SL2881円（直近5日安値）
- 8194 ライフコーポレーション｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,659｜💰27.9万円｜—｜📋カルテ窓 01/12(残14営業日)
- 4704 トレンドマイクロ｜an_momentum｜✅順調｜🔴過熱｜PASS｜終値7,844｜💰78.4万円｜⛔提案なし(材料後出し)｜⚠日程不明 📐進捗 上振れ 12.0% ⚡材料後出し
  > 📌【業態】法人用ウイルス対策ソフトで国内首位。世界でも高シェア。「ウイルスバスター」が主力。
  > 📌【いま】終値7,844円・直近5日+1.15%・📌Trend Micro Announces Final Terms of Stock Acquisition Rights to be issued as Stock Options
  > 📌【調子】✅順調（3/13）— 質注意
  > 📌【水準】🔴過熱（1.4/7）— PER33.20倍・PEG—・52週74.8% ／ 💰単元78.4万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 408A iシェアーズ AI グローバル・イノベーション アクティブ ETF（ベストAI）｜an_reversal｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値246.3｜💰0.2万円｜—｜⚠日程不明
## グランビル銘柄
- 7995 Valqua Ltd.｜granville_tenkan｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値6,440｜💰59.1万円｜—｜⚠日程不明
- 6315 Towa Corporation｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,315｜💰23.3万円｜—｜⚠日程不明
- 4027 Tayca Corporation｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,444｜💰23.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4587 Peptidream Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値952｜💰8.5万円｜—｜⚠日程不明
- 4406 New Japan Chemical Co., Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値247｜💰2.5万円｜—｜⚠日程不明
- 5411 JFEホールディングス｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,788.5｜💰18.3万円｜—｜⚠日程不明
- 6013 Takuma Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,405｜💰32.2万円｜—｜⚠日程不明
- 3252 JINUSHI Co.,Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜PASS｜終値2,884｜💰28.8万円｜⛔提案なし(材料後出し)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
  > 📌【業態】商業施設を開発、投資家向けに売却。テナント募集に強み。私募リート運用も。
  > 📌【いま】終値2,884円・直近5日+1.34%・📌個人投資家向けIRセミナー書き起こし記事（Q＆A含む）公開のお知らせ
  > 📌【調子】🔥絶好調（8/13）
  > 📌【水準】💎割安（7.0/7）— PER7.02倍・PEG0.219・52週25.4% ／ 💰単元28.8万円
  > 📌【戦略】発注対象外（⛔提案なし(材料後出し)）
- 1945 Tokyo Energy & Systems Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,969｜💰19.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6482 Yushin Company｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値720｜💰7.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8012 Nagase & Co., Ltd.｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,223.5｜💰12.3万円｜—｜⚠日程不明
- 8697 Japan Exchange Group, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,163｜💰21.4万円｜—｜⚠日程不明
- 3402 Toray Industries, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,451｜💰14.4万円｜—｜⚠日程不明
- 4023 Kureha Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値4,175｜💰41.8万円｜—｜⚠日程不明
- 141A TRIAL Holdings.Inc.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,605｜💰35.7万円｜—｜📑TOPIX新規採用（10/30 組入） ⚠日程不明
- 7944 Roland Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値4,035｜💰40.5万円｜—｜⚠日程不明
- 2678 ASKUL Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜PASS｜終値1,242｜💰12.4万円｜逆指値1253（上限1265.5）SL1176.9・乖離+0.9%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） 📉決算反応日 12/17
  > 📌【業態】LINEヤフー傘下。オフィス用品宅配サービス先駆。個人向けEC運営。物流事業も。
  > 📌【いま】終値1,242円・直近5日+1.22%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 赤字→黒字転換・⚠進捗遅れ・⚠下期依存
  > 📌【水準】⚪妥当（4.0/7）— PER27.85倍・PEG0.209・52週48.2% ／ 💰単元12.4万円
  > 📌【戦略】当日高値超えの逆指値1253円で順張り参戦を検討。上限1265.5円・SL1176.9円目安
- 9075 Fukuyama Transporting Co., Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値6,530｜💰67.8万円｜—｜⚠日程不明
- 8803 Heiwa Real Estate Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,362｜💰23.2万円｜—｜⚠日程不明
- 1938 NIPPON RIETEC CO., LTD.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,865｜💰28.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6473 JTEKT Corporation｜granville_tenkan｜⚠減速｜🟢値頃｜FAIL_INSEN｜終値2,080｜💰20.0万円｜—｜⚠日程不明
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,010｜💰30.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 1941 CHUDENKO CORPORATION｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,350｜💰54.5万円｜—｜⚠日程不明
- 3569 Seiren Co.,Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,515｜💰35.5万円｜—｜⚠日程不明
- 6371 Tsubakimoto Chain Co.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,616｜💰26.4万円｜—｜⚠日程不明
- 3479 TKP Corporation｜granville_tenkan｜⚡好調｜🔴過熱｜PASS｜終値2,031｜💰20.3万円｜逆指値2032（上限2052.3）SL1909.1・乖離+0.0%｜✅即時可｜📋カルテ窓 01/14(残16営業日)
  > 📌【業態】不動産業
  > 📌【いま】終値2,031円・直近5日+2.42%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 質注意
  > 📌【水準】🔴過熱（1.0/7）— PER18.43倍・PEG2.79・52週59.3% ／ 💰単元20.3万円
  > 📌【戦略】当日高値超えの逆指値2032円で順張り参戦を検討。上限2052.3円・SL1909.1円目安
- 4091 Nippon Sanso Holdings Corporation｜granville_tenkan｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値6,250｜💰61.3万円｜—｜⚠日程不明
- 3486 Global Link Management Inc.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,934｜💰19.4万円｜—｜⚠日程不明 ⚡材料後出し
- 8934 Sun Frontier Fudousan Co., Ltd.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,300｜💰23.4万円｜—｜⚠日程不明
- 2206 Ezaki Glico Co., Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値5,108｜💰51.7万円｜—｜⚠日程不明
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,733｜💰17.6万円｜—｜⚠日程不明
- 4888 STELLA PHARMA CORPORATION｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値444｜💰4.4万円｜—｜⚠日程不明
- 7716 Nakanishi Inc.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値1,625｜💰16.3万円｜—｜📑TOPIX新規採用（10/30 組入） ⚠日程不明 ⚡材料後出し
- 9302 MITSUI-SOKO HOLDINGS Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,258｜💰33.3万円｜—｜⚠日程不明
- 1417 MIRAIT ONE Corporation｜granville_tenkan｜✅順調｜🟢値頃｜FAIL_INSEN｜終値3,555｜💰34.3万円｜—｜⚠日程不明
- 6284 日精エー・エス・ビー機械｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値8,620｜💰82.2万円｜—｜⚠日程不明
- 1820 Nishimatsu Construction Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値5,879｜💰58.3万円｜—｜⚠日程不明
- 9279 GIFT HOLDINGS INC.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,257｜💰23.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5423 Tokyo Steel Manufacturing Co., Ltd.｜granville_tenkan｜🔻悪化｜🔴過熱｜FAIL_INSEN｜終値1,629｜💰16.7万円｜—｜⚠日程不明
- 2264 Morinaga Milk Industry Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,217.5｜💰12.9万円｜—｜⚠日程不明
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜✅順調｜🟢値頃｜FAIL_UWAHIGE｜終値2,347｜💰23.6万円｜—｜⚠日程不明
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan｜🔻悪化｜⚪妥当｜PASS｜終値2,291.5｜💰22.9万円｜逆指値2292.5（上限2315.4）SL2154・乖離+0.0%｜⏸位置不適(25MA下 -1.44%／52週 29.1%)｜⚠日程不明 📐進捗 上振れ 33.0% ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】住宅大手。戸建て、マンション、都市開発など。賃貸住宅・商業・物流施設を展開。
  > 📌【いま】終値2,291.5円・直近5日-1.12%（材料未確認）
  > 📌【調子】🔻悪化（3/13）— 質注意
  > 📌【水準】⚪妥当（4.0/7）— PER9.89倍・PEG—・52週29.1% ／ 💰単元22.9万円
  > 📌【戦略】当日高値超えの逆指値2292.5円で順張り参戦を検討。上限2315.4円・SL2154円目安
- 1928 積水ハウス｜granville_tenkan｜✅順調｜⚪妥当｜PASS｜終値3,208｜💰32.1万円｜逆指値3219（上限3251.2）SL3021.2・乖離+0.3%｜⏸位置不適(25MA下 -5.78%／52週 9.0%)｜⚠日程不明 📐進捗 上振れ 10.8% ⚠市場に劣後 RS20 -9.3pt
  > 📌【業態】プレハブ住宅大手。鉄骨主体、木造も注力。賃貸、マンションや都市開発に積極。
  > 📌【いま】終値3,208円・直近5日-0.99%（材料未確認）
  > 📌【調子】✅順調（3/13）— 質注意
  > 📌【水準】⚪妥当（3.0/7）— PER9.29倍・PEG—・52週9.0% ／ 💰単元32.1万円
  > 📌【戦略】当日高値超えの逆指値3219円で順張り参戦を検討。上限3251.2円・SL3021.2円目安
- 7988 Nifco Inc.｜granville_tenkan｜✅順調｜⚪妥当｜PASS｜終値2,541.5｜💰25.4万円｜逆指値2548（上限2573.5）SL2394.2・乖離+0.3%｜✅即時可｜⚠日程不明 📐進捗 上振れ 13.3%
  > 📌【業態】工業用ファスナー大手。自動車・家電向け樹脂部品。傘下に高級ベッド「シモンズ」。
  > 📌【いま】終値2,541.5円・直近5日+1.15%（材料未確認）
  > 📌【調子】✅順調（3/13）— 質注意
  > 📌【水準】⚪妥当（3.0/7）— PER12.80倍・PEG—・52週69.4% ／ 💰単元25.4万円
  > 📌【戦略】当日高値超えの逆指値2548円で順張り参戦を検討。上限2573.5円・SL2394.2円目安
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値1,012｜💰10.4万円｜—｜⚠日程不明 ⚡材料後出し
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値886.5｜💰9.0万円｜—｜⚠日程不明 ⚡材料後出し
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値1,992｜💰20.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,507.5｜💰25.8万円｜—｜⚠日程不明
- 1860 Toda Corporation｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値1,502｜💰14.7万円｜—｜⚠日程不明
- 9031 Nishi-Nippon Railroad Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値3,022｜💰31.3万円｜—｜⚠日程不明
- 4041 Nippon Soda Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値3,975｜💰39.6万円｜—｜⚠日程不明
- 8273 Izumi Co., Ltd.｜granville_tenkan｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜終値976｜💰10.1万円｜—｜📋カルテ窓 01/12(残14営業日)
- 8801 三井不動産｜granville_tenkan｜➖横ばい｜⚪妥当｜PASS｜終値1,557｜💰15.6万円｜逆指値1558（上限1573.6）SL1463.6・乖離+0.1%｜⏸位置不適(52週 20.7%)｜⚠日程不明 📐進捗 遅れ -16.9%
  > 📌【業態】総合不動産、最大手。ビル賃貸が主力。街づくり主体に分譲、ホテル、商施設。
  > 📌【いま】終値1,557円・直近5日+0.45%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 質注意・⚠進捗遅れ
  > 📌【水準】⚪妥当（3.0/7）— PER14.70倍・PEG27.4・52週20.7% ／ 💰単元15.6万円
  > 📌【戦略】当日高値超えの逆指値1558円で順張り参戦を検討。上限1573.6円・SL1463.6円目安
- 1982 Hibiya Engineering,Ltd.｜granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,385｜💰33.2万円｜—｜⚠日程不明
- 6072 ERTH Group Co.,Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値929｜💰10.3万円｜—｜⚠日程不明
- 2267 Yakult Honsha Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値2,814｜💰28.7万円｜—｜⚠日程不明
- 2001 NIPPN Corporation｜granville_tenkan｜⚠減速｜🔴過熱｜PASS｜終値2,958｜💰29.6万円｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
  > 📌【業態】製粉老舗で業界2位。加工食品、バイオ事業など多角化推進。アジアにも展開。
  > 📌【いま】終値2,958円・直近5日-2.38%（材料未確認）
  > 📌【調子】⚠減速（1/13）— 質注意
  > 📌【水準】🔴過熱（0.0/7）— PER11.54倍・PEG—・52週80.5% ／ 💰単元29.6万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 7181 JAPAN POST INSURANCE Co., Ltd.｜granville_tenkan｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜終値1,726｜💰17.2万円｜—｜⚠日程不明
- 2432 DeNA Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜PASS_DOJI｜終値2,546｜💰25.5万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 📌【業態】交流サイト「モバゲー」運営。ゲーム課金が収益の柱。AI、医療関連など多角化展開。
  > 📌【いま】終値2,546円・直近5日-6.71%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】🟢値頃（5.6/7）— PER—倍・PEG—・52週41.7% ／ 💰単元25.5万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 8425 Mizuho Leasing Company, Limited｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜🟢値頃｜FAIL_INSEN｜終値1,367｜💰13.8万円｜—｜⚠日程不明
- 5101 Yokohama Rubber Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_INSEN｜終値7,415｜💰75.4万円｜—｜⚠日程不明
- 3765 Gungho Online Entertainment, Inc.｜granville_tenkan｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜PASS｜終値2,712｜💰27.1万円｜⛔提案なし(指名鮮度切れ 12営業日)｜⚠日程不明
  > 📌【業態】スマホゲーム大手。「パズル&ドラゴンズ」が収益の柱。PCオンライン・家庭用ゲームも。
  > 📌【いま】終値2,712円・直近5日+1.31%（材料未確認）
  > 📌【調子】業績データ取得不可(売上予想非開示)（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—倍・PEG—・52週87.9% ／ 💰単元27.1万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 12営業日)）
- 8103 Meiwa Corporation｜granville_tenkan｜—｜—｜FAIL_INSEN｜終値971｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8253 Credit Saison Co., Ltd.｜granville_tenkan｜取得不可｜⏸判定不能｜PASS｜終値4,732｜💰47.3万円｜逆指値4738（上限4785.4）SL4449・乖離+0.1%｜✅即時可｜⚠日程不明
  > 📌【業態】信販会社大手。流通系カードで首位。ポイントビジネスに特色。ファイナンス事業も注力。
  > 📌【いま】終値4,732円・直近5日+2.14%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER7.56倍・PEG—・52週75.0% ／ 💰単元47.3万円
  > 📌【戦略】当日高値超えの逆指値4738円で順張り参戦を検討。上限4785.4円・SL4449円目安
- 9890 Makiya Co., Ltd.｜granville_tenkan｜—｜－未評価（次回①-9で算定）｜PASS｜終値1,440｜💰14.4万円｜逆指値1441（上限1455.4）SL1353.6・乖離+0.1%｜⏸位置不適(25MA下 -0.03%)｜⚠日程不明
  > 📌【業態】総合ディスカウント店「エスポット」を展開。静岡が地盤。食品・業務用スーパーも。
  > 📌【いま】終値1,440円・直近5日-0.21%（材料未確認）
  > 📌【調子】—（—/13）
  > 📌【水準】－未評価（次回①-9で算定）（—/7）— PER—倍・PEG—・52週61.4% ／ 💰単元14.4万円
  > 📌【戦略】当日高値超えの逆指値1441円で順張り参戦を検討。上限1455.4円・SL1353.6円目安
- 9344 Axis Consulting Corporation｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,402｜💰14.0万円｜—｜⚠日程不明
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,255｜💰32.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4611 Dai Nippon Toryo Company, Limited｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,785｜💰18.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3053 Pepper Food Service Co., Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値214｜💰2.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9551 METAWATER Co.Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値3,940｜💰38.5万円｜—｜⚠日程不明
- 3864 Mitsubishi Paper Mills, Ltd.｜granville_oshime｜🔥絶好調｜⚪妥当｜PASS｜終値1,271｜💰12.7万円｜指値1246 SL1240.7・乖離-2.0%｜✅即時可｜⚠日程不明
  > 📌【業態】コート紙大手。写真感光材や水処理膜なども。海外売上比率大。王子HD持分。
  > 📌【いま】終値1,271円・直近5日+4.10%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— ⚠進捗遅れ
  > 📌【水準】⚪妥当（4.2/7）— PER4.02倍・PEG0.0162・52週93.4% ／ 💰単元12.7万円
  > 📌【戦略】1246円までの押し目を指値で待つ。SL1240.7円（25日線基準）
- 7846 PILOT Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,074｜💰21.3万円｜—｜⚠日程不明
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値4,230｜💰43.9万円｜—｜⚠日程不明
- 7537 Marubun Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,178｜💰21.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,715｜💰23.8万円｜—｜⚠日程不明
- 4919 Milbon Co., Ltd.｜granville_oshime｜🔥絶好調｜🟡やや割高｜PASS｜終値3,825｜💰38.2万円｜指値3780 SL3762.4・乖離-1.2%｜✅即時可｜⚠日程不明 📐進捗 上振れ 35.7%
  > 📌【業態】美容院向けヘア化粧品専業で首位。ヘアケア製品や染毛剤など。ECで個人取込。
  > 📌【いま】終値3,825円・直近5日+1.86%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）
  > 📌【水準】🟡やや割高（2.8/7）— PER26.02倍・PEG1.1・52週93.5% ／ 💰単元38.2万円
  > 📌【戦略】3780円までの押し目を指値で待つ。SL3762.4円（25日線基準）
- 6730 Axell Corporation｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,490｜💰14.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4544 H.U.Group Holdings, Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,133｜💰41.4万円｜—｜⚠日程不明 ⚡材料後出し
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値331.1｜💰3.4万円｜—｜⚠日程不明
- 456A Human Made Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜終値1,929｜💰19.3万円｜指値1852 SL1843.4・乖離-4.0%｜⏸位置不適(25日線 下向き -2.08%)｜⚠日程不明 📐進捗 上振れ 11.7%
  > 📌【業態】ストリートファッションなどを主力とするアパレルブランドを展開する。
  > 📌【いま】終値1,929円・直近5日+7.17%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】🟡やや割高（2.0/7）— PER47.75倍・PEG2.39・52週79.7% ／ 💰単元19.3万円
  > 📌【戦略】1852円までの押し目を指値で待つ。SL1843.4円（25日線基準）
- 4417 Global Security Experts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値8,410｜💰84.1万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】情報・通信業（ITコンサルティング・サイバーセキュリティ・情報セキュリティ関連）
  > 📌【いま】終値8,410円・直近5日-1.06%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠下期依存
  > 📌【水準】🔴過熱（1.0/7）— PER63.33倍・PEG1.87・52週95.8% ／ 💰単元84.1万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 1762 Takamatsu Construction Group Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,365｜💰43.7万円｜—｜⚠日程不明
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,093｜💰21.7万円｜—｜⚠日程不明 ⚡材料後出し
- 6238 FURYU CORP.｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜終値1,703｜💰17.0万円｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -10.1%
  > 📌【業態】プリントシール機、開発・販売で圧倒的。関連の消耗品や有料アプリ会員が拡大。
  > 📌【いま】終値1,703円・直近5日+1.07%（材料未確認）
  > 📌【調子】⚡好調（6/13）— ⚠進捗遅れ
  > 📌【水準】🟡やや割高（2.0/7）— PER18.04倍・PEG0.853・52週76.8% ／ 💰単元17.0万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 7976 Mitsubishi Pencil Co., Ltd.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,345｜💰34.5万円｜—｜⚠日程不明
- 2326 Digital Arts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値7,120｜💰71.2万円｜⛔提案なし(指名鮮度切れ 21営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 18.4%
  > 📌【業態】有害情報遮断フィルタリングソフトで国内首位。公共・教育機関、企業向け強化。
  > 📌【いま】終値7,120円・直近5日+13.92%（材料未確認）
  > 📌【調子】⚡好調（6/13）
  > 📌【水準】🔴過熱（1.0/7）— PER25.36倍・PEG1.85・52週99.7% ／ 💰単元71.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 21営業日)）
- 4228 Sekisui Kasei Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値742｜💰7.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7947 FP Corporation｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,240｜💰33.5万円｜—｜⚠日程不明
- 7085 Curves Holdings Co., Ltd.｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜終値1,036｜💰10.4万円｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/12(残14営業日)
  > 📌【業態】女性向けフィットネス施設「カーブス」を運営。欧米でもFC。コシダカHDからスピンオフ上場。
  > 📌【いま】終値1,036円・直近5日-0.86%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】🟡やや割高（2.0/7）— PER19.15倍・PEG1.14・52週79.7% ／ 💰単元10.4万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 3661 m-up holdings, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値969｜💰9.7万円｜指値939 SL934.5・乖離-3.1%｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 10.6%
  > 📌【業態】アーティストの有料ファンサイト運営と電子チケットが主力。関連EC事業・コンテンツ配信も。
  > 📌【いま】終値969円・直近5日+4.19%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】🔴過熱（1.4/7）— PER19.34倍・PEG1.85・52週93.3% ／ 💰単元9.7万円
  > 📌【戦略】939円までの押し目を指値で待つ。SL934.5円（25日線基準）
- 6533 Orchestra Holdings Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値2,104｜💰21.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 338A ZenmuTech,Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値4,195｜💰42.0万円｜指値3745 SL3729.1・乖離-10.7%｜⏳待機: 到達まで乖離-10.7%｜⚠日程不明 📐進捗 遅れ -25.4%
  > 📌【業態】暗号技術を応用したセキュリティ技術開発・販売など情報漏洩対策を手掛ける。
  > 📌【いま】終値4,195円・直近5日+11.87%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 質注意・⚠進捗遅れ
  > 📌【水準】🔴過熱（1.0/7）— PER37.86倍・PEG3.03・52週58.4% ／ 💰単元42.0万円
  > 📌【戦略】3745円までの押し目を指値で待つ。SL3729.1円（25日線基準）
- 8200 Ringer Hut Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値2,577｜💰25.8万円｜⛔型不一致(既に支持帯以下)｜📋カルテ窓 01/14(残16営業日) 📐進捗 上振れ 11.9%
  > 📌【業態】長崎ちゃんぽん「リンガーハット」が主力で全国にチェーン展開。とんかつ「浜勝」も。
  > 📌【いま】終値2,577円・直近5日+2.51%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】🔴過熱（1.0/7）— PER55.66倍・PEG2.01・52週81.7% ／ 💰単元25.8万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8153 Mos Food Services, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値4,830｜💰48.3万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】ファストフード大手。FC中心「モスバーガー」展開。商品開発力に定評。ダスキンと提携。
  > 📌【いま】終値4,830円・直近5日+1.68%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 質注意・⚠下期依存
  > 📌【水準】🔴過熱（0.0/7）— PER42.44倍・PEG—・52週82.5% ／ 💰単元48.3万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 9470 Gakken Holdings Co., Ltd.｜granville_oshime｜✅順調｜🟢値頃｜PASS｜終値1,079｜💰10.8万円｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】教育関連出版大手。学習参考書や図鑑で首位。高齢者施設、保育園も。
  > 📌【いま】終値1,079円・直近5日-0.19%（材料未確認）
  > 📌【調子】✅順調（4/13）
  > 📌【水準】🟢値頃（5.0/7）— PER10.24倍・PEG0.671・52週69.3% ／ 💰単元10.8万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 4418 Japan Data Science Consortium Co Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値1,092｜💰10.5万円｜—｜⚠日程不明
- 436A CyberSolutions, Inc.｜granville_oshime｜✅順調｜⚪妥当｜PASS｜終値1,557｜💰15.6万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】法人向けクラウドメールサービス等コミュニケーションツールやサイバーセキュリティ事業を展開。
  > 📌【いま】終値1,557円・直近5日+1.70%（材料未確認）
  > 📌【調子】✅順調（4/13）— 税引前代替
  > 📌【水準】⚪妥当（3.0/7）— PER20.65倍・PEG1.02・52週46.8% ／ 💰単元15.6万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 9678 Kanamoto Co., Ltd.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,720｜💰58.5万円｜—｜⚠日程不明
- 9889 JBCC Holdings Inc.｜granville_oshime｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,190｜💰21.1万円｜—｜⚠日程不明
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,385｜💰44.0万円｜—｜⚠日程不明
- 3762 TechMatrix Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,180｜💰32.1万円｜—｜⚠日程不明
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,550｜💰34.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📋カルテ窓 01/13(残15営業日)
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜PASS｜終値5,800｜💰58.0万円｜指値5700 SL5680・乖離-1.7%｜✅即時可｜⚠日程不明 📐進捗 上振れ 24.4%
  > 📌【業態】食品軽包装資材商社。食品加工業向け中心。東北・北関東地盤。M&Aで拡大。
  > 📌【いま】終値5,800円・直近5日+0.17%（材料未確認）
  > 📌【調子】✅順調（4/13）— 質注意
  > 📌【水準】🔴過熱（0.0/7）— PER28.03倍・PEG6.93・52週89.3% ／ 💰単元58.0万円
  > 📌【戦略】5700円までの押し目を指値で待つ。SL5680円（25日線基準）
- 4972 Soken Chemical & Engineering Co., Ltd.｜granville_oshime｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値5,690｜💰38.0万円｜—｜⚠日程不明
- 7128 UNISOL Holdings Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,947｜💰30.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5133 Terilogy Holdings Corporation｜granville_oshime｜➖横ばい｜⚪妥当｜PASS｜終値407｜💰4.1万円｜⛔提案なし(指名鮮度切れ 11営業日)｜⚠日程不明
  > 📌【業態】通信機器や情報セキュリティ品を輸入販売。企業システム構築と最新技術発掘に強み。
  > 📌【いま】終値407円・直近5日+11.20%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— ⚠減速・⚠進捗遅れ
  > 📌【水準】⚪妥当（3.0/7）— PER15.78倍・PEG1.75・52週40.5% ／ 💰単元4.1万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 11営業日)）
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜終値1,997｜💰19.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9824 Senshu Electric Co., Ltd.｜granville_oshime｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値7,100｜💰69.4万円｜—｜⚠日程不明
- 2004 Showa Sangyo Co., Ltd.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,965｜💰41.1万円｜—｜⚠日程不明
- 2664 Cawachi Limited｜granville_oshime｜🔻悪化｜🔴過熱｜PASS｜終値4,140｜💰41.4万円｜⛔提案なし(指名鮮度切れ 19営業日)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 13.0% ⚠業績基調が下向き（🔻悪化）
  > 📌【業態】北関東・東北にドラッグチェーン展開。超大型店に注力。調剤、雑貨、食品販売大。
  > 📌【いま】終値4,140円・直近5日-1.55%（材料未確認）
  > 📌【調子】🔻悪化（2/13）— 質注意
  > 📌【水準】🔴過熱（0.0/7）— PER30.09倍・PEG—・52週90.3% ／ 💰単元41.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 19営業日)）
- 8163 SRS HOLDINGS CO.,LTD.｜granville_oshime｜➖横ばい｜🔴過熱｜PASS｜終値2,075｜💰20.8万円｜指値2023 SL2013.5・乖離-2.5%｜✅即時可｜⚠日程不明 📐進捗 遅れ -24.8%
  > 📌【業態】関西の外食中堅。ファミレス「和食さと」主力に「さん天」「にぎり長次郎」など。
  > 📌【いま】終値2,075円・直近5日+4.32%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 質注意・⚠進捗遅れ・⚠下期依存
  > 📌【水準】🔴過熱（0.0/7）— PER34.30倍・PEG—・52週92.1% ／ 💰単元20.8万円
  > 📌【戦略】2023円までの押し目を指値で待つ。SL2013.5円（25日線基準）
- 8255 Axial Retailing, Inc.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値1,411｜💰14.8万円｜—｜⚠日程不明
- 3932 Akatsuki, Inc.｜granville_oshime｜取得不可｜🟢値頃｜FAIL_INSEN｜終値1,527｜💰15.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,244｜💰22.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3182 Oisix Inc.｜granville_oshime｜取得不可｜⏸判定不能｜PASS｜終値1,730｜💰17.3万円｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】有機野菜・青果物、加工品をネット販売。移動店舗、直納強化。傘下にシダックス。
  > 📌【いま】終値1,730円・直近5日+2.43%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER10.15倍・PEG—・52週66.3% ／ 💰単元17.3万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 7616 Colowide Co., Ltd.｜granville_oshime｜取得不可｜⏸判定不能｜PASS｜終値2,450｜💰24.5万円｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】外食大手。居酒屋中心に直営展開。傘下にレインズ、アトム、カッパクリエ、大戸屋など。
  > 📌【いま】終値2,450円・直近5日+2.04%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER123.74倍・PEG—・52週87.7% ／ 💰単元24.5万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8179 Royal Holdings Co., Ltd.｜granville_oshime｜—｜－未評価（次回①-9で算定）｜PASS｜終値1,704｜💰17.0万円｜指値1686 SL1677.9・乖離-1.1%｜✅即時可｜⚠日程不明
  > 📌【業態】外食老舗。「ロイヤルホスト」・「てんや」展開。主力のホテル運営や機内食など多角化。
  > 📌【いま】終値1,704円・直近5日+1.01%（材料未確認）
  > 📌【調子】—（—/13）
  > 📌【水準】－未評価（次回①-9で算定）（—/7）— PER—倍・PEG—・52週88.0% ／ 💰単元17.0万円
  > 📌【戦略】1686円までの押し目を指値で待つ。SL1677.9円（25日線基準）
- 7360 ONDECK Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値882｜💰8.7万円｜—｜📋カルテ窓 01/13(残15営業日)
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値992｜💰10.0万円｜—｜📋カルテ窓 01/14(残16営業日)
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値216｜💰2.0万円｜—｜⚠日程不明
- 3696 CERES INC.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,820｜💰18.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8050 SEIKO GROUP CORPORATION｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値8,024｜💰80.8万円｜—｜⚠日程不明
- 150A JSH Co.,Ltd.｜granville_rebound｜🔥絶好調｜⚪妥当｜PASS｜終値818｜💰8.2万円｜終値指値818 SL676｜✅即時可｜⚠日程不明
  > 📌【業態】障がい者雇用支援の農園や訪問看護・診療サービスなどを手掛ける。
  > 📌【いま】終値818円・直近5日+19.77%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— ⚠進捗遅れ
  > 📌【水準】⚪妥当（4.0/7）— PER14.33倍・PEG0.0257・52週86.9% ／ 💰単元8.2万円
  > 📌【戦略】当日終値818円の指値で反転を取りにいく。SL676円（直近5日安値）
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,065｜💰31.8万円｜—｜⚠日程不明
- 9104 Mitsui O.S.K.Lines,Ltd.｜granville_rebound｜⚡好調｜💎割安｜PASS｜終値6,695｜💰67.0万円｜⛔提案なし(指名鮮度切れ 20営業日)｜⚠日程不明 📐進捗 遅れ -11.1%
  > 📌【業態】海運大手。鉄鉱石、タンカー、LNG船、不定期便強み。コンテナ船は統合。環境に注力。
  > 📌【いま】終値6,695円・直近5日+1.01%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠進捗遅れ
  > 📌【水準】💎割安（6.0/7）— PER7.67倍・PEG0.113・52週68.8% ／ 💰単元67.0万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 3377 BIKE-O & Co., Ltd.｜granville_rebound｜⚡好調｜🟢値頃｜PASS｜終値427｜💰4.3万円｜⛔提案なし(指名鮮度切れ 15営業日)｜📋カルテ窓 01/13(残15営業日) 📐進捗 上振れ 12.1%
  > 📌【業態】中古バイク買い取り最大手。専門店「バイク王」で買い取り・小売を全国展開。
  > 📌【いま】終値427円・直近5日-1.61%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠減速
  > 📌【水準】🟢値頃（5.6/7）— PER8.15倍・PEG0.21・52週53.1% ／ 💰単元4.3万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 4937 Waqoo Inc.｜granville_rebound｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,035｜💰20.2万円｜—｜⚠日程不明
- 6184 Kamakura Shinsho, Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜PASS｜終値554｜💰5.5万円｜終値指値554 SL534｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】ネットで葬儀や仏壇、お墓を中心としたサイト運営。出版も。介護、相続サイト拡大。
  > 📌【いま】終値554円・直近5日+3.17%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠下期依存
  > 📌【水準】⚪妥当（4.0/7）— PER20.75倍・PEG0.46・52週53.9% ／ 💰単元5.5万円
  > 📌【戦略】当日終値554円の指値で反転を取りにいく。SL534円（直近5日安値）
- 7083 AHC Group Inc｜granville_rebound｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,060｜💰10.1万円｜—｜📋カルテ窓 01/15(残17営業日)
- 6638 Mimaki Engineering Co., Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,960｜💰19.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4052 Ficha Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値568｜💰5.5万円｜—｜⚠日程不明
- 4840 TriIs Incorporated｜granville_rebound｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜終値721｜💰7.7万円｜—｜⚠日程不明
- 3843 FreeBit Co., Ltd.｜granville_rebound｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,841｜💰20.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 ⚡材料後出し
- 4849 en Inc.｜granville_rebound｜⚠減速｜⏸判定不能（時価総額不整合）｜FAIL_UWAHIGE｜終値1,637｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8070 Tokyo Sangyo Co., Ltd.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値1,255｜💰12.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3845 I-Freek Mobile Inc.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜終値282｜💰2.8万円｜—｜⚠日程不明
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可｜💎割安｜FAIL_INSEN｜終値276｜💰2.8万円｜—｜⚠日程不明
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算)｜🟢値頃｜FAIL_INSEN｜終値1,004｜💰10.2万円｜—｜📋カルテ窓 01/13(残15営業日)
- 8541 Ehime Bank, Ltd.｜granville_rebound｜—｜—｜FAIL_INSEN｜終値2,568｜💰—｜—｜⚠日程不明
## 変化点銘柄
- 265A Hmcomm Inc.｜changepoint｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値573｜💰5.4万円｜—｜⚠日程不明
- 7695 Reform Technology, Inc.｜changepoint｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値852｜💰8.5万円｜—｜⚠日程不明
- 6254 Nomura Micro Science Co., Ltd.｜changepoint｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値2,479｜💰21.9万円｜—｜⚠日程不明
- 6866 Hioki E.E. Corporation｜changepoint｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値8,930｜💰86.5万円｜—｜⚠日程不明
- 4187 Osaka Organic Chemical Industry Ltd.｜changepoint｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値5,180｜💰50.2万円｜—｜📋カルテ窓 01/07(残12営業日)
- 7318 Serendip Holdings Co.,Ltd.｜changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値852｜💰8.7万円｜—｜⚠日程不明
- 4368 Fuso Chemical Co.,Ltd.｜changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,931｜💰28.0万円｜—｜⚠日程不明
- 6136 OSG CORP｜changepoint｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,378｜💰32.7万円｜—｜📋カルテ窓 01/13(残15営業日)
- 8084 Ryoden Corporation｜changepoint｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,278｜💰22.8万円｜—｜⚠日程不明
- 9218 メンタルヘルステクノロジーズ｜changepoint｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値793｜💰7.8万円｜—｜⚠日程不明
- 5590 NETSTARS Co.,Ltd.｜changepoint｜⚡好調｜💎割安｜FAIL_INSEN｜終値633｜💰6.4万円｜—｜⚠日程不明
- 593A Tier IV, Inc.｜changepoint｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,646｜💰15.6万円｜—｜📑TOPIX新規採用（10/30 組入） ⚠日程不明
- 6597 HPC SYSTEMS Inc.｜changepoint｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値2,730｜💰25.4万円｜—｜⚠日程不明
- 4071 Plus Alpha Consulting Co.,Ltd.｜changepoint｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,901｜💰19.1万円｜—｜⚠日程不明
- 4493 Cyber Security Cloud, Inc.｜changepoint｜➖横ばい｜🟡やや割高｜PASS｜終値2,601｜💰26.0万円｜⛔提案なし(指名鮮度切れ 20営業日)｜⚠日程不明
  > 📌【業態】人工知能(AI)技術を活用したサイバーセキュリティサービスの開発・提供を手掛ける。
  > 📌【いま】終値2,601円・直近5日+32.70%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 質注意・⚠減速
  > 📌【水準】🟡やや割高（2.0/7）— PER33.52倍・PEG36.6・52週39.1% ／ 💰単元26.0万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 546A Miraini Holdings Co., Ltd.｜changepoint｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜終値2,153｜💰20.9万円｜—｜⚠日程不明
- 3993 PKSHA Technology Inc.｜changepoint｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,901｜💰28.2万円｜—｜⚠日程不明
- 4375 Safie Inc.｜changepoint｜取得不可｜🟢値頃｜FAIL_INSEN｜終値693｜💰7.1万円｜—｜⚠日程不明
## 📡常駐観測（sr_universe のみ）
- 5020 ENEOSホールディングス｜sr_universe｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,174.5｜💰11.5万円｜—｜⚠日程不明
- 5802 住友電気工業｜sr_universe｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,520｜💰14.2万円｜—｜⚠日程不明
- 7013 IHI｜sr_universe｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値2,409.5｜💰25.2万円｜—｜⚠日程不明
- 7201 日産自動車｜sr_universe｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値228.5｜💰2.5万円｜—｜⚠日程不明
- 6594 ニデック｜sr_universe｜⚡好調｜⚪妥当｜PASS｜終値2,105｜💰21.1万円｜📡常駐観測（提案なし）｜⚠日程不明 ⚡材料後出し
  > 📌【業態】精密小型モーター大手。HDD用で世界首位。車載用など中大型に積極。
  > 📌【いま】終値2,105円・直近5日+22.03%・📌Notice Regarding Non-Compliance with Material Standards under the Food Sanitation Act for Subsidiary Ice Maker Pump Components
  > 📌【調子】⚡好調（7/13）— 税引前代替・赤字→黒字転換
  > 📌【水準】⚪妥当（4.0/7）— PER24.14倍・PEG0.177・52週41.0% ／ 💰単元21.1万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 7011 三菱重工業｜sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,162｜💰30.3万円｜—｜⚠日程不明
- 8830 住友不動産｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,578｜💰36.2万円｜—｜⚠日程不明
- 8267 イオン｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,101｜💰11.7万円｜—｜📋カルテ窓 01/13(残15営業日)
- 5713 住友金属鉱山｜sr_universe｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値6,158｜💰59.2万円｜—｜⚠日程不明
- 9603 エイチ・アイ・エス｜sr_universe｜✅順調｜💎割安｜FAIL_INSEN｜終値891｜💰9.3万円｜—｜⚠日程不明
- 6301 小松製作所｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜終値5,968｜💰58.5万円｜—｜⚠日程不明
- 7012 川崎重工業｜sr_universe｜✅順調｜💎割安｜FAIL_INSEN｜終値1,786.5｜💰17.7万円｜—｜⚠日程不明
- 6920 レーザーテック｜sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値38,260｜💰374.9万円｜—｜⚠日程不明
- 3289 東急不動産ホールディングス｜sr_universe｜➖横ばい｜💎割安｜PASS｜終値1,188.5｜💰11.9万円｜📡常駐観測（提案なし）｜⚠日程不明 📐進捗 遅れ -14.4%
  > 📌【業態】総合不動産大手。首都圏で住宅事業。商業ビルが収益源。リゾート開発、再エネ等。
  > 📌【いま】終値1,188.5円・直近5日+0.30%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— ⚠減速・⚠進捗遅れ・⚠下期依存
  > 📌【水準】💎割安（6.0/7）— PER8.49倍・PEG0.951・52週7.4% ／ 💰単元11.9万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 8951 日本ビルファンド投資法人｜sr_universe｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値125,700｜💰12.5万円｜—｜⚠日程不明 ⚡材料後出し
- 7182 ゆうちょ銀行｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,766.5｜💰27.4万円｜—｜⚠日程不明
- 4519 中外製薬｜sr_universe｜取得不可｜⚪妥当｜PASS｜終値7,093｜💰70.9万円｜📡常駐観測（提案なし）｜⚠日程不明
  > 📌【業態】医薬品大手。ロシュ傘下で、タミフルなど拡大。抗がん、関節リウマチ剤が主力。
  > 📌【いま】終値7,093円・直近5日-1.68%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⚪妥当（3.0/7）— PER—倍・PEG—・52週23.7% ／ 💰単元70.9万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 7741 HOYA｜sr_universe｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_INSEN｜終値24,910｜💰246.8万円｜—｜⚠日程不明
- 8031 三井物産｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値4,572｜💰45.5万円｜—｜⚠日程不明 ⚡材料後出し
- 8058 三菱商事｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_INSEN｜終値4,961｜💰50.8万円｜—｜⚠日程不明
- 8306 三菱UFJフィナンシャル・グループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値2,997.5｜💰29.6万円｜—｜⚠日程不明
- 8316 三井住友フィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値2,899｜💰28.5万円｜—｜⚠日程不明
- 8411 みずほフィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値7,353｜💰70.3万円｜—｜⚠日程不明
- 8591 オリックス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値5,260｜💰51.0万円｜—｜⚠日程不明
- 8601 大和証券グループ本社｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,659｜💰16.2万円｜—｜⚠日程不明 ⚡材料後出し
- 8604 野村ホールディングス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,377.5｜💰13.4万円｜—｜⚠日程不明 ⚡材料後出し
## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 6862 Minato Holdings Inc.｜FAIL_INSEN｜📌ミナトホールディングスグループのインテグ 宮城県内のフリースクール情報サイトの制作に協力～不登校の子どもや保護者に、地域の学びの場の情報を届ける～
- 6264 Marumae Co., Ltd.｜FAIL_INSEN｜📌Notice of Disposal of Treasury Shares as Restricted Stock Compensation
- 146A Columbia Works Inc.｜FAIL_UWAHIGE｜📌物件取得に伴う資金借入に関するお知らせ（財務上の特約が付された金銭消費貸借契約の締結）
- 9556 INTLOOP, Inc.｜FAIL_INSEN｜📌新株予約権（有償ストック・オプション及び税制適格ストック・オプション） の発行に関するお知らせ
- 4771 F&M Co., Ltd.｜PASS｜📌三菱UFJ銀行の法人向けデジタル金融サービス「BizMO」利用企業に「F&M Club for BizMO」を提供へ
- 6080 M&A Capital Partners Co. Ltd.｜FAIL_INSEN｜📌当社代表取締役社長が保有する株式の当社及び当社子会社の役員及び従業員に対する贈与に関するお知らせ
- 4751 CyberAgent Incorporated｜FAIL_INSEN｜📌Corporate Governance Report Dec 18, 2026
- 7337 Hirogin Holdings, Inc.｜FAIL_INSEN｜📌Temporary Suspension of Provision of Tickets for Hiroshima Museum of Art Under Shareholder Benefit Program
- 9983 ファーストリテイリング｜FAIL_UWAHIGE｜📌Notice of FAST RETAILING CO., LTD. related to the issuance of stock-based compensation stock option (share subscription rights)
- 2914 日本たばこ産業｜FAIL_INSEN｜📌Notice of Receipt of Dividend from JT's Consolidated Subsidiary
- 9007 Odakyu Electric Railway Co., Ltd.｜PASS｜📌(November) Monthly Report of Operations (preliminary figures)
- 4704 トレンドマイクロ｜PASS｜📌Trend Micro Announces Final Terms of Stock Acquisition Rights to be issued as Stock Options
- 3252 JINUSHI Co.,Ltd.｜PASS｜📌個人投資家向けIRセミナー書き起こし記事（Q＆A含む）公開のお知らせ
- 3486 Global Link Management Inc.｜FAIL_INSEN｜📌販売用不動産（信託受益権）の仕入に関するお知らせ－東京都江東区
- 7716 Nakanishi Inc.｜FAIL_INSEN｜📌Notice Regarding Change in Specified Subsidiary (Establishment of a Subsidiary in Vietnam)
- 9823 Mammy Mart Holdings Corporation｜FAIL_UWAHIGE｜📌当社及びグループ会社の役員体制に関するお知らせ
- 3231 Nomura Real Estate Holdings, Inc.｜FAIL_INSEN｜📌Notice Concerning the Introduction of a Shareholder Benefits Program
- 4544 H.U.Group Holdings, Inc.｜FAIL_INSEN｜📌Notice Concerning Cancellation of Treasury Stock
- 2602 Nisshin OilliO Group, Ltd.｜FAIL_INSEN｜📌Supplementary Information Regarding Today’s Announcements
- 3843 FreeBit Co., Ltd.｜FAIL_UWAHIGE｜📌2027年４月期 第2四半期決算説明動画 「ログミーFinance 書き起こし」記事掲載のお知らせ
- 6594 ニデック｜PASS｜📌Notice Regarding Non-Compliance with Material Standards under the Food Sanitation Act for Subsidiary Ice Maker Pump Components
- 8951 日本ビルファンド投資法人｜FAIL_INSEN｜📌Notice of Acquisition of Domestic Real Estate Trust Beneficiary Interests (Yokohama ST Bldg.: Additional Acquisition)
- 8031 三井物産｜FAIL_UWAHIGE｜📌Progress on Share Repurchase
- 8601 大和証券グループ本社｜FAIL_INSEN｜📌大和総研、品質管理部門に「Quality-AI課」を創設、 AIによる新たな業務運営モデルを実現
- 8604 野村ホールディングス｜FAIL_INSEN｜📌Nomura Securities Acquires Shares of SENSHUKAI CO., LTD.
## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&page=1〜59（12/17 20:30 以降〜実行時点の掲載分 681件。base_day 15:00 以降は⚡材料後出しの判定に使用）・フォールバックなし・①-9へ引き渡し 0件
- 🔁 8031 三井物｜12-18 12:00｜「自己株式取得に係る事項の決定及び自己株式消却に係る事項の決定」の一部変更並びに新たな自己株式取得に係る事項の決定及び自己株式消却に係る事項の決定
- 🔁 3675 クロスマーケ｜12-18 12:00｜自己株式の取得状況及び取得終了に関するお知らせ
- 🔁 5020 ＥＮＥＯＳ｜12-18 13:00｜自己株式取得に係る事項の決定および自己株式の消却に関するお知らせ
- 🔁 8031 三井物｜12-18 17:00｜自己株式の取得状況（途中経過）
- 📌 9166 ＧＥＮＤＡ｜12-18 08:30｜“『モンスターハンターワイルズ』”のぬいぐるみを北米拠点にて展開開始
- 📌 4888 ステラファ｜12-18 09:00｜皮膚血管肉腫を対象としたステボロニンの製造販売承認事項一部変更承認取得に関するお知らせ
- 📌 147A ソラコム｜12-18 11:00｜IoTシステム設計ガイド「アーキテクチャーセンター」に、セキュリティの設計ガイド5本を追加
- 📌 153A カウリス｜12-18 11:00｜40社以上の金融機関が利用する不正検知プラットフォーム「Fraud Alert」が進化。
- 📌 7944 ローランド｜12-18 11:10｜ローランド、CDP気候変動分野で3年連続「Ｂ」スコアを取得
- 📌 7944 ローランド｜12-18 11:10｜AIを活用した研究開発プロジェクト『Project LYDIA』がAIクリエイティビティの優れたプロジェクトを表彰する「AICA 2026」を受賞
- 📌 8031 三井物｜12-18 12:00｜Partial Amendments to“Share Repurchase & Cancellation of Treasury Stock”& Resolution on Additional Share Repurchase & Cancellation of Treasury Stock
- 📌 3675 クロスマーケ｜12-18 12:00｜Notice Regarding Status and Completion of Acquisition of Treasury Shares
- 📌 3696 セレス｜12-18 12:00｜Summary of Results of the Board Effectiveness Evaluation
- 📌 3696 セレス｜12-18 12:00｜当社取締役会の実効性に関する評価結果の概要について
- 📌 6723 ルネサス｜12-18 12:00｜Regarding Acquisition of Aras Corporation
- 📌 6723 ルネサス｜12-18 12:00｜Aras社の株式取得（子会社化）に関するお知らせ
- 📌 9603 ＨＩＳ｜12-18 12:00｜HIS、韓国「OLIVE YOUNG」と協業開始
- 📌 4187 大有機｜12-18 13:00｜Notice Concerning Operation of Solar Power Generation Facility under On-Site PPA at Sakata Plant
- 📌 4187 大有機｜12-18 13:00｜当社酒田工場におけるオンサイトPPAによる太陽光発電設備の稼働に関するお知らせ
- 📌 4441 トビラシステ｜12-18 13:00｜トビラシステムズ「詐欺トレンドレポート2026」を公開
- 📌 5020 ＥＮＥＯＳ｜12-18 13:00｜Notice of Resolution to Acquire Treasury Shares and Cancellation of Treasury Shares
- 📌 5020 ＥＮＥＯＳ｜12-18 13:00｜Notice Regarding Changes in Trade Names
- 📌 5020 ＥＮＥＯＳ｜12-18 13:00｜商号の変更に関するお知らせ
- 📌 4527 ロート｜12-18 13:30｜株式会社マリン・プロフーズへの出資及び事業連携に関するお知らせ
- 📌 9531 東ガス｜12-18 14:00｜Notice Regarding Absorption-type Merger (Simplified Merger and Short-form Merger) of Wholly Owned Subsidiary (Prominet Power Co., Ltd.)
- 📌 9531 東ガス｜12-18 14:00｜完全子会社（プロミネットパワー株式会社）の 吸収合併（簡易吸収合併・略式吸収合併）に関するお知らせ
- 📌 7716 ナカニシ｜12-18 15:00｜Notice Regarding Change in Specified Subsidiary (Establishment of a Subsidiary in Vietnam)
- 📌 7716 ナカニシ｜12-18 15:00｜特定子会社の異動（ベトナムにおける子会社設立）に関するお知らせ
- 📌 9823 マミーマート｜12-18 15:00｜当社及びグループ会社の役員体制に関するお知らせ
- 📌 8601 大和｜12-18 15:30｜Daiwa Securities Group Inc. to Announce Third Quarter Earnings Results on February 1st
- 📌 8601 大和｜12-18 15:30｜2026年度第3四半期の決算発表予定日時について
- 📌 2914 ＪＴ｜12-18 15:30｜Notice of Receipt of Dividend from JT's Consolidated Subsidiary
- 📌 2914 ＪＴ｜12-18 15:30｜連結子会社からの配当金受領に関するお知らせ
- 📌 3231 野村不ＨＤ｜12-18 15:30｜Notice Concerning the Introduction of a Shareholder Benefits Program
- 📌 3231 野村不ＨＤ｜12-18 15:30｜株主優待制度の新設に関するお知らせ
- 📌 3252 地主｜12-18 15:30｜個人投資家向けIRセミナー書き起こし記事（Q＆A含む）公開のお知らせ
- 📌 3843 フリービット｜12-18 15:30｜2027年４月期 第2四半期決算説明動画 「ログミーFinance 書き起こし」記事掲載のお知らせ
- 📌 4544 ＨＵグループ｜12-18 15:30｜Notice Concerning Cancellation of Treasury Stock
- 📌 4544 ＨＵグループ｜12-18 15:30｜自己株式の消却に関するお知らせ
- 📌 6080 Ｍ＆Ａキャピ｜12-18 15:30｜当社代表取締役社長が保有する株式の当社及び当社子会社の役員及び従業員に対する贈与に関するお知らせ
- 📌 8604 野村｜12-18 15:30｜Nomura Securities Acquires Shares of SENSHUKAI CO., LTD.
- 📌 8604 野村｜12-18 15:30｜野村證券株式会社による千趣会（コード番号8165）の取得に関するお知らせ
- 📌 8951 ビルファンド｜12-18 15:30｜Notice of Acquisition of Domestic Real Estate Trust Beneficiary Interests (Yokohama ST Bldg.: Additional Acquisition)
- 📌 8951 ビルファンド｜12-18 15:30｜国内不動産信託受益権の取得に関するお知らせ（横浜ＳＴビル（追加取得））
- 📌 9007 小田急｜12-18 15:30｜(November) Monthly Report of Operations (preliminary figures)
- 📌 9007 小田急｜12-18 15:30｜2026年11月　月次営業概況（速報）に関するお知らせ
- 📌 9983 ファストリ｜12-18 15:30｜Notice of FAST RETAILING CO., LTD. related to the issuance of stock-based compensation stock option (share subscription rights)
- 📌 9983 ファストリ｜12-18 15:30｜株式報酬型ストックオプション（新株予約権）の発行内容確定に関するお知らせ
- 📌 4751 サイバー｜12-18 15:35｜コーポレート・ガバナンスに関する報告書 2026/12/18
- 📌 4751 サイバー｜12-18 15:40｜Corporate Governance Report Dec 18, 2026
- 📌 146A コロンビア｜12-18 16:00｜物件取得に伴う資金借入に関するお知らせ（財務上の特約が付された金銭消費貸借契約の締結）
- 📌 146A コロンビア｜12-18 16:00｜期末配当予想の修正（増配）及び配当方針の変更に関するお知らせ
- 📌 2602 日清オイリオ｜12-18 16:00｜Supplementary Information Regarding Today’s Announcements
- 📌 2602 日清オイリオ｜12-18 16:00｜本日公表事項に関する補足説明について
- 📌 2602 日清オイリオ｜12-18 16:00｜イタリアにおける子会社の増資（連結子会社化・特定子会社化）および食用油脂加工工場の新設に関するお知らせ
- 📌 2602 日清オイリオ｜12-18 16:00｜Announcement Regarding Acquisition of Equity Interests in Boyd Station, LLC to Make It a Subsidiary
- 📌 2602 日清オイリオ｜12-18 16:00｜Boyd Station, LLC の持分取得（子会社化）に関するお知らせ
- 📌 2602 日清オイリオ｜12-18 16:00｜Announcement Regarding Capital Increase of Subsidiary (to Make It a Consolidated Subsidiary and a Specified Subsidiary) and Construction of a New Edib
- 📌 4771 Ｆ＆Ｍ｜12-18 16:00｜三菱UFJ銀行の法人向けデジタル金融サービス「BizMO」利用企業に「F&M Club for BizMO」を提供へ
- 📌 7337 ひろぎんＨＤ｜12-18 16:00｜Temporary Suspension of Provision of Tickets for Hiroshima Museum of Art Under Shareholder Benefit Program
- 📌 7337 ひろぎんＨＤ｜12-18 16:00｜株主優待制度における「ひろしま美術館招待券」進呈の一時休止について
- 📌 8601 大和｜12-18 16:00｜大和総研、品質管理部門に「Quality-AI課」を創設、 AIによる新たな業務運営モデルを実現
- 📌 4704 トレンド｜12-18 16:15｜Trend Micro Announces Final Terms of Stock Acquisition Rights to be issued as Stock Options
- 📌 4704 トレンド｜12-18 16:15｜ストックオプション（新株予約権）の発行内容確定に関するお知らせ
- 📌 6264 マルマエ｜12-18 16:30｜Notice of Disposal of Treasury Shares as Restricted Stock Compensation
- 📌 6264 マルマエ｜12-18 16:30｜譲渡制限付株式報酬としての自己株式の処分に関するお知らせ
- 📌 3486 グロバルＬＭ｜12-18 17:00｜販売用不動産（信託受益権）の仕入に関するお知らせ－東京都江東区
- 📌 6862 ミナトＨＤ｜12-18 17:00｜ミナトホールディングスグループのインテグ 宮城県内のフリースクール情報サイトの制作に協力～不登校の子どもや保護者に、地域の学びの場の情報を届ける～
- 📌 8031 三井物｜12-18 17:00｜Progress on Share Repurchase
- 📌 9556 イントループ｜12-18 17:00｜新株予約権（有償ストック・オプション及び税制適格ストック・オプション） の発行に関するお知らせ
- 📌 6594 ニデック｜12-18 18:00｜Notice Regarding Non-Compliance with Material Standards under the Food Sanitation Act for Subsidiary Ice Maker Pump Components
- 📌 6594 ニデック｜12-18 18:00｜当社子会社の冷蔵庫製氷機用給水ポンプの一部部品における食品衛生法に基づく材質規格不適合に関するお知らせとお詫びについて
## 総当りゲート
### method（257）
- PASS 56: 4434 7047 4771 5136 4743 1960 7261 7545 3279 2726 6412 3349 9303 7956 8966 9627 3880 4967 7157 7747 9433 9432 3407 7832 4452 4568 9020 9201 8766 5401 4661 7203 8795 3382 4689 3197 9861 8804 2809 3087 2801 2229 2670 9007 9042 4912 9602 3397 2502 3003 9064 2503 9887 3048 9936 4704
- PASS_DOJI 1: 9166
- FAIL_UWAHIGE 69: 8704 212A 6418 4377 146A 4053 6387 558A 7678 7409 618A 3498 4061 3116 4887 9621 8022 6432 3769 9024 3038 6463 3086 6460 6141 2433 4506 4755 9308 3994 9434 1969 1980 6367 6861 4062 6857 6758 4307 4502 4684 1801 8802 9983 1812 7267 4911 3028 9143 3092 8113 8252 2269 2702 9531 9532 2875 9021 2810 7649 9948 7419 3563 3050 9041 2695 9022 2002 3088
- FAIL_INSEN 131: 3374 6167 6998 6570 7480 6862 4238 5027 421A 3475 6264 135A 3915 4286 5537 147A 3675 9211 286A 9556 3556 4058 8151 9560 4441 3798 4259 3560 4175 7685 8336 8346 5741 6474 3186 4188 6914 8386 7550 8393 1968 8919 2782 4633 9069 4784 7564 9536 8233 6877 3291 4272 8923 4975 6080 9336 1662 3097 4095 4776 4043 3099 9843 2685 9008 7821 7381 7389 8343 8304 8359 8399 4324 5831 8600 7173 8544 319A 4527 4751 7337 8358 8616 8698 3131 446A 1961 4063 6505 9501 6834 7433 8035 6613 6779 6762 6981 7735 6752 9960 6988 5208 6501 2802 6146 6723 9984 9202 8952 4716 8309 6963 4005 5367 1605 2914 4478 3391 4680 8282 2587 9616 7630 8276 2730 7581 4927 7516 8218 8194 408A
### granville（139）
- PASS 35: 3252 2678 3479 1925 1928 7988 8801 2001 3765 8253 9890 3864 4919 456A 4417 6238 2326 7085 3661 338A 8200 8153 9470 436A 7504 5133 2664 8163 3182 7616 8179 150A 9104 3377 6184
- PASS_DOJI 1: 2432
- FAIL_UWAHIGE 36: 4587 8697 3402 7944 8803 2429 3569 6371 4091 2206 1820 9279 7239 9823 9003 8273 2267 7181 9551 153A 6533 9889 3399 3762 4343 4972 6196 8255 4616 3753 4431 4937 4840 3843 4849 3845
- FAIL_INSEN 67: 7995 6315 4027 4406 5411 6013 1945 6482 8012 4023 141A 9075 1938 6473 1941 3486 8934 9882 4888 7716 9302 1417 6284 5423 2264 3231 5461 1860 9031 4041 1982 6072 8425 5101 8103 9344 4994 4611 3053 7846 8173 7537 6730 4544 8410 1762 2602 7976 4228 7947 4418 9678 7128 9824 2004 3932 4933 7360 3696 8050 7083 6638 4052 8070 4192 3077 8541
### changepoint（18）
- PASS 1: 4493
- FAIL_UWAHIGE 5: 6254 6866 4187 593A 6597
- FAIL_INSEN 12: 265A 7695 7318 4368 6136 8084 9218 5590 4071 546A 3993 4375
### universe（26）
- PASS 3: 6594 3289 4519
- FAIL_UWAHIGE 6: 5020 7013 7011 6920 8031 8591
- FAIL_INSEN 17: 5802 7201 8830 8267 5713 9603 6301 7012 8951 7182 7741 8058 8306 8316 8411 8601 8604
- 除籍（first_seen から30暦日超・SBIグループ登録解除候補）: 9107 Kawasaki Kisen Kaisha, Ltd. 5201 AGC Inc. 7004 Kanadevia Corporation 9037 Hamakyorex Co., Ltd. 8508 J Trust Co., Ltd. 1663 K&O Energy Group, Inc. 6277 Hosokawa Micron Corporation 9962 ミスミグループ本社（ミスミＧ） 3091 ブロンコビリー 4182 三菱ガス化学 6643 戸上電機製作所 6227 AIメカテック 3401 Teijin Limited 9513 Electric Power Development Co., Ltd. 4528 ONO Pharmaceutical Co., Ltd. 9065 Sankyu Inc. 7970 Shin-Etsu Polymer Co., Ltd. 3697 SHIFT, Inc. 7609 Daitron Co., Ltd. 3909 Showcase, Inc. (Japan) 5033 Nulab Inc. 4040 NANKAI CHEMICAL COMPANY LIMITED 3858 Ubiquitous AI Corporation
## 機械詳細
- 評価 440（pool 440）・SKIP 0・log 追記 1件
- 判定: PASS 95／PASS_DOJI 2／FAIL_UWAHIGE 116／FAIL_INSEN 227／SKIP 0
- 候補収集: 当夜指名 83銘柄（新規 32・再指名 51）・内訳 {'kenmo_momentum': 16, 'kenmo_newhigh': 2, 'choruko_reversal': 26, 'stf_kakuhen': 1, 'granville_tenkan': 10, 'granville_oshime': 10, 'granville_rebound': 1, 'ai_momentum': 2, 'ai_reversal': 1, 'sr_momentum': 6, 'dm_momentum': 5, 'dm_reversal': 3, 'changepoint': 7}・除籍 23・未マージPR由来 0（直近24hにコミットされたリモートブランチは main と本ブランチのみ）・stf_kakuhen は 12/12 採点分・常駐観測（sr_universe）82銘柄・熟成由来 0件
- ヘッドライン: PASS 全 97 件に付与（抜粋なし）・通知抜粋 10件
- gate_history: gate_history/2026-12-18.json 新規作成（verdicts 440件・nominations 83件）
- grades.json 1288銘柄/784KB・業種別PER中央値 29業種・spm 付与 1213件
- method_score 保持 64件／null 376件
- kabutan 新規取得: 決算ページ 99件（PASS+保有）・トップページ 3件（業態未取得 PASS 分 2＋業種埋め戻し 1件＝3480 は掲載なしで取得不可）・50件上限の打ち切り 0
- profile_cache 総数 1250・本夜追加 2・業種埋め戻し 0件（残り 1＝3480）・業態「未取得」で出た件数 0
- earnings_log 総数 534／本夜追記 0／リターン補完 15／日足が無く補完不可 295・gyoseki history 退避 0（再計算なし）
- pool_bars.json 443銘柄/382KB（1306 含む）
- 鮮度ゲート: 鮮度切れ除外 14件・nom_age分布 0-2:148/3-10:201/11+:91・last_seen欠損 0件
- 記録の凍結: verdicts 440件（＝評価）／nominations 83件（新規32・再指名51）／業種 付与済み423／未付与17・本夜埋め戻し 0件
- トレンド文脈: ctx {'不一致': 94, 'レンジ': 234, '不一致（長期下向き）': 56, '合致': 53, '判定不能': 3}・PASS のうち ctx 合致 12件・形態が付いた銘柄 195件
- 3日ルール: 判定2銘柄・streak≥3 1・streak=2 0・判定不可1
- 業種別PER中央値: 算出できた業種 29・spm を写せた銘柄 1213件
- 開示の分類別件数（保有のみ除く）: {'📌': 68, '🔁': 4}・⚡材料後出し 25件
- 権利情報: rights_cache 総数 626・本夜 配当更新 0件（保有は90日以内の取得済み）／優待取得 0件（minkabu は 403 応答のため未取得）・不明のまま（既存値）
- 次回決算日: 付与 254件（一覧 139/kabutan 115）／未発表 1043件・前年同期発表日 付与 867件・earnings_calendar.json 1297銘柄/211KB
- 業績グレード: 本夜の再計算なし（📢📉📊 の要再計算は recalc_queue で①-9へ・本夜追加 0件）・gyoseki_cache.next_earnings を kabutan 決算ページ値で 1件更新
- STEP 4.8 週末ブリーフ: 実行（week_open=true）
- 抜粋: 通知の【通過】10件（ラウンドロビン）
- master.json 変更行数: +10943/-11076
