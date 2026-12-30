# 夜間ゲート 2026-12-30
## サマリー
- 評価 453 / PASS 69（PASS_DOJI 0）/ 発注可能提案 39件・選抜 8件 / 市場: レンジ様子見（2026-12-30）
- 実行モード: 通常（本日 2026-12-30 水 営業日・大納会）/ base_day 2026-12-30 / week_open true（翌営業日 2027-01-04 月・連休明け）
- 📆 翌営業日 01/04: カレンダーイベントなし（T+2 01/05: カレンダーイベントなし。本日 12/30 は月末・四半期末最終営業日・連休前最終営業日。12/31〜01/03 休場。通例の米雇用統計は第1金曜 01/01 が祝日のため、公表予定の 01/08 で扱う）
- 📑指数: 低減対象 提案4件／PASS5件／プール72件・新規採用 6件（index_flags 2026-10-07 公表分）・次の低減日 01/29 第2回/8（あと19営業日）・10営業日超先のため予告なし
- 候補収集: 手法・枠・スキャン・熟成 76銘柄・新規指名 10・除籍 0
- 変化点の枝の停止: 収集 0件・本夜の除外 0件
- 業績グレードの再計算: プール銘柄は該当なし（決算経過・100日超・開示による再計算の対象 0件）。値頃感は PASS/PASS_DOJI を当日終値で計算
- 株式分割の補正: 5537 AlbaLink Co.,Ltd.（2026-12-29・1:2・PER 18.1358倍。公表値 18.2倍と照合）、6490 PILLAR Corporation（2026-12-29・1:3・PER 13.9919倍。公表値 14.0倍と照合） は、分割がキャッシュの1株数値に未反映のため計算時だけ補正（元の値は書き換えていない。①-9 での更新が必要）
## 検証結果
- V1: ✅ proposals 39＝results entry_price 39＝通知の提案 39・模擬行 0（停止中）
- V2: ✅ PASS+DOJI 69＝提案 39＋除外 25＋常駐観測 5・order_status null 0件
- V3: ✅ code重複 0件
- V4: ✅ 既存 static 変更 0件・新規 0件
- V5: ✅ 変更キー ['pipeline', 'night_gate', 'valuation_cache', 'profile_cache', 'earnings_log', 'rights_cache']・night_gate 内 ['pool', 'results', 'log']・pipeline は runs.night_gate のみ
- V6: ✅ 絵文字不整合 0件
- V9: ✅ gate_history/2026-12-30.json 新規作成・verdicts/nominations 除き night_gate_today.json と完全一致
- V10: ✅ base_day すべて 2026-12-30（模擬テンプレは停止中のため除く）
- V11: ✅ master.json +11463/-12128（W=2 往復一致・.new 経由で差し替え）・上限70,000行以内
- V12: ✅ proposals と results の順序一致（STEP 5.2(1) のキー。模擬テンプレは停止中）
- V13: ✅ grades 1316銘柄/796KB ≤800KB・業績/値頃感の和集合 1315＋業態のみ 1・20キー/型/nx一致/業種中央値再計算 一致・ix 263・pg 範囲外 0
- V14: ✅ 出所不明/写し違い 0・保持 63件 {'kenmo_momentum': 12, 'stf_kakuhen': 6, 'choruko_reversal': 15, 'dm_momentum': 7, 'ai_momentum': 5, 'sr_momentum': 8, 'granville_tenkan': 2, 'sr_reversal': 1, 'dm_reversal': 2, 'granville_oshime': 5}／null 390件
- V15: ✅ PASS 69件中 69件付与・5キー・組み立て不具合 0件（業績グレードの値そのものが「取得不可」のもの 13件）
- V16: ✅ 📊 当夜 0件・本夜追記 0・history最大 3・earnings_log 545件
- V17: ✅ pool_bars 456銘柄・先読みゼロ・保有4銘柄すべて収録・3日ルール 判定 4件
- V18: ✅ 鮮度切れ 21件すべて nom_age>10・誤除外0・全件 nom_age 保持
- V19: ✅ verdicts 453＝評価 453・12要素/ctx（判定不能 24件）・nominations 76＝last_seen==base_day・profile 既存書換 0
- V20: ✅ 1316銘柄・nx非null 214（一覧 122/個別 92）・hist有 1262・pxd 937・213KB・出典文字列なし
- V21: ✅ recent_pass 516銘柄・出所あり・当夜提案全件含む・保有情報不使用（保有のみ銘柄の混入 0件）
- V22: ✅ PASS_DOJI 0件・⏸位置不適 6件の条件成立/誤通過 0・トラップ整合・RS20 付与 453/453・RSタグ整合
- 選抜: ✅ 提案 39件のうち 8件（見ている銘柄 4・上位 4: {'momentum': 2, 'reversal': 2}）・外す枝だけの提案 7件は一覧に残り上位に入っていない・提案件数は選抜の前後で同じ
- 変化点: ✅ 変化点ウォッチからの収集 0件・プールから外した 0件・changepoint 型の提案 0件
- 公開物: ✅ 保有だけを理由にした銘柄の記載 0件・保有語 0件
- V7: ✅ 必須セクション存在（📅今週のカタリストを含む）・「模擬 」行 0
- V8: 停止中（模擬テンプレの生成停止）
## 保有アラート
- 保有4銘柄・アラート11件（詳細は通知）
## 🧾直近提案の決算接近
- 窓内（直近20営業日）の提案銘柄 516・日程不明（❓）466・🚨0／📉0／⏰9／📋2（保有情報は使っていない）
- ⏰❓未発表（直近 10/08 発表済み・前年は次回を 01/07 に発表）前年実績では近い・会社の日程は未確認 9861 吉野家ホールディングス｜最後の提案 12/30（momentum 5122・✅即時可）｜当夜 PASS
- ⏰決算 01/08(残5営業日) 3050 DCMホールディングス｜最後の提案 12/29（momentum 1735・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 01/07(残4営業日) 3382 セブン&アイ・ホールディングス｜最後の提案 12/29（reversal 2282.5・✅即時可）｜当夜 FAIL_UWAHIGE
- ⏰決算 01/06(残3営業日) 2670 エービーシー・マート｜最後の提案 12/24（momentum 3223・⏸位置不適(25MA下 -1.51%)）｜当夜 評価外
- ⏰決算 01/08(残5営業日) 3391 Tsuruha Holdings Inc.｜最後の提案 12/24（momentum 2381.5・⏸位置不適(25MA下 -2.59%)）｜当夜 FAIL_INSEN
- ⏰決算 01/07(残4営業日) 7649 Sugi Holdings Co.,Ltd.｜最後の提案 12/24（momentum 1431.5・⏸位置不適(52週 29.7%)）｜当夜 FAIL_INSEN
- ⏰決算 01/07(残4営業日) 9948 アークス｜最後の提案 12/24（momentum 3510・⏸位置不適(25MA下 -3.04%)）｜当夜 FAIL_INSEN
- ⏰決算 01/05(残2営業日) 3186 Nextage Co., Ltd.｜最後の提案 12/17（reversal 2457・✅即時可）｜当夜 FAIL_INSEN
- ⏰決算 01/07(残4営業日) 428A Cypress Holdings Co., Ltd.｜最後の提案 12/10（reversal 1419・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/18(残10営業日) 8966 HEIWA REAL ESTATE REIT Inc.｜最後の提案 12/22（reversal 122400・✅即時可）｜当夜 評価外
- 📋カルテ窓 01/18(残10営業日) 3279 Activia Properties, Inc.｜最後の提案 12/18（reversal 127700・✅即時可）｜当夜 FAIL_INSEN
## 📅今週のカタリスト
- 決算（01/04〜01/08・今夜の PASS/PASS_DOJI 銘柄）: 該当なし。直近の提案銘柄の決算は上の「🧾直近提案の決算接近」を参照
- catalyst_schedule のイベント（同期間）: 該当なし（次は 01/18 の IPO 仮条件決定予定）
- 市場イベント 01/04(月): 大発会・製造業PMI確報（12月）・米製造業PMI確報
- 市場イベント 01/05(火): マネタリーベース（12月）・米ISM製造業景況指数（12月）・米JOLTS求人件数
- 市場イベント 01/06(水): 消費者態度指数（12月）・米ADP雇用統計・CES 開幕（9日まで）
- 市場イベント 01/07(木): 毎月勤労統計（11月）・日銀支店長会議・米ISM非製造業
- 市場イベント 01/08(金): マイナーSQ・家計支出（11月）・米雇用統計（12月分・夜）
- 週末材料（大引け以降の開示と PASS 銘柄の突合）: 該当なし
- theme_watch のシグナル点灯（①-6 の直近記録）: 4475 HENNGE K.K. 🔔、4375 Safie Inc. 🔔
- 変化点ウォッチの状態（参考・提案には使わない）: 🔔 4498 サイバートラスト、4848 フルキャストホールディングス、8013 ナイガイ、9861 吉野家HD（記録 8銘柄）
- カタリストは日程であって売買理由ではない
## 前夜の結果
- PL5口座への正式な反映は週次①-11の採点で行われる。ここは参考情報
- 前夜 2026-12-29 の提案 134件 → 約定 107・不約定 27・判定不能 0（判定日 12/30 の足）
- 約定 3374 Naigai Tec Corporation｜momentum 1967 → 約定 1,967・終値 1,967（+0.00%）
- 約定 6570 Kyowa Corporation Co. Ltd.｜momentum 4135 → 約定 4,135・終値 4,170（+0.85%）
- 約定 7480 Suzuden Corporation｜momentum 3850 → 約定 3,850・終値 3,800（-1.30%）
- 約定 276A CCReB Advisors Inc.｜momentum 3260 → 約定 3,275・終値 3,155（-3.66%）
- 約定 4238 Miraial Co., Ltd.｜momentum 2007 → 約定 2,007・終値 2,003（-0.20%）
- 約定 5027 AnyMind Group Inc.｜momentum 678 → 約定 678・終値 694（+2.36%）
- 約定 3277 Sansei Landic Co., Ltd.｜momentum 816 → 約定 816・終値 827（+1.35%）
- 約定 6264 Marumae Co., Ltd.｜momentum 1556 → 約定 1,556・終値 1,546（-0.64%）
- 約定 421A Movin' Strategic Career CO.,LTD.｜momentum 4025 → 約定 4,025・終値 4,105（+1.99%）
- 約定 4434 Serverworks Co., Ltd.｜momentum 3410 → 約定 3,410・終値 3,430（+0.59%）
- 約定 8704 TRADERS HOLDINGS CO LTD｜momentum 1268 → 約定 1,268・終値 1,258（-0.79%）
- 約定 9211 f-code Inc.｜momentum 1218 → 約定 1,218・終値 1,209（-0.74%）
- 約定 6071 IBJ, Inc.｜momentum 940 → 約定 940・終値 941（+0.11%）
- 約定 146A Columbia Works Inc.｜momentum 3245 → 約定 3,245・終値 3,235（-0.31%）
- 約定 9556 INTLOOP, Inc.｜momentum 1889 → 約定 1,889・終値 1,889（+0.00%）
- 約定 3496 AZOOM CO.,LTD｜momentum 4270 → 約定 4,270・終値 4,245（-0.59%）
- 約定 2980 SRE Holdings Corp.｜momentum 1614 → 約定 1,614・終値 1,604（-0.62%）
- 約定 3560 ほぼ日｜momentum 6790 → 約定 6,790・終値 6,570（-3.24%）
- 約定 8346 The Toho Bank, Ltd.｜reversal 759 → 約定 759・終値 747（-1.58%）
- 約定 8386 The Hyakujushi Bank, Ltd.｜reversal 2374 → 約定 2,374・終値 2,367（-0.29%）
- 約定 8388 Awa Bank, Ltd.｜reversal 1493 → 約定 1,493・終値 1,476（-1.14%）
- 約定 8392 Oita Bank, Ltd.｜reversal 2147 → 約定 2,147・終値 2,121（-1.21%）
- 約定 8524 North Pacific Bank, Ltd.｜reversal 1056 → 約定 1,056・終値 1,046（-0.95%）
- 約定 7550 ゼンショーホールディングス｜reversal 11855 → 約定 11,855・終値 11,995（+1.18%）
- 約定 8344 Yamagata Bank, Ltd.｜reversal 3460 → 約定 3,460・終値 3,395（-1.88%）
- 約定 3116 Toyota Boshoku Corp.｜reversal 2204.5 → 約定 2,204.5・終値 2,203（-0.07%）
- 約定 2782 Seria Co., Ltd.｜reversal 3695 → 約定 3,690・終値 3,700（+0.27%）
- 約定 7350 Okinawa Financial Group, Inc.｜reversal 6210 → 約定 6,210・終値 6,150（-0.97%）
- 約定 7740 Tamron Co., Ltd.｜reversal 1226 → 約定 1,226・終値 1,234（+0.65%）
- 約定 8022 Mizuno Corporation｜reversal 3795 → 約定 3,795・終値 3,810（+0.40%）
- 約定 8923 Tosei Corporation｜reversal 1653 → 約定 1,653・終値 1,631（-1.33%）
- 約定 3097 The Monogatari Corporation｜reversal 5170 → 約定 5,160・終値 5,160（+0.00%）
- 約定 3099 三越伊勢丹ホールディングス｜reversal 1606 → 約定 1,606・終値 1,608.5（+0.16%）
- 約定 4751 CyberAgent Incorporated｜reversal 1261 → 約定 1,259・終値 1,247.5（-0.91%）
- 約定 7322 San ju San Financial Group, Inc.｜reversal 1508 → 約定 1,508・終値 1,494（-0.93%）
- 約定 7381 CCI Group, Inc.｜reversal 924 → 約定 924・終値 915（-0.97%）
- 約定 8343 Akita Bank, Ltd.｜reversal 1175 → 約定 1,175・終値 1,166（-0.77%）
- 約定 8360 Yamanashi Chuo Bank, Ltd.｜reversal 1038 → 約定 1,038・終値 1,029（-0.87%）
- 約定 8361 Ogaki Kyoritsu Bank, Ltd.｜reversal 1312 → 約定 1,312・終値 1,303（-0.69%）
- 約定 4506 Sumitomo Pharma Co.Ltd.｜reversal 1880.5 → 約定 1,880.5・終値 1,870（-0.56%）
- 約定 5831 Shizuoka Financial Group, Inc.｜reversal 2881 → 約定 2,881・終値 2,855.5（-0.89%）
- 約定 8304 Aozora Bank, Ltd.｜reversal 2812.5 → 約定 2,812.5・終値 2,807.5（-0.18%）
- 約定 8544 Keiyo Bank, Ltd.｜reversal 1879 → 約定 1,879・終値 1,870（-0.48%）
- 約定 7337 Hirogin Holdings, Inc.｜reversal 2024 → 約定 2,024・終値 2,007.5（-0.82%）
- 約定 8358 Suruga Bank Ltd.｜reversal 2345 → 約定 2,345・終値 2,333（-0.51%）
- 約定 4324 Dentsu Group Inc.｜reversal 3475 → 約定 3,475・終値 3,494（+0.55%）
- 約定 8600 TOMONY Holdings, Inc.｜reversal 848 → 約定 848・終値 839（-1.06%）
- 約定 8541 Ehime Bank, Ltd.｜reversal 2559 → 約定 2,559・終値 2,557（-0.08%）
- 約定 7173 Tokyo Kiraboshi Financial Group, Inc.｜reversal 1220.5 → 約定 1,220.5・終値 1,206（-1.19%）
- 約定 7380 Juroku Financial Group,Inc.｜reversal 1954.5 → 約定 1,954.5・終値 1,938（-0.84%）
- 約定 7184 First Bank of Toyama Ltd.｜reversal 2589 → 約定 2,589・終値 2,584（-0.19%）
- 約定 8387 Shikoku Bank Ltd.｜reversal 2939 → 約定 2,939・終値 2,908（-1.05%）
- 約定 3131 Shinden Hightex Corp.｜momentum 8290 → 約定 8,290・終値 8,420（+1.57%）
- 約定 9308 乾汽船｜momentum 2155 → 約定 2,176・終値 2,277（+4.64%）
- 約定 6521 オキサイド｜momentum 4040 → 約定 4,040・終値 3,985（-1.36%）
- 約定 6503 三菱電機｜momentum 5433 → 約定 5,433・終値 5,364（-1.27%）
- 約定 1969 Takasago Thermal Engineering Co., Ltd.｜momentum 5081 → 約定 5,081・終値 5,042（-0.77%）
- 約定 6701 NEC｜momentum 6031 → 約定 6,088・終値 6,198（+1.81%）
- 約定 9501 東京電力ホールディングス｜momentum 491.1 → 約定 491.1・終値 490.1（-0.20%）
- 約定 5411 JFEホールディングス｜momentum 1953.5 → 約定 1,953.5・終値 1,989（+1.82%）
- 約定 3407 旭化成｜momentum 1657 → 約定 1,663.5・終値 1,647.5（-0.96%）
- 約定 4307 野村総合研究所｜momentum 7569 → 約定 7,620・終値 7,753（+1.75%）
- 約定 7013 IHI｜momentum 2875 → 約定 2,875・終値 2,856.5（-0.64%）
- 約定 1801 大成建設｜momentum 12890 → 約定 12,890・終値 12,770（-0.93%）
- 約定 8802 三菱地所｜momentum 4374 → 約定 4,391・終値 4,384（-0.16%）
- 約定 9202 ANAホールディングス｜momentum 3585 → 約定 3,585・終値 3,621（+1.00%）
- 約定 1812 鹿島建設｜momentum 5088 → 約定 5,088・終値 5,072（-0.31%）
- 約定 3197 すかいらーくホールディングス｜momentum 3760 → 約定 3,760・終値 3,854（+2.50%）
- 約定 9861 吉野家ホールディングス｜momentum 4982 → 約定 4,997・終値 5,097（+2.00%）
- 約定 8252 Marui Group Co., Ltd.｜momentum 2972 → 約定 2,973・終値 2,988.5（+0.52%）
- 約定 2269 明治ホールディングス｜momentum 4801 → 約定 4,805・終値 4,831（+0.54%）
- 約定 3050 DCMホールディングス｜momentum 1735 → 約定 1,735・終値 1,721（-0.81%）
- 約定 9532 大阪ガス｜momentum 6211 → 約定 6,211・終値 6,266（+0.89%）
- 約定 2875 東洋水産｜momentum 11080 → 約定 11,080・終値 11,165（+0.77%）
- 約定 2810 ハウス食品グループ本社｜momentum 4760 → 約定 4,781・終値 4,813（+0.67%）
- 約定 9007 小田急電鉄｜momentum 1820.5 → 約定 1,825・終値 1,826.5（+0.08%）
- 約定 9064 ヤマトホールディングス｜reversal 2355.5 → 約定 2,355.5・終値 2,380（+1.04%）
- 約定 3036 ALCONIX Corporation｜momentum 3310 → 約定 3,310・終値 3,290（-0.60%）
- 約定 3205 Daidoh Limited｜momentum 818 → 約定 818・終値 815（-0.37%）
- 約定 9962 MISUMI Group Inc.｜momentum 3938 → 約定 3,943・終値 3,952（+0.23%）
- 約定 8051 Yamazen Corporation｜momentum 1909 → 約定 1,914・終値 1,914（+0.00%）
- 約定 7966 Lintec Corporation｜momentum 5460 → 約定 5,460・終値 5,470（+0.18%）
- 約定 8012 Nagase & Co., Ltd.｜momentum 1269.5 → 約定 1,269.5・終値 1,267（-0.20%）
- 約定 8697 Japan Exchange Group, Inc.｜momentum 2250 → 約定 2,260・終値 2,271（+0.49%）
- 約定 1945 Tokyo Energy & Systems Inc.｜momentum 2121 → 約定 2,121・終値 2,105（-0.75%）
- 約定 6113 AMADA Co., Ltd.｜momentum 2548.5 → 約定 2,548.5・終値 2,547（-0.06%）
- 約定 9075 Fukuyama Transporting Co., Ltd.｜momentum 6830 → 約定 6,830・終値 6,980（+2.20%）
- 約定 2429 WORLD HOLDINGS CO.,LTD｜momentum 3000 → 約定 3,000・終値 2,999（-0.03%）
- 約定 6473 JTEKT Corporation｜momentum 2318.5 → 約定 2,318.5・終値 2,328（+0.41%）
- 約定 3569 Seiren Co.,Ltd.｜momentum 3610 → 約定 3,610・終値 3,640（+0.83%）
- 約定 6371 Tsubakimoto Chain Co.｜momentum 2773 → 約定 2,773・終値 2,760（-0.47%）
- 約定 6958 CMK Corporation｜momentum 769 → 約定 769・終値 765（-0.52%）
- 約定 3479 TKP Corporation｜momentum 2091 → 約定 2,091・終値 2,093（+0.10%）
- 約定 1899 Fukuda Corporation｜momentum 4740 → 約定 4,740・終値 4,600（-2.95%）
- 約定 4914 Takasago International Corporation｜momentum 1380 → 約定 1,390・終値 1,378（-0.86%）
- 約定 9252 Last One Mile Co.,Ltd.｜momentum 4000 → 約定 4,000・終値 4,005（+0.12%）
- 約定 2206 Ezaki Glico Co., Ltd.｜momentum 5196 → 約定 5,196・終値 5,178（-0.35%）
- 約定 4403 NOF Corporation｜momentum 2744 → 約定 2,744・終値 2,743（-0.04%）
- 約定 8103 Meiwa Corporation｜momentum 1056 → 約定 1,056・終値 1,041（-1.42%）
- 約定 7716 Nakanishi Inc.｜momentum 1688 → 約定 1,688・終値 1,657（-1.84%）
- 約定 1417 MIRAIT ONE Corporation｜momentum 3830 → 約定 3,835・終値 3,855（+0.52%）
- 約定 6284 日精エー・エス・ビー機械｜momentum 8990 → 約定 8,990・終値 8,880（-1.22%）
- 約定 9890 Makiya Co., Ltd.｜momentum 1477 → 約定 1,477・終値 1,478（+0.07%）
- 約定 5334 Niterra Co.,Ltd.｜momentum 3935 → 約定 3,935・終値 3,931（-0.10%）
- 約定 1860 Toda Corporation｜momentum 1589.5 → 約定 1,589.5・終値 1,586（-0.22%）
- 約定 8273 Izumi Co., Ltd.｜momentum 1021 → 約定 1,021・終値 1,016（-0.49%）
- 約定 4826 Computer Institute Of Japan, Ltd.｜momentum 559 → 約定 559・終値 557（-0.36%）
- 不約定 6862 Minato Holdings Inc.、9341 GENOVA Inc.、1435 robot home Inc.、5892 yutori,Inc.、6387 SAMCO, Inc.、9880 Innotech Corporation、1980 ダイダン、5401 日本製鉄、3382 セブン&アイ・ホールディングス、8058 三菱商事、3091 ブロンコビリー、8227 しまむら、417A BLUE ZONES HOLDINGS CO. LTD.、8218 コメリ、7995 Valqua Ltd.、4027 Tayca Corporation、2325 NJS Co., Ltd.、6965 Hamamatsu Photonics K.K.、6951 JEOL Ltd.、8159 Tachibana Eletech Co., Ltd.、6238 FURYU CORP.、7947 FP Corporation、9889 JBCC Holdings Inc.、4418 Japan Data Science Consortium Co Ltd.、3762 TechMatrix Corporation、338A ZenmuTech,Inc.、4565 Nxera Pharma Co., Ltd.
## 模擬テンプレ
停止中（2026年12月23日 から。提案の一覧は night_gate_today.json の proposals と、選抜の印 pick を参照）
## PASS内訳
- PASS 69件 = 提案 39件（✅即時可31／⏳待機・確認足待ち2／⏸位置不適6／⏸トラップ疑い0） + 常駐観測（提案なし）5件 + 除外 25件（型不一致4（うち十字線0）/材料後出し0/鮮度切れ21/その他0）
- 除外 3556 RenetJapanGroup, Inc.｜⛔提案なし(指名鮮度切れ 19営業日)
- 除外 4188 三菱ケミカルグループ｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 6460 Sega Sammy Holdings Inc.｜⛔提案なし(指名鮮度切れ 14営業日)
- 除外 9166 GENDA Inc.｜⛔提案なし(指名鮮度切れ 14営業日)
- 除外 4062 イビデン｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 6857 アドバンテスト｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 8035 東京エレクトロン｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 6981 村田製作所｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 7735 SCREENホールディングス｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 6146 ディスコ｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 9984 ソフトバンクグループ｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 6963 ローム｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 5367 Nikkato Corporation｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 1605 INPEX｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 8795 T&Dホールディングス｜⛔提案なし(指名鮮度切れ 16営業日)
- 除外 2914 日本たばこ産業｜⛔提案なし(指名鮮度切れ 17営業日)
- 除外 9531 東京ガス｜⛔提案なし(指名鮮度切れ 20営業日)
- 除外 7630 壱番屋｜⛔型不一致(既に支持帯以下)
- 除外 4406 New Japan Chemical Co., Ltd.｜⛔提案なし(指名鮮度切れ 13営業日)
- 除外 4888 STELLA PHARMA CORPORATION｜⛔提案なし(指名鮮度切れ 15営業日)
- 除外 153A Caulis, Inc.｜⛔提案なし(指名鮮度切れ 13営業日)
- 除外 2820 Yamami Co.｜⛔型不一致(既に支持帯以下)
- 除外 7085 Curves Holdings Co., Ltd.｜⛔型不一致(既に支持帯以下)
- 除外 7504 Kohsoku Corporation｜⛔型不一致(既に支持帯以下)
- 除外 4616 Kawakami Paint Mfg.Co.,Ltd.｜⛔提案なし(指名鮮度切れ 21営業日)
- 常駐観測 5020 ENEOSホールディングス｜📡常駐観測（提案なし）
- 常駐観測 8267 イオン｜📡常駐観測（提案なし）
- 常駐観測 6301 小松製作所｜📡常駐観測（提案なし）
- 常駐観測 6920 レーザーテック｜📡常駐観測（提案なし）
- 常駐観測 8031 三井物産｜📡常駐観測（提案なし）
## 5手法銘柄
- 4249 MORIROKU COMPANY LTD.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜終値2,690｜💰27.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3374 Naigai Tec Corporation｜kenmo_momentum｜🚀確変｜🟢値頃｜PASS｜終値1,967｜💰19.7万円｜逆指値1970（上限1989.7） SL1850.9・乖離+0.2%・想定損失幅6.0%｜✅即時可｜⚠日程不明 📐進捗 上振れ 59.0%
  > 📌【業態】半導体製造装置部品商社。組立や受託製造、保守も。東エレクへ依存度大。
  > 📌【いま】終値1,967円・直近5日+2.93%（材料未確認）
  > 📌【調子】🚀確変（13/13）— 🔼加速・🔼進捗先行
  > 📌【水準】🟢値頃（5.6/7）— PER7.74倍・PEG0.085・52週52.8% ／ 💰単元19.7万円
  > 📌【戦略】当日高値超えの逆指値1970円で順張り参戦を検討。上限1989.7円・SL1850.9円目安
- 6167 FUJI DIE Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値1,266｜💰12.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 63.9%
- 6998 Nippon Tungsten Co., Ltd.｜kenmo_momentum｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値3,165｜💰31.8万円｜—｜⚠日程不明 📐進捗 上振れ 67.5%
- 6570 Kyowa Corporation Co. Ltd.｜granville_rebound/kenmo_momentum｜🚀確変｜⚪妥当｜PASS｜終値4,170｜💰41.7万円｜逆指値4195（上限4236.9） SL3938.6・乖離+0.6%・想定損失幅6.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 28.1%
  > 📌【業態】アミューズメント施設運営やゲーム機器の販売。業界、高シェア。長野から全国展開。
  > 📌【いま】終値4,170円・直近5日+12.10%（材料未確認）
  > 📌【調子】🚀確変（13/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER12.71倍・PEG0.142・52週79.4% ／ 💰単元41.7万円
  > 📌【戦略】当日高値超えの逆指値4195円で順張り参戦を検討。上限4236.9円・SL3938.6円目安
- 7480 Suzuden Corporation｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_INSEN｜終値3,800｜💰38.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6862 Minato Holdings Inc.｜kenmo_momentum｜🚀確変｜💎割安｜PASS｜終値2,961｜💰29.6万円｜逆指値2971（上限3000.7） SL2791.8・乖離+0.3%・想定損失幅6.0%｜✅即時可｜⚠日程不明 📐進捗 上振れ 33.9%｜選抜（上位）
  > 📌【業態】産業用メモリ、デバイスプログラム、ROM書込移植装置が主力。M&Aで業容拡大。
  > 📌【いま】終値2,961円・直近5日-4.33%（材料未確認）
  > 📌【調子】🚀確変（12/13）— 🔼進捗先行
  > 📌【水準】💎割安（7.0/7）— PER2.83倍・PEG0.014・52週34.2% ／ 💰単元29.6万円
  > 📌【戦略】当日高値超えの逆指値2971円で順張り参戦を検討。上限3000.7円・SL2791.8円目安
- 276A CCReB Advisors Inc.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_INSEN｜終値3,155｜💰32.4万円｜—｜—
- 4238 Miraial Co., Ltd.｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜終値2,003｜💰20.0万円｜—｜⚠日程不明 📐進捗 遅れ -30.2%
- 5027 AnyMind Group Inc.｜granville_rebound/kenmo_momentum｜🚀確変｜⚪妥当｜PASS｜終値694｜💰6.9万円｜逆指値701（上限708） SL658・乖離+1.0%・想定損失幅6.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 11.2%｜選抜（見ている銘柄）
  > 📌【業態】ブランド企業向けマーケティング支援やクリエイター向け収益化支援。海外売上が大。
  > 📌【いま】終値694円・直近5日+9.29%（材料未確認）
  > 📌【調子】🚀確変（12/13）— 税引前代替・🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER25.24倍・PEG0.323・52週60.2% ／ 💰単元6.9万円
  > 📌【戦略】当日高値超えの逆指値701円で順張り参戦を検討。上限708円・SL658円目安
- 3277 Sansei Landic Co., Ltd.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_UWAHIGE｜終値827｜💰8.1万円｜—｜⚠日程不明
- 6264 Marumae Co., Ltd.｜kenmo_momentum｜🚀確変｜💎割安｜FAIL_UWAHIGE｜終値1,546｜💰15.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 49.4%
- 421A Movin' Strategic Career CO.,LTD.｜kenmo_momentum｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜終値4,105｜💰39.8万円｜—｜⚠日程不明
- 4434 Serverworks Co., Ltd.｜kenmo_momentum/granville_oshime/kenmo_newhigh｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜終値3,430｜💰33.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8）
- 1436 GreenEnergy & Company｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,189｜💰11.8万円｜—｜⚠日程不明 📐進捗 上振れ 62.2%
- 3475 Good Com Asset Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,061｜💰10.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3696 CERES INC.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,805｜💰18.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 22.1%
- 8704 TRADERS HOLDINGS CO LTD｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,258｜💰12.7万円｜—｜⚠日程不明 📐進捗 上振れ 44.7%
- 9341 GENOVA Inc.｜kenmo_momentum/value_gap｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値597｜💰6.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -22.8% 🤷熟成
- 3915 TerraSky Co., Ltd.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,284｜💰22.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📐進捗 上振れ 34.3%
- 135A VRAIN Solution,Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,855｜💰38.2万円｜—｜—
- 212A FIT EASY Inc.｜kenmo_momentum/stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,375｜💰34.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5537 AlbaLink Co.,Ltd.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜PASS｜終値1,576｜💰15.8万円｜逆指値1578（上限1593.8） SL1482.4・乖離+0.1%・想定損失幅6.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 85.9%
  > 📌【業態】流動性が低下している不動産の買取再販やコンサルティングなどを手掛ける。
  > 📌【いま】終値1,576円・直近5日+3.01%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER18.14倍・PEG0.412・52週50.4% ／ 💰単元15.8万円
  > 📌【戦略】当日高値超えの逆指値1578円で順張り参戦を検討。上限1593.8円・SL1482.4円目安
- 6418 Japan Cash Machine Co., Ltd.｜kenmo_momentum/kenmo_newhigh/granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,607｜💰15.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 37.3%
- 4286 CL Holdings Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,091｜💰21.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 656A Allganize Holdings,Inc.｜kenmo_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,500｜💰14.2万円｜—｜⚠日程不明
- 147A SORACOM,INC.｜kenmo_momentum/granville_tenkan｜🔥絶好調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,202｜💰12.0万円｜—｜⚠日程不明 📐進捗 上振れ 17.7%
- 3675 Cross Marketing Group, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値538｜💰5.3万円｜—｜⚠日程不明 📐進捗 遅れ -80.0%
- 7318 SERENDIP HOLDINGS Co. Ltd.｜kenmo_momentum｜🔥絶好調｜💎割安｜PASS｜終値978｜💰9.8万円｜逆指値991（上限1000.9） SL930.6・乖離+1.3%・想定損失幅6.1%｜⏸位置不適(52週 13.7%)｜⚠日程不明
  > 📌【業態】中小企業をM&Aによる事業承継や再生コンサル。傘下の車部品、FA機の比重大。
  > 📌【いま】終値978円・直近5日+9.27%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）
  > 📌【水準】💎割安（7.0/7）— PER8.35倍・PEG0.229・52週13.7% ／ 💰単元9.8万円
  > 📌【戦略】当日高値超えの逆指値991円で順張り参戦を検討。上限1000.9円・SL930.6円目安
- 9211 f-code Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,209｜💰12.2万円｜—｜⚠日程不明
- 286A EUCALIA Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値728｜💰7.4万円｜—｜⚠日程不明 📐進捗 遅れ -62.7%
- 6071 IBJ, Inc.｜kenmo_momentum｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値941｜💰9.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4377 ONE CAREER Inc.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,773｜💰27.3万円｜—｜⚠日程不明 📐進捗 上振れ 15.9% 🎯2手法一致
- 146A Columbia Works Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値3,235｜💰32.1万円｜—｜⚠日程不明 📐進捗 遅れ -32.2%
- 9556 INTLOOP, Inc.｜kenmo_momentum｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,889｜💰18.9万円｜—｜⚠日程不明
- 4771 F&M Co., Ltd.｜kenmo_momentum/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,435｜💰34.9万円｜—｜⚠日程不明 📐進捗 上振れ 68.0%
- 1435 robot home Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値183｜💰1.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 24.8%
- 3556 RenetJapanGroup, Inc.｜kenmo_momentum｜⚡好調｜💎割安｜PASS｜終値948｜💰9.5万円｜—｜⛔提案なし(指名鮮度切れ 19営業日)｜⚠日程不明
  > 📌【業態】ネットリユース「NET OFF」・ネットリサイクル「ReNet」運営。自治体連携。海外から人材紹介。
  > 📌【いま】終値948円・直近5日+12.72%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼加速
  > 📌【水準】💎割安（6.0/7）— PER15.24倍・PEG0.585・52週39.7% ／ 💰単元9.5万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 19営業日)）
- 5892 yutori,Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,137｜💰21.8万円｜—｜⚠日程不明 📐進捗 上振れ 46.3%
- 4058 Toyokumo, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,135｜💰21.4万円｜—｜⚠日程不明 📐進捗 上振れ 16.9%
- 6387 SAMCO, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値7,000｜💰71.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 90.5%
- 558A SQUEEZE Inc.｜kenmo_momentum/kenmo_newhigh｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値7,180｜💰72.4万円｜—｜⚠日程不明
- 7678 ASAKUMA CO.,LTD.｜granville_oshime/kenmo_momentum/kenmo_newhigh｜⚡好調｜🔴過熱｜PASS｜終値4,685｜💰46.9万円｜逆指値4690（上限4736.9） SL4403.9・乖離+0.1%・想定損失幅6.1%｜✅即時可｜⚠日程不明 📐進捗 遅れ -19.9%
  > 📌【業態】愛知中心に「ステーキのあさくま」を店舗展開。テンポスホールディングス子会社。
  > 📌【いま】終値4,685円・直近5日+1.96%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠進捗遅れ
  > 📌【水準】🔴過熱（0.0/7）— PER120.13倍・PEG4.388・52週93.6% ／ 💰単元46.9万円
  > 📌【戦略】当日高値超えの逆指値4690円で順張り参戦を検討。上限4736.9円・SL4403.9円目安
- 2980 SRE Holdings Corp.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,604｜💰16.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8151 TOYO Corporation｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,979｜💰19.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3496 AZOOM CO.,LTD｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,245｜💰42.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7409 AeroEdge Co.,Ltd｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,345｜💰13.6万円｜—｜⚠日程不明 📐進捗 遅れ -48.1%
- 4477 BASE, Inc.｜kenmo_momentum｜⚡好調｜⚪妥当｜PASS｜終値321｜💰3.2万円｜逆指値322（上限325.2） SL301.7・乖離+0.3%・想定損失幅6.3%｜✅即時可｜⚠日程不明｜選抜（上位）
  > 📌【業態】個人・小規模企業向けECプラットフォーム「BASE」、オンライン決済サービス「PAY.JP」運営。
  > 📌【いま】終値321円・直近5日+1.90%（材料未確認）
  > 📌【調子】⚡好調（6/13）— ⚠減速・⚠下期依存
  > 📌【水準】⚪妥当（3.0/7）— PER24.69倍・PEG1.054・52週40.6% ／ 💰単元3.2万円
  > 📌【戦略】当日高値超えの逆指値322円で順張り参戦を検討。上限325.2円・SL301.7円目安
- 7047 PORT INC.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,281｜💰12.9万円｜—｜⚠日程不明 📐進捗 遅れ -47.3%
- 262A INTERMESTIC INC.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,418｜💰14.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -10.9%
- 277A WAO Holdings Inc.｜kenmo_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,650｜💰16.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📐進捗 遅れ -20.7%
- 9560 PROGRIT, Inc.｜kenmo_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,022｜💰10.0万円｜—｜—
- 5038 eWeLL Co.,Ltd｜kenmo_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,117｜💰20.9万円｜—｜⚠日程不明
- 4441 Tobila Systems, Inc.｜kenmo_momentum｜⚡好調｜🟡やや割高｜PASS｜終値1,560｜💰15.6万円｜逆指値1573（上限1588.7） SL1477.7・乖離+0.8%・想定損失幅6.1%｜✅即時可｜⚠日程不明
  > 📌【業態】スマホや固定電話向けの迷惑情報フィルタリングサービス。IoTデバイスにプラットホーム提供。
  > 📌【いま】終値1,560円・直近5日+3.45%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】🟡やや割高（2.0/7）— PER22.10倍・PEG1.273・52週78.7% ／ 💰単元15.6万円
  > 📌【戦略】当日高値超えの逆指値1573円で順張り参戦を検討。上限1588.7円・SL1477.7円目安
- 5136 tripla Co.,Ltd.｜kenmo_momentum/granville_oshime/stf_kakuhen/kenmo_newhigh｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,833｜💰27.9万円｜—｜⚠日程不明
- 3798 ULS Group Incorporated｜kenmo_momentum/granville_tenkan｜✅順調｜💎割安｜FAIL_UWAHIGE｜終値557｜💰5.5万円｜—｜⚠日程不明 📐進捗 遅れ -12.6%
- 4743 ITFOR Inc.｜kenmo_momentum｜✅順調｜💎割安｜FAIL_UWAHIGE｜終値1,632｜💰16.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.4%
- 247A Ai ROBOTICS INC.｜kenmo_momentum｜取得不可｜💎割安｜FAIL_UWAHIGE｜終値396｜💰4.0万円｜—｜⚠日程不明
- 4259 ExaWizards Inc.｜kenmo_momentum｜取得不可｜⚪妥当｜FAIL_INSEN｜終値565｜💰5.7万円｜—｜⚠日程不明
- 618A KOMPEITO Inc.｜kenmo_momentum｜取得不可｜⚪妥当｜PASS｜終値2,148｜💰21.5万円｜逆指値2149（上限2170.5） SL2019.1・乖離+0.0%・想定損失幅6.0%｜✅即時可｜—
  > 📌【業態】設置型の健康社食サービス「OFFICE DEYASAI」などの企画・運営を手掛ける。
  > 📌【いま】終値2,148円・直近5日+28.01%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⚪妥当（3.0/7）— PER20.83倍・PEG—・52週93.6% ／ 💰単元21.5万円
  > 📌【戦略】当日高値超えの逆指値2149円で順張り参戦を検討。上限2170.5円・SL2019.1円目安
- 4255 ＴＨＥＣＯＯ｜kenmo_newhigh｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜終値6,530｜💰61.4万円｜—｜⚠日程不明
- 150A JSH Co.,Ltd.｜granville_rebound/kenmo_newhigh｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値841｜💰8.3万円｜—｜⚠日程不明 📐進捗 遅れ -36.4%
- 3560 ほぼ日｜kenmo_newhigh｜🔥絶好調｜🔴過熱｜FAIL_INSEN｜終値6,570｜💰67.6万円｜—｜—
- 4060 ＲＡＫＵＭＯ｜kenmo_newhigh｜🔥絶好調｜🔴過熱｜PASS｜終値1,199｜💰12.0万円｜逆指値1202（上限1214） SL1128.9・乖離+0.3%・想定損失幅6.1%｜✅即時可｜⚠日程不明 織り込み済みの可能性（押し目待ち推奨圏）
  > 📌【業態】企業向けクラウド型グループウェア製品「rakumo」の開発・販売。低価格品に強み。
  > 📌【いま】終値1,199円・直近5日+6.48%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）
  > 📌【水準】🔴過熱（1.0/7）— PER139.42倍・PEG3.573・52週65.2% ／ 💰単元12.0万円
  > 📌【戦略】当日高値超えの逆指値1202円で順張り参戦を検討。上限1214円・SL1128.9円目安
- 1960 Sanyo Engineering & Construction Inc.｜kenmo_newhigh｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,057｜💰20.6万円｜—｜⚠日程不明 📐進捗 上振れ 62.5%
- 4175 ＣＯＬＹ｜kenmo_newhigh｜取得不可｜⏸判定不能｜PASS｜終値2,809｜💰28.1万円｜逆指値2826（上限2854.3） SL2655.5・乖離+0.6%・想定損失幅6.0%｜⏸位置不適(25MA下 -0.31%)｜⚠日程不明
  > 📌【業態】スマホゲームの企画や開発、運営。ゲームキャラクターのグッズ販売も。コンテンツ制作に注力。
  > 📌【いま】終値2,809円・直近5日-6.15%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—・PEG—・52週77.5% ／ 💰単元28.1万円
  > 📌【戦略】当日高値超えの逆指値2826円で順張り参戦を検討。上限2854.3円・SL2655.5円目安
- 7685 BuySell Technologies Co., Ltd.｜choruko_reversal｜🚀確変｜💎割安｜FAIL_INSEN｜終値2,011｜💰20.3万円｜—｜⚠日程不明
- 8346 The Toho Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値747｜💰7.6万円｜—｜⚠日程不明
- 3498 Kasumigaseki Capital Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値6,130｜💰61.5万円｜—｜—
- 3186 Nextage Co., Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,610｜💰26.1万円｜—｜⏰決算 01/05(残2営業日)
- 4188 三菱ケミカルグループ｜sr_universe/choruko_reversal｜🔥絶好調｜🟢値頃｜PASS｜終値1,063.5｜💰10.6万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 📐進捗 遅れ -55.9%
  > 📌【業態】総合化学最大手。エチレン生産は最大。傘下に日本酸素HDなど。製薬は売却。
  > 📌【いま】終値1,063.5円・直近5日+0.24%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— 税引前代替・⚠進捗遅れ
  > 📌【水準】🟢値頃（5.0/7）— PER9.97倍・PEG0.000・52週47.3% ／ 💰単元10.6万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 7261 Mazda Motor Corporation｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値1,088｜💰10.8万円｜—｜⚠日程不明
- 8392 Oita Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,121｜💰21.5万円｜—｜⚠日程不明
- 8524 North Pacific Bank, Ltd.｜choruko_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,046｜💰10.6万円｜—｜⚠日程不明
- 8386 The Hyakujushi Bank, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,367｜💰23.7万円｜—｜⚠日程不明
- 8388 Awa Bank, Ltd.｜choruko_reversal｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,476｜💰14.9万円｜—｜⚠日程不明
- 7550 ゼンショーホールディングス｜dm_momentum/choruko_reversal/dm_reversal｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値11,995｜💰118.5万円｜—｜⚠日程不明
- 8344 Yamagata Bank, Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値3,395｜💰34.6万円｜—｜⚠日程不明 📐進捗 上振れ 19.2%
- 8393 The Miyazaki Bank, Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,046｜💰20.7万円｜—｜⚠日程不明
- 7581 サイゼリヤ｜dm_reversal/choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値7,860｜💰77.7万円｜—｜—
- 7956 Pigeon Corporation｜choruko_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,198.5｜💰21.8万円｜—｜⚠日程不明 📐進捗 上振れ 19.4%
- 3116 Toyota Boshoku Corp.｜choruko_reversal/sr_universe/sr_momentum｜⚡好調｜💎割安｜FAIL_INSEN｜終値2,203｜💰22.0万円｜—｜⚠日程不明 📐進捗 遅れ -36.8%
- 4887 SAWAI GROUP HOLDINGS Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,645.5｜💰16.3万円｜—｜⚠日程不明 📐進捗 遅れ -57.3%
- 2782 Seria Co., Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値3,700｜💰37.0万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 20.0%
- 9069 SENKO Group Holdings Co.Ltd.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,165.5｜💰21.7万円｜—｜⚠日程不明
- 9621 CTI Engineering Co., Ltd.｜granville_oshime/choruko_reversal/granville_rebound｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,160｜💰32.0万円｜—｜⚠日程不明
- 9706 Japan Airport Terminal Co., Ltd.｜choruko_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値6,202｜💰61.0万円｜—｜⚠日程不明
- 7545 Nishimatsuya Chain Co., Ltd.｜choruko_reversal｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,786｜💰17.8万円｜—｜⚠日程不明 📐進捗 遅れ -16.6%
- 9536 SAIBU GAS HOLDINGS CO. LTD.｜choruko_reversal｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,749｜💰27.6万円｜—｜⚠日程不明
- 4784 GMO internet,Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値335｜💰3.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 16.8%
- 7564 Workman Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,110｜💰51.3万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 21.4%
- 7350 Okinawa Financial Group, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値6,150｜💰62.1万円｜—｜⚠日程不明 📐進捗 上振れ 18.6%
- 7740 Tamron Co., Ltd.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,234｜💰12.3万円｜—｜⚠日程不明 📐進捗 遅れ -18.3%
- 8022 Mizuno Corporation｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,810｜💰38.0万円｜—｜⚠日程不明
- 3769 GMO Payment Gateway, Inc.｜choruko_reversal｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値7,987｜💰80.4万円｜—｜⚠日程不明
- 6877 Obara Group Incorporated｜choruko_reversal｜⚡好調｜⏸判定不能（時価総額不整合）｜PASS｜終値6,440｜💰—｜指値6440（終値指値） SL6200・想定損失幅3.7%・移行措置銘柄: 01/29 の引けにパッシブ売り（8回に分けて低減）。実施日前後の寄り・引けの需給に注意｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明｜選抜（上位）
  > 📌【業態】自動車業界向け抵抗溶接機器の最大手。半導体向け研磨装置も展開。
  > 📌【いま】終値6,440円・直近5日+2.55%（材料未確認）
  > 📌【調子】⚡好調（5/13）
  > 📌【水準】⏸判定不能（時価総額不整合）（—/7）— PER—・PEG—・52週71.8% ／ 💰単元—
  > 📌【戦略】当日終値6440円の指値で反転を取りにいく。SL6200円（直近5日安値）
- 8923 Tosei Corporation｜granville_oshime/choruko_reversal｜✅順調｜💎割安｜FAIL_INSEN｜終値1,631｜💰16.5万円｜—｜—
- 3291 Iida Group Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_INSEN｜終値1,955.5｜💰19.6万円｜—｜⚠日程不明 📐進捗 上振れ 15.2%
- 3279 Activia Properties, Inc.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値132,900｜💰13.3万円｜—｜📋カルテ窓 01/18(残10営業日)
- 8233 Takashimaya Company, Limited｜choruko_reversal｜✅順調｜🟡やや割高｜PASS｜終値2,038｜💰20.4万円｜指値2038（終値指値） SL1931.5・想定損失幅5.2%｜✅即時可｜⚠日程不明｜選抜（上位）
  > 📌【業態】老舗百貨店で東京、大阪等全国展開。アジア・中国でも展開。SC開発に定評。
  > 📌【いま】終値2,038円・直近5日+3.48%（材料未確認）
  > 📌【調子】✅順調（4/13）— ⚠減速
  > 📌【水準】🟡やや割高（2.0/7）— PER15.71倍・PEG2.864・52週41.8% ／ 💰単元20.4万円
  > 📌【戦略】当日終値2038円の指値で反転を取りにいく。SL1931.5円（直近5日安値）
- 9336 Daiei Kankyo Co., Ltd.｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値3,755｜💰37.2万円｜—｜⚠日程不明 📐進捗 上振れ 12.4%
- 9024 Seibu Holdings, Inc.｜choruko_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,531｜💰35.1万円｜—｜⚠日程不明 📐進捗 上振れ 36.3%
- 2726 PAL GROUP Holdings Co., Ltd.｜choruko_reversal｜✅順調｜🟢値頃｜FAIL_UWAHIGE｜終値1,372｜💰13.7万円｜—｜—
- 6412 Heiwa Holdings Inc.｜choruko_reversal｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値1,991｜💰19.9万円｜—｜⚠日程不明 📐進捗 遅れ -30.0%
- 8111 Goldwin Inc.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値2,054｜💰20.4万円｜—｜⚠日程不明
- 3349 COSMOS Pharmaceutical Corporation｜choruko_reversal｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値5,719｜💰56.9万円｜—｜—
- 3097 The Monogatari Corporation｜granville_oshime/choruko_reversal｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値5,160｜💰51.7万円｜—｜⚠日程不明 📐進捗 遅れ -49.4%
- 4776 Cybozu, Inc.｜choruko_reversal/granville_rebound｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,515｜💰25.2万円｜—｜⚠日程不明 📐進捗 上振れ 14.9%
- 2685 AND ST HD Co.Ltd.｜choruko_reversal｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜終値2,913｜💰28.7万円｜—｜⚠日程不明 📐進捗 上振れ 16.5%
- 3880 Daio Paper Corporation｜choruko_reversal｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値977｜💰9.8万円｜—｜⚠日程不明 📐進捗 上振れ 41.6%
- 4527 Rohto Pharmaceutical Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値2,522｜💰25.1万円｜—｜⚠日程不明
- 9627 Ain Holdings Inc.｜choruko_reversal/dm_momentum｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値6,060｜💰59.3万円｜—｜⚠日程不明 🏠内需 💊ドラッグ・調剤
- 3038 Kobe Bussan Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値2,788.5｜💰27.8万円｜—｜⚠日程不明
- 4751 CyberAgent Incorporated｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値1,247.5｜💰12.6万円｜—｜⚠日程不明
- 6463 TPR Co., Ltd.｜choruko_reversal｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値1,499｜💰15.0万円｜—｜⚠日程不明
- 3086 J.フロント リテイリング｜dm_reversal/granville_rebound/choruko_reversal｜➖横ばい｜🔴過熱｜PASS｜終値2,796｜💰28.0万円｜指値2796（終値指値） SL2598.5・想定損失幅7.1%｜✅即時可｜⚠日程不明
  > 📌【業態】大丸、松坂屋が統合。大手百貨店グループ。テナント導入推進。パルコ、GINZA-SIXも。
  > 📌【いま】終値2,796円・直近5日-4.59%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 税引前代替・質注意・⚠減速・⚠下期依存
  > 📌【水準】🔴過熱（1.0/7）— PER23.56倍・PEG—・52週46.5% ／ 💰単元28.0万円
  > 📌【戦略】当日終値2796円の指値で反転を取りにいく。SL2598.5円（直近5日安値）
- 3099 三越伊勢丹ホールディングス｜dm_reversal/choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値1,608.5｜💰16.1万円｜—｜⚠日程不明 📐進捗 上振れ 12.6%
- 9843 ニトリホールディングス｜sr_momentum/dm_momentum/sr_universe/dm_reversal/sr_reversal/choruko_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値3,278｜💰32.5万円｜—｜⚠日程不明
- 9869 Kato Sangyo Co., Ltd.｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値6,240｜💰61.3万円｜—｜⚠日程不明
- 2433 Hakuhodo Dy Holdings Incorporated｜choruko_reversal/granville_rebound｜⚠減速｜🔴過熱｜PASS｜終値1,275.5｜💰12.8万円｜指値1275.5（終値指値） SL1251.5・想定損失幅1.9%｜✅即時可｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 遅れ -16.2%
  > 📌【業態】広告業界2位。傘下に博報堂、大広、読売広告社。M&Aで海外展開を加速。
  > 📌【いま】終値1,275.5円・直近5日+1.47%（材料未確認）
  > 📌【調子】⚠減速（1/13）— 質注意・⚠進捗遅れ
  > 📌【水準】🔴過熱（1.4/7）— PER17.62倍・PEG8.642・52週56.0% ／ 💰単元12.8万円
  > 📌【戦略】当日終値1275.5円の指値で反転を取りにいく。SL1251.5円（直近5日安値）
- 9010 Fuji Kyuko Co., Ltd.｜choruko_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,665｜💰26.6万円｜—｜⚠日程不明
- 6460 Sega Sammy Holdings Inc.｜choruko_reversal｜⚠減速｜🔴過熱｜PASS｜終値3,229｜💰32.3万円｜—｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 12.6%
  > 📌【業態】セガとサミーが統合。ゲーム、アミューズメント機・運営。コンテンツ事業に強み。リゾート運営も。
  > 📌【いま】終値3,229円・直近5日+1.25%（材料未確認）
  > 📌【調子】⚠減速（1/13）— 質注意・⚠減速・🔼進捗先行
  > 📌【水準】🔴過熱（0.0/7）— PER20.17倍・PEG—・52週79.9% ／ 💰単元32.3万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 9008 Keio Corporation｜choruko_reversal｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値740｜💰7.4万円｜—｜⚠日程不明
- 4967 Kobayashi Pharmaceutical Co., Ltd.｜choruko_reversal/granville_rebound｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜終値6,942｜💰68.6万円｜—｜⚠日程不明 📐進捗 遅れ -19.3%
- 7381 CCI Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値915｜💰9.2万円｜—｜⚠日程不明 📐進捗 遅れ -13.8%
- 4506 Sumitomo Pharma Co.Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,870｜💰18.8万円｜—｜⚠日程不明
- 5831 Shizuoka Financial Group, Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値2,855.5｜💰28.8万円｜—｜⚠日程不明
- 7322 San ju San Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,494｜💰15.1万円｜—｜⚠日程不明
- 7389 Aichi Financial Group, Inc.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,318｜💰13.1万円｜—｜⚠日程不明 📐進捗 遅れ -14.5%
- 8304 Aozora Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,807.5｜💰28.1万円｜—｜⚠日程不明 📐進捗 上振れ 11.0%
- 8343 Akita Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜💎割安｜FAIL_INSEN｜終値1,166｜💰11.8万円｜—｜⚠日程不明 📐進捗 上振れ 25.2%
- 8359 Hachijuni Nagano Bank, Ltd.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜💎割安｜FAIL_INSEN｜終値2,091.5｜💰21.0万円｜—｜⚠日程不明 📐進捗 上振れ 10.1%
- 8360 Yamanashi Chuo Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,029｜💰10.4万円｜—｜⚠日程不明
- 8361 Ogaki Kyoritsu Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,303｜💰13.1万円｜—｜⚠日程不明
- 8399 Bank of The Ryukyus, Limited｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値2,332｜💰23.4万円｜—｜⚠日程不明
- 8544 Keiyo Bank, Ltd.｜choruko_reversal｜取得不可｜💎割安｜FAIL_INSEN｜終値1,870｜💰18.8万円｜—｜⚠日程不明 📐進捗 遅れ -16.0%
- 7337 Hirogin Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,007.5｜💰20.2万円｜—｜⚠日程不明
- 8358 Suruga Bank Ltd.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,333｜💰23.4万円｜—｜⚠日程不明 📐進捗 上振れ 30.7%
- 4324 Dentsu Group Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値3,494｜💰34.8万円｜—｜⚠日程不明
- 8600 TOMONY Holdings, Inc.｜choruko_reversal｜取得不可｜🟢値頃｜FAIL_INSEN｜終値839｜💰8.5万円｜—｜⚠日程不明
- 9166 GENDA Inc.｜choruko_reversal｜取得不可｜🟢値頃｜PASS｜終値469｜💰4.7万円｜—｜⛔提案なし(指名鮮度切れ 14営業日)｜⚠日程不明
  > 📌【業態】「GiGO」ブランドを主としたアミューズメント施設の運営。M&Aで成長。
  > 📌【いま】終値469円・直近5日+7.57%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】🟢値頃（5.0/7）— PER—・PEG—・52週14.2% ／ 💰単元4.7万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 14営業日)）
- 8541 Ehime Bank, Ltd.｜granville_rebound/choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,557｜💰25.6万円｜—｜⚠日程不明 📐進捗 上振れ 58.2%
- 7173 Tokyo Kiraboshi Financial Group, Inc.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値1,206｜💰12.2万円｜—｜⚠日程不明
- 7184 First Bank of Toyama Ltd.｜choruko_reversal｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,584｜💰25.9万円｜—｜⚠日程不明
- 7380 Juroku Financial Group,Inc.｜choruko_reversal｜業績データ取得不可(売上/経常欠損)｜⚪妥当｜FAIL_INSEN｜終値1,938｜💰19.5万円｜—｜⚠日程不明
- 8387 Shikoku Bank Ltd.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⚪妥当｜FAIL_INSEN｜終値2,908｜💰29.4万円｜—｜⚠日程不明
- 319A Next Generation Technology Group, Inc.｜choruko_reversal｜取得不可｜🔴過熱｜FAIL_INSEN｜終値20,950｜💰209.6万円｜—｜⚠日程不明
- 4755 Rakuten Group, Inc.｜choruko_reversal｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値600｜💰6.0万円｜—｜⚠日程不明
- 8616 Tokai Tokyo Financial Holdings, Inc.｜choruko_reversal｜業績データ取得不可｜⏸判定不能｜FAIL_INSEN｜終値701｜💰7.0万円｜—｜⚠日程不明
- 8698 Monex Group, Inc.｜choruko_reversal｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値558｜💰5.6万円｜—｜⚠日程不明
- 3131 Shinden Hightex Corp.｜granville_rebound/ai_reversal/stf_kakuhen/granville_oshime/ai_momentum｜🚀確変｜🟢値頃｜FAIL_UWAHIGE｜終値8,420｜💰82.4万円｜—｜⚠日程不明 📐進捗 上振れ 32.9% 🤖AI特需 🔬基板・素材/装置・商社
- 9308 乾汽船｜stf_kakuhen/granville_oshime｜🚀確変｜⚪妥当｜PASS｜終値2,277｜💰22.8万円｜逆指値2291（上限2313.9） SL2152.6・乖離+0.6%・想定損失幅6.0%・移行措置銘柄: 01/29 の引けにパッシブ売り（8回に分けて低減）。実施日前後の寄り・引けの需給に注意｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】外航海運、倉庫、不動産事業が主力。陸海一貫物流が強み。経営基盤強力。
  > 📌【いま】終値2,277円・直近5日+2.15%（材料未確認）
  > 📌【調子】🚀確変（11/13）— ⚠進捗遅れ・⚠下期依存
  > 📌【水準】⚪妥当（4.0/7）— PER12.89倍・PEG0.052・52週82.7% ／ 💰単元22.8万円
  > 📌【戦略】当日高値超えの逆指値2291円で順張り参戦を検討。上限2313.9円・SL2152.6円目安
- 446A Northsand, Inc.｜granville_oshime/stf_kakuhen｜🚀確変｜⚪妥当｜FAIL_UWAHIGE｜終値3,545｜💰34.1万円｜—｜⚠日程不明
- 460A Ｇ－ＢＲＡＮＵ｜stf_kakuhen｜🔥絶好調｜⚪妥当｜PASS｜終値1,438｜💰14.4万円｜逆指値1448（上限1462.5） SL1360.2・乖離+0.7%・想定損失幅6.1%｜✅即時可｜⚠日程不明
  > 📌【業態】中小建設事業者に特化した各種ITサービス提供。建設マッチング、統合型ツール等。
  > 📌【いま】終値1,438円・直近5日+6.44%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）
  > 📌【水準】⚪妥当（4.0/7）— PER15.84倍・PEG0.408・52週95.6% ／ 💰単元14.4万円
  > 📌【戦略】当日高値超えの逆指値1448円で順張り参戦を検討。上限1462.5円・SL1360.2円目安
- 3994 マネーフォワード｜stf_kakuhen/sr_reversal/sr_universe/granville_rebound｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値6,032｜💰60.7万円｜—｜—
- 5218 オハラ｜stf_kakuhen｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,014｜💰20.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7747 アサヒインテック｜stf_kakuhen｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,168｜💰41.6万円｜—｜⚠日程不明 📐進捗 遅れ -35.4%
- 7921 ＴＡＫＡＲＡ＆ＣＯＭＰＡＮＹ（宝＆ＣＯ）｜stf_kakuhen｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_INSEN｜終値1,532｜💰15.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9434 ソフトバンク｜ai_reversal/stf_kakuhen/sr_universe/granville_tenkan/ai_momentum/sr_momentum/dm_momentum｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値258.1｜💰2.5万円｜—｜⚠日程不明
- 8793 ＮＥＣキャピタルソリューション｜value_gap｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値4,330｜💰43.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 17.6% 🤷熟成
## 🤖AI特需銘柄（SR・内需・アンソロのスキャン由来を含む）
- 波: 📡エネマネ・計量・❄️冷却・空調・🌐光通信・🔬基板・素材・🏢大型・指数寄与・25MA 上回り率 エネマネ 100.0%・冷却 83.3%・光 100.0%・基板 76.2%（①-S3 ai_scan 2026-12-30）
- 6521 オキサイド｜ai_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値3,985｜💰40.2万円｜—｜📐進捗 上振れ 16.9%
- 9880 Innotech Corporation｜granville_tenkan/ai_momentum｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値3,700｜💰37.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 75.3%
- 6503 三菱電機｜ai_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値5,364｜💰54.2万円｜—｜⚠日程不明 📐進捗 上振れ 32.0%
- 1961 三機工業｜ai_momentum｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値2,836｜💰28.4万円｜—｜⚠日程不明 📐進捗 上振れ 39.8%
- 1969 Takasago Thermal Engineering Co., Ltd.｜granville_tenkan/ai_momentum｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,042｜💰50.8万円｜—｜⚠日程不明 📐進捗 遅れ -20.4%
- 4063 信越化学工業｜ai_momentum/ai_reversal/sr_universe｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値5,590｜💰55.9万円｜—｜⚠日程不明
- 1980 ダイダン｜ai_momentum｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,965｜💰40.5万円｜—｜⚠日程不明 📐進捗 上振れ 52.8%
- 6505 東洋電機製造｜ai_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,425｜💰34.0万円｜—｜🤖AI特需 📡エネマネ・計量/下流
- 4658 日本空調サービス｜ai_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値1,758｜💰17.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 17.2%
- 6367 ダイキン工業｜ai_momentum/sr_universe/sr_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値23,510｜💰234.4万円｜—｜⚠日程不明
- 6702 富士通｜ai_momentum/an_momentum｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜終値4,308｜💰42.0万円｜—｜⚠日程不明 🤖AI特需 🏢大型・指数寄与/電機SI 🧬アンソロ 🤝②提携・採用層
- 9432 NTT｜ai_reversal/sr_universe/ai_momentum/dm_momentum/sr_momentum｜➖横ばい｜🔴過熱｜PASS｜終値187.5｜💰1.9万円｜逆指値188（上限189.9） SL176.6・乖離+0.3%・想定損失幅6.1%｜✅即時可｜⚠日程不明 📐進捗 遅れ -10.3% 🤖AI特需 🌐光通信/下流 🧭SR ②ソフト・情報通信 🏠内需 🚃鉄道・通信・公益
  > 📌【業態】国内通信事業最大手。持ち株会社制で地域電話独占。携帯、光回線高シェア。
  > 📌【いま】終値187.5円・直近5日+4.69%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 税引前代替・質注意・⚠進捗遅れ
  > 📌【水準】🔴過熱（1.0/7）— PER15.24倍・PEG—・52週99.1% ／ 💰単元1.9万円
  > 📌【戦略】当日高値超えの逆指値188円で順張り参戦を検討。上限189.9円・SL176.6円目安
- 1982 Hibiya Engineering,Ltd.｜granville_tenkan/ai_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値3,565｜💰35.8万円｜—｜⚠日程不明 📐進捗 上振れ 14.1%
- 5302 日本カーボン｜ai_momentum｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値5,150｜💰51.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 11.0%
- 9433 KDDI｜sr_universe/ai_momentum/sr_momentum/dm_momentum｜取得不可｜🟢値頃｜PASS｜終値2,940｜💰29.4万円｜逆指値2945（上限2974.4） SL2767.8・乖離+0.2%・想定損失幅6.0%｜✅即時可｜⚠日程不明
  > 📌【業態】総合通信会社。携帯「au」ブランド主体にライフデザイン事業。パートナー企業と連携。
  > 📌【いま】終値2,940円・直近5日+2.51%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】🟢値頃（5.0/7）— PER14.81倍・PEG—・52週71.2% ／ 💰単元29.4万円
  > 📌【戦略】当日高値超えの逆指値2945円で順張り参戦を検討。上限2974.4円・SL2767.8円目安
- 6701 NEC｜ai_momentum/an_momentum｜業績データ取得不可(経常益予想非開示)｜🟡やや割高｜FAIL_UWAHIGE｜終値6,198｜💰60.2万円｜—｜⚠日程不明 🤖AI特需 🏢大型・指数寄与/電機SI 🧬アンソロ 🤝②提携・採用層
- 6861 キーエンス｜ai_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値15,575｜💰156.2万円｜—｜⚠日程不明
- 9501 東京電力ホールディングス｜sr_universe/ai_momentum/dm_momentum/sr_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜FAIL_UWAHIGE｜終値490.1｜💰4.9万円｜—｜⚠日程不明
- 4062 イビデン｜ai_reversal/sr_reversal/an_reversal/sr_universe｜🚀確変｜🟢値頃｜PASS｜終値5,613｜💰56.1万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 📐進捗 遅れ -20.5%
  > 📌【業態】ICパッケージ、プリント配線板で首位級。スマホ用が拡大。自動車排ガス除去も大手。
  > 📌【いま】終値5,613円・直近5日+1.45%（材料未確認）
  > 📌【調子】🚀確変（12/13）— ⚠進捗遅れ・🔼加速
  > 📌【水準】🟢値頃（5.0/7）— PER35.66倍・PEG0.294・52週22.7% ／ 💰単元56.1万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 6857 アドバンテスト｜ai_reversal/sr_universe/sr_reversal/an_reversal｜🚀確変｜🟢値頃｜PASS｜終値27,210｜💰272.1万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 📌【業態】半導体試験装置で世界大手。DRAM用トップ。テストシステム、電子ビーム技術に強み。
  > 📌【いま】終値27,210円・直近5日+0.20%（材料未確認）
  > 📌【調子】🚀確変（11/13）— 税引前代替
  > 📌【水準】🟢値頃（5.0/7）— PER26.50倍・PEG0.271・52週34.2% ／ 💰単元272.1万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 8035 東京エレクトロン｜ai_reversal/sr_universe｜🔥絶好調｜🟢値頃｜PASS｜終値8,136｜💰81.4万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 📌【業態】半導体製造装置で世界的。前工程に強み。次世代微細加工に注力。
  > 📌【いま】終値8,136円・直近5日+0.93%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— ⚠下期依存
  > 📌【水準】🟢値頃（5.0/7）— PER21.27倍・PEG0.244・52週14.6% ／ 💰単元81.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 6762 TDK｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,735.5｜💰27.3万円｜—｜⚠日程不明
- 6981 村田製作所｜ai_reversal/sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜PASS｜終値5,291｜💰52.9万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 📌【業態】電気機器（電子部品・セラミックコンデンサー・携帯電話部材・部品関連）
  > 📌【いま】終値5,291円・直近5日-0.38%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— 税引前代替
  > 📌【水準】🟢値頃（5.0/7）— PER24.18倍・PEG0.334・52週24.5% ／ 💰単元52.9万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 7735 SCREENホールディングス｜ai_reversal/sr_universe｜🔥絶好調｜💎割安｜PASS｜終値7,415｜💰74.2万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 📐進捗 遅れ -10.4%
  > 📌【業態】半導体・液晶製造装置が主力。ウエハ洗浄装置で世界首位。画像処理機器も。
  > 📌【いま】終値7,415円・直近5日+2.84%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— ⚠進捗遅れ
  > 📌【水準】💎割安（6.0/7）— PER12.21倍・PEG0.472・52週4.2% ／ 💰単元74.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 6758 ソニーグループ｜ai_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値4,284｜💰42.6万円｜—｜⚠日程不明
- 9960 トーテック｜ai_reversal/granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,380｜💰44.6万円｜—｜⚠日程不明 📐進捗 上振れ 11.8%
- 6988 日東電工｜ai_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値3,628｜💰36.1万円｜—｜⚠日程不明
- 6501 日立製作所｜ai_reversal/sr_universe/granville_tenkan｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値6,008｜💰59.5万円｜—｜⚠日程不明
- 2802 味の素｜ai_reversal/sr_reversal/dm_reversal/sr_universe｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜終値4,301｜💰42.9万円｜—｜⚠日程不明
- 6146 ディスコ｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜PASS｜終値46,500｜💰465.0万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 📌【業態】半導体、電子部品の研削・切断・研磨装置で世界トップ。砥石等の消耗品も。
  > 📌【いま】終値46,500円・直近5日+3.08%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—・PEG—・52週17.1% ／ 💰単元465.0万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 6723 ルネサスエレクトロニクス｜ai_reversal/sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値2,522.5｜💰25.4万円｜—｜⚠日程不明
- 9984 ソフトバンクグループ｜ai_reversal/sr_universe｜業績データ取得不可(経常益予想非開示)｜⏸判定不能｜PASS｜終値4,387｜💰43.9万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 📌【業態】投資持ち株会社。傘下に投資のビジョンファンド、通信、英半導体設計アーム。
  > 📌【いま】終値4,387円・直近5日-0.95%（材料未確認）
  > 📌【調子】業績データ取得不可(経常益予想非開示)（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—・PEG—・52週27.0% ／ 💰単元43.9万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 5401 日本製鉄｜sr_universe/granville_tenkan/sr_reversal/sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値735.8｜💰7.2万円｜—｜⚠日程不明 🧭SR ⑦素材・エネルギー
- 5411 JFEホールディングス｜sr_universe/granville_tenkan/sr_momentum｜🔥絶好調｜🟢値頃｜PASS｜終値1,989｜💰19.9万円｜逆指値1996.5（上限2016.5） SL1876.2・乖離+0.4%・想定損失幅6.0%｜✅即時可｜⚠日程不明 🧭SR ⑤内需シクリカル
  > 📌【業態】川崎製鉄とNKKが統合。粗鋼生産国内シェア高。商社、エンジニアリング事業なども。
  > 📌【いま】終値1,989円・直近5日+6.28%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— 税引前代替・🔼加速
  > 📌【水準】🟢値頃（5.0/7）— PER9.74倍・PEG0.110・52週55.1% ／ 💰単元19.9万円
  > 📌【戦略】当日高値超えの逆指値1996.5円で順張り参戦を検討。上限2016.5円・SL1876.2円目安
- 3407 旭化成｜sr_universe/sr_momentum/granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,647.5｜💰16.6万円｜—｜⚠日程不明 📐進捗 上振れ 15.2%
- 7267 本田技研工業｜sr_universe/sr_reversal/sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,928｜💰18.9万円｜—｜⚠日程不明
- 4307 野村総合研究所｜sr_universe/an_momentum/sr_momentum｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値7,753｜💰75.7万円｜—｜⚠日程不明 📐進捗 遅れ -31.2% 🧭SR ②ソフト・情報通信 🧬アンソロ 🤝②提携・採用層
- 7013 IHI｜sr_universe/sr_momentum｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値2,856.5｜💰28.7万円｜—｜⚠日程不明 📐進捗 上振れ 10.8%
- 4502 武田薬品工業｜sr_universe/sr_momentum/sr_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値7,078｜💰70.0万円｜—｜⚠日程不明
- 7832 バンダイナムコホールディングス｜sr_momentum/sr_universe/sr_reversal｜⚡好調｜🔴過熱｜PASS｜終値7,293｜💰72.9万円｜逆指値7371（上限7444.7） SL6927.8・乖離+1.1%・想定損失幅6.0%｜✅即時可｜⚠日程不明 ⚠1単元でリスク枠超過（44,320円）
  > 📌【業態】総合娯楽企業。玩具で首位級。人気キャラクターやゲーム、映像、娯楽施設など。
  > 📌【いま】終値7,293円・直近5日+0.83%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】🔴過熱（1.0/7）— PER28.88倍・PEG1.663・52週93.4% ／ 💰単元72.9万円
  > 📌【戦略】当日高値超えの逆指値7371円で順張り参戦を検討。上限7444.7円・SL6927.8円目安／⚠1単元リスク44,320円（枠超過）
- 4452 花王｜sr_universe/dm_momentum/sr_momentum/dm_reversal/sr_reversal｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値4,020｜💰40.2万円｜—｜⚠日程不明 📐進捗 上振れ 10.7%
- 4684 オービック｜sr_universe/sr_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値7,033｜💰68.5万円｜—｜⚠日程不明 🧭SR ②ソフト・情報通信
- 1801 大成建設｜sr_universe/sr_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値12,770｜💰128.8万円｜—｜⚠日程不明 📐進捗 上振れ 22.2%
- 4568 第一三共｜granville_tenkan/sr_universe/sr_momentum｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値3,067｜💰30.1万円｜—｜⚠日程不明 📐進捗 遅れ -18.0%
- 7203 トヨタ自動車｜sr_universe/sr_reversal/sr_momentum｜✅順調｜🟡やや割高｜PASS｜終値3,627｜💰36.3万円｜逆指値3635（上限3671.3） SL3416・乖離+0.2%・想定損失幅6.0%｜✅即時可｜⚠日程不明 📐進捗 上振れ 31.9%｜選抜（見ている銘柄）
  > 📌【業態】世界首位級の自動車メーカー。国内も高シェア。環境技術で優位。提携を加速。
  > 📌【いま】終値3,627円・直近5日+0.89%（材料未確認）
  > 📌【調子】✅順調（4/13）— 税引前代替・質注意・🔼進捗先行
  > 📌【水準】🟡やや割高（2.0/7）— PER11.81倍・PEG—・52週71.6% ／ 💰単元36.3万円
  > 📌【戦略】当日高値超えの逆指値3635円で順張り参戦を検討。上限3671.3円・SL3416円目安
- 9020 東日本旅客鉄道｜sr_universe/dm_reversal/sr_reversal/dm_momentum/sr_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,111｜💰40.6万円｜—｜⚠日程不明
- 8802 三菱地所｜sr_universe/dm_momentum/sr_momentum｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値4,384｜💰43.7万円｜—｜⚠日程不明 📐進捗 上振れ 69.2%
- 9983 ファーストリテイリング｜sr_universe/dm_momentum/sr_momentum/sr_reversal/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値76,500｜💰761.1万円｜—｜🧭SR ④内需ディフェンシブ 🏠内需 👕専門店・100均・家電・HC
- 9202 ANAホールディングス｜sr_universe/sr_reversal/sr_momentum｜🔻悪化｜🔴過熱｜FAIL_UWAHIGE｜終値3,621｜💰35.8万円｜—｜⚠日程不明 📐進捗 上振れ 26.0% 🧭SR ⑧テーマ（空運・高配当・REIT・防衛）
- 8801 三井不動産｜granville_tenkan/sr_universe/sr_momentum/dm_momentum｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜終値1,659.5｜💰16.5万円｜—｜⚠日程不明 📐進捗 遅れ -16.9%
- 9201 日本航空｜sr_universe/sr_momentum｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜終値3,757｜💰37.2万円｜—｜⚠日程不明
- 1812 鹿島建設｜sr_universe/sr_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値5,072｜💰50.8万円｜—｜⚠日程不明 📐進捗 上振れ 25.0%
- 8951 日本ビルファンド投資法人｜sr_universe/sr_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値126,200｜💰12.6万円｜—｜⚠日程不明
- 8952 ジャパンリアルエステイト投資法人｜sr_universe/sr_momentum｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値114,800｜💰11.5万円｜—｜⚠日程不明
- 4716 日本オラクル｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値11,335｜💰113.0万円｜—｜⚠日程不明
- 8058 三菱商事｜sr_universe/sr_reversal/sr_momentum｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜PASS｜終値5,283｜💰52.8万円｜逆指値5291（上限5343.9） SL4972.6・乖離+0.2%・想定損失幅6.0%｜✅即時可｜⚠日程不明 🧭SR ⑥外需シクリカル ⚠1単元でリスク枠超過（31,840円）
  > 📌【業態】三菱グループ中核。総合商社大手。エネルギー関連に強み。機械、化学や食品も。
  > 📌【いま】終値5,283円・直近5日+3.45%（材料未確認）
  > 📌【調子】業績データ取得不可(売上予想非開示)（—/13）— 税引前代替
  > 📌【水準】⏸判定不能（—/7）— PER16.13倍・PEG—・52週70.4% ／ 💰単元52.8万円
  > 📌【戦略】当日高値超えの逆指値5291円で順張り参戦を検討。上限5343.9円・SL4972.6円目安／⚠1単元リスク31,840円（枠超過）
- 8309 三井住友トラストグループ｜sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値1,652.5｜💰16.5万円｜—｜⚠日程不明
- 8591 オリックス｜sr_universe/sr_momentum｜取得不可｜⏸判定不能｜PASS｜終値5,528｜💰55.3万円｜逆指値5547（上限5602.5） SL5213.2・乖離+0.3%・想定損失幅6.0%｜✅即時可｜⚠日程不明 🧭SR ③金融 ⚠1単元でリスク枠超過（33,380円）
  > 📌【業態】総合リース最大手。保険・信託など金融事業多角化。事業投資や海外も展開。
  > 📌【いま】終値5,528円・直近5日+4.22%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER11.19倍・PEG—・52週46.5% ／ 💰単元55.3万円
  > 📌【戦略】当日高値超えの逆指値5547円で順張り参戦を検討。上限5602.5円・SL5213.2円目安／⚠1単元リスク33,380円（枠超過）
- 8766 東京海上ホールディングス｜sr_reversal/sr_universe/sr_momentum｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値597.2｜💰5.9万円｜—｜⚠日程不明 🧭SR ③金融
- 6963 ローム｜sr_reversal/sr_universe｜🔥絶好調｜🟢値頃｜PASS｜終値3,239｜💰32.4万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 📐進捗 遅れ -54.3%
  > 📌【業態】カスタムLSIで首位。半導体素子、抵抗器などに強み。SiCパワー半導体が拡大。
  > 📌【いま】終値3,239円・直近5日+3.75%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— ⚠進捗遅れ
  > 📌【水準】🟢値頃（5.0/7）— PER27.78倍・PEG0.158・52週26.4% ／ 💰単元32.4万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 4005 住友化学｜granville_tenkan/sr_reversal/sr_universe｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値483.7｜💰4.8万円｜—｜⚠日程不明
- 5367 Nikkato Corporation｜granville_rebound/sr_reversal/sr_universe｜⚡好調｜🟢値頃｜PASS｜終値1,206｜💰12.1万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 📐進捗 上振れ 52.0%
  > 📌【業態】工業用セラミックス中堅。耐摩耗・耐熱など高付加価値品に強み。エンジニアリングも。
  > 📌【いま】終値1,206円・直近5日+6.26%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.0/7）— PER16.04倍・PEG1.276・52週39.7% ／ 💰単元12.1万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 4661 オリエンタルランド｜sr_universe/dm_reversal/sr_reversal｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値3,498｜💰34.9万円｜—｜⚠日程不明 📐進捗 上振れ 18.5%
- 1605 INPEX｜sr_reversal/sr_universe｜⚠減速｜💎割安｜PASS｜終値3,418｜💰34.2万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明 ⚠業績基調が下向き（⚠減速） ⚠バリュートラップ疑い
  > 📌【業態】資源開発最大手。原油・ガス開発生産。政府が黄金株保有。豪でLNG。
  > 📌【いま】終値3,418円・直近5日+1.06%（材料未確認）
  > 📌【調子】⚠減速（3/13）— 税引前代替・減収
  > 📌【水準】💎割安（6.0/7）— PER6.99倍・PEG0.982・52週20.6% ／ 💰単元34.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 3382 セブン&アイ・ホールディングス｜sr_universe/dm_reversal/sr_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値2,314.5｜💰22.8万円｜—｜⏰決算 01/07(残4営業日) 📐進捗 上振れ 21.4%
- 8795 T&Dホールディングス｜sr_universe/granville_tenkan/sr_reversal｜⚠減速｜🔴過熱｜PASS｜終値4,862｜💰48.6万円｜—｜⛔提案なし(指名鮮度切れ 16営業日)｜⚠日程不明 ⚠業績基調が下向き（⚠減速） 📐進捗 上振れ 23.8%
  > 📌【業態】中核に個人向け太陽・中小企業向け大同生命。T&Dフィナンシャル生命譲渡へ。
  > 📌【いま】終値4,862円・直近5日+3.67%（材料未確認）
  > 📌【調子】⚠減速（3/13）— 減収・質注意・🔼進捗先行
  > 📌【水準】🔴過熱（0.0/7）— PER17.05倍・PEG—・52週80.4% ／ 💰単元48.6万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 16営業日)）
- 2914 日本たばこ産業｜sr_reversal/dm_reversal/sr_universe｜取得不可｜🟢値頃｜PASS｜終値6,169｜💰61.7万円｜—｜⛔提案なし(指名鮮度切れ 17営業日)｜⚠日程不明
  > 📌【業態】たばこ製造を独占。M&Aで海外たばこ。加熱式も注力。医薬・食品なども。
  > 📌【いま】終値6,169円・直近5日+3.07%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】🟢値頃（5.6/7）— PER—・PEG—・52週37.7% ／ 💰単元61.7万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 17営業日)）
- 4478 freee K.K.｜sr_reversal/sr_universe/granville_rebound｜取得不可｜⚪妥当｜PASS｜終値3,070｜💰30.7万円｜指値3070（終値指値） SL2775・想定損失幅9.6%｜✅即時可｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明｜選抜（見ている銘柄）
  > 📌【業態】スモールビジネス向けクラウドERPサービスの提供。会計や会社設立、開業支援など。
  > 📌【いま】終値3,070円・直近5日+10.67%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⚪妥当（3.0/7）— PER—・PEG—・52週40.5% ／ 💰単元30.7万円
  > 📌【戦略】当日終値3070円の指値で反転を取りにいく。SL2775円（直近5日安値）
- 4689 LINEヤフー｜sr_universe/sr_reversal｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値528.5｜💰5.2万円｜—｜⚠日程不明
- 3391 Tsuruha Holdings Inc.｜granville_tenkan/dm_reversal/dm_momentum｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,397.5｜💰24.0万円｜—｜⏰決算 01/08(残5営業日)
- 4680 ラウンドワン｜dm_momentum｜🔥絶好調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,535.5｜💰15.2万円｜—｜⚠日程不明
- 3397 トリドールホールディングス｜dm_reversal/dm_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値5,235｜💰51.7万円｜—｜⚠日程不明 📐進捗 遅れ -38.3% 🏠内需 🍜外食
- 3197 すかいらーくホールディングス｜dm_momentum｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値3,854｜💰37.3万円｜—｜⚠日程不明 🏠内需 🍜外食
- 9861 吉野家ホールディングス｜dm_momentum/granville_oshime/dm_reversal｜⚡好調｜🔴過熱｜PASS｜終値5,097｜💰51.0万円｜逆指値5122（上限5173.2） SL4813.7・乖離+0.5%・想定損失幅6.0%｜✅即時可｜⚠日程不明 🏠内需 🍜外食 ⚠1単元でリスク枠超過（30,830円）｜選抜（見ている銘柄）
  > 📌【業態】牛丼屋老舗。収益柱「吉野家」と「はなまるうどん」を全国展開。ラーメン店も。
  > 📌【いま】終値5,097円・直近5日+3.18%（材料未確認）
  > 📌【調子】⚡好調（6/13）
  > 📌【水準】🔴過熱（0.0/7）— PER54.75倍・PEG3.018・52週94.2% ／ 💰単元51.0万円
  > 📌【戦略】当日高値超えの逆指値5122円で順張り参戦を検討。上限5173.2円・SL4813.7円目安／⚠1単元リスク30,830円（枠超過）
- 8282 ケーズホールディングス｜dm_momentum｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,754.5｜💰17.6万円｜—｜⚠日程不明 📐進捗 上振れ 60.4%
- 8804 東京建物｜dm_momentum｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,505｜💰35.0万円｜—｜⚠日程不明
- 9143 SGホールディングス｜dm_momentum｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,708.5｜💰16.9万円｜—｜⚠日程不明
- 1878 大東建託｜dm_momentum｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値3,514｜💰34.9万円｜—｜⚠日程不明 🏠内需 🏠住宅・不動産
- 3092 ZOZO｜dm_reversal/dm_momentum｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値1,105.5｜💰11.1万円｜—｜⚠日程不明
- 8113 ユニ・チャーム｜dm_reversal/dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値1,037｜💰10.3万円｜—｜⚠日程不明
- 2587 サントリー食品インターナショナル｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値5,050｜💰50.2万円｜—｜⚠日程不明
- 8252 Marui Group Co., Ltd.｜granville_tenkan/dm_momentum｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値2,988.5｜💰29.7万円｜—｜⚠日程不明 📐進捗 上振れ 11.9%
- 2269 明治ホールディングス｜dm_momentum/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,831｜💰48.0万円｜—｜⚠日程不明
- 3050 DCMホールディングス｜dm_reversal/dm_momentum｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,721｜💰17.3万円｜—｜⏰決算 01/08(残5営業日)
- 8276 平和堂｜dm_momentum｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値2,557｜💰25.7万円｜—｜⚠日程不明
- 9531 東京ガス｜dm_momentum｜➖横ばい｜🔴過熱｜PASS｜終値7,223｜💰72.2万円｜—｜⛔提案なし(指名鮮度切れ 20営業日)｜⚠日程不明
  > 📌【業態】都市ガス最大手。地域冷暖房に力。海外ガス田開発も。電力事業を拡大。
  > 📌【いま】終値7,223円・直近5日+0.81%（材料未確認）
  > 📌【調子】➖横ばい（2/13）— 質注意・⚠減速・🔼進捗先行
  > 📌【水準】🔴過熱（1.4/7）— PER16.70倍・PEG—・52週65.8% ／ 💰単元72.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 20営業日)）
- 9532 大阪ガス｜dm_momentum/dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値6,266｜💰62.0万円｜—｜⚠日程不明 🏠内需 🚃鉄道・通信・公益
- 2875 東洋水産｜dm_momentum/dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値11,165｜💰110.8万円｜—｜⚠日程不明 📐進捗 上振れ 15.8%
- 9021 西日本旅客鉄道｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値3,389｜💰33.5万円｜—｜⚠日程不明 🏠内需 🚃鉄道・通信・公益
- 2810 ハウス食品グループ本社｜dm_momentum/dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値4,813｜💰47.5万円｜—｜⚠日程不明
- 9007 小田急電鉄｜dm_momentum｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値1,826.5｜💰18.2万円｜—｜⚠日程不明
- 4912 ライオン｜dm_momentum/dm_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,312.5｜💰23.1万円｜—｜⚠日程不明
- 7649 Sugi Holdings Co.,Ltd.｜granville_tenkan/dm_momentum｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値1,419.5｜💰14.3万円｜—｜⏰決算 01/07(残4営業日)
- 9948 アークス｜dm_momentum/dm_reversal｜⚠減速｜🟡やや割高｜FAIL_INSEN｜終値3,500｜💰35.1万円｜—｜⏰決算 01/07(残4営業日)
- 9602 東宝｜dm_momentum/dm_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値1,889.5｜💰18.6万円｜—｜📐進捗 遅れ -18.8%
- 7419 Nojima Co.,Ltd.｜granville_tenkan/dm_reversal｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,328｜💰13.2万円｜—｜⚠日程不明 📐進捗 上振れ 31.8%
- 3091 ブロンコビリー｜dm_reversal｜⚡好調｜⚪妥当｜PASS｜終値2,925｜💰29.2万円｜指値2916 SL2901.3・乖離-0.3%・寄り前GD-2%超で取消・想定損失幅0.5%｜⏸位置不適(25日線 下向き -1.11%)｜⚠日程不明
  > 📌【業態】名古屋地盤に高級ステーキ店チェーン展開。炭焼き等、高付加価値提供。関東進出。
  > 📌【いま】終値2,925円・直近5日+1.39%（材料未確認）
  > 📌【調子】⚡好調（7/13）
  > 📌【水準】⚪妥当（3.0/7）— PER33.51倍・PEG1.019・52週71.3% ／ 💰単元29.2万円
  > 📌【戦略】2916円までの押し目を指値で待つ。SL2901.3円（25日線基準）
- 2502 アサヒグループホールディングス｜dm_reversal｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,759｜💰17.4万円｜—｜⚠日程不明
- 3003 ヒューリック｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,954｜💰19.4万円｜—｜⚠日程不明
- 9064 ヤマトホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,380｜💰23.6万円｜—｜⚠日程不明
- 8227 しまむら｜dm_reversal｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,427｜💰33.8万円｜—｜⚠日程不明
- 2503 キリンホールディングス｜dm_reversal｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,927｜💰29.1万円｜—｜⚠日程不明
- 4927 ポーラ・オルビスホールディングス｜dm_reversal/granville_oshime/granville_tenkan｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,370.5｜💰13.7万円｜—｜⚠日程不明 📐進捗 上振れ 24.9%
- 417A BLUE ZONES HOLDINGS CO. LTD.｜granville_tenkan/dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値2,022｜💰20.0万円｜—｜⚠日程不明
- 7453 良品計画｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,680｜💰46.1万円｜—｜🏠内需 👕専門店・100均・家電・HC
- 3563 FOOD & LIFE COMPANIES｜dm_reversal｜✅順調｜🟢値頃｜FAIL_UWAHIGE｜終値4,923｜💰48.5万円｜—｜⚠日程不明
- 9887 松屋フーズホールディングス｜dm_reversal｜🔻悪化｜🟡やや割高｜FAIL_INSEN｜終値5,330｜💰53.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9041 近鉄グループホールディングス｜dm_reversal｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,561｜💰35.3万円｜—｜⚠日程不明 📐進捗 上振れ 21.2%
- 9989 サンドラッグ｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値4,076｜💰40.7万円｜—｜⚠日程不明
- 3088 マツキヨココカラ＆カンパニー｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値2,813｜💰28.1万円｜—｜⚠日程不明
- 8218 コメリ｜dm_reversal/granville_oshime｜➖横ばい｜🔴過熱｜PASS｜終値4,115｜💰41.1万円｜指値4005 SL3983.6・乖離-2.7%・寄り前GD-2%超で取消・想定損失幅0.5%｜⏸位置不適(25日線 下向き -0.3%)｜⚠日程不明
  > 📌【業態】ホームセンター大手。園芸・金物品が主体。小型店と大型店組み合わせ全国展開。
  > 📌【いま】終値4,115円・直近5日+6.33%（材料未確認）
  > 📌【調子】➖横ばい（2/13）
  > 📌【水準】🔴過熱（1.0/7）— PER12.56倍・PEG5.817・52週92.3% ／ 💰単元41.1万円
  > 📌【戦略】4005円までの押し目を指値で待つ。SL3983.6円（25日線基準）
- 9022 東海旅客鉄道｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値4,485｜💰44.4万円｜—｜⚠日程不明 📐進捗 上振れ 12.3%
- 2002 日清製粉グループ本社｜dm_reversal｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値2,387｜💰23.7万円｜—｜⚠日程不明 🏠内需 🥫食品・日用品
- 3048 Bic Camera Inc.｜granville_oshime/dm_reversal｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値1,701｜💰17.0万円｜—｜—
- 9042 阪急阪神ホールディングス｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値5,027｜💰49.6万円｜—｜⚠日程不明
- 7630 壱番屋｜dm_reversal｜⚠減速｜🔴過熱｜PASS｜終値1,243｜💰12.4万円｜—｜⛔型不一致(既に支持帯以下)｜⚠日程不明 ⚠業績基調が下向き（⚠減速）
  > 📌【業態】カレー専門店を直営・FCで全国展開。海外出店を加速。パスタなど新業態も。
  > 📌【いま】終値1,243円・直近5日+0.24%（材料未確認）
  > 📌【調子】⚠減速（1/13）— 質注意
  > 📌【水準】🔴過熱（0.0/7）— PER73.12倍・PEG66.271・52週98.8% ／ 💰単元12.4万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 8194 ライフコーポレーション｜dm_reversal｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値2,716｜💰27.2万円｜—｜—
- 4704 トレンドマイクロ｜an_momentum/an_reversal｜✅順調｜🔴過熱｜FAIL_INSEN｜終値8,404｜💰82.3万円｜—｜⚠日程不明 📐進捗 上振れ 12.0%
## グランビル銘柄
- 6490 PILLAR Corporation｜granville_tenkan｜🚀確変｜🟢値頃｜PASS｜終値3,345｜💰33.5万円｜逆指値3355（上限3388.6） SL3149・乖離+0.3%・想定損失幅6.1%｜⏸位置不適(25MA下 -2.8%)｜⚠日程不明 ⚠市場に劣後 RS20 -8.3pt
  > 📌【業態】流体制御関連のメカニカルシール大手。パッキン、ガスケットなど産業機械向け拡大。
  > 📌【いま】終値3,345円・直近5日+1.26%（材料未確認）
  > 📌【調子】🚀確変（13/13）— 🔼加速
  > 📌【水準】🟢値頃（5.0/7）— PER13.99倍・PEG0.172・52週63.6% ／ 💰単元33.5万円
  > 📌【戦略】当日高値超えの逆指値3355円で順張り参戦を検討。上限3388.6円・SL3149円目安
- 3036 ALCONIX Corporation｜granville_tenkan｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値3,290｜💰33.0万円｜—｜⚠日程不明 📐進捗 上振れ 43.2%
- 7995 Valqua Ltd.｜granville_tenkan｜🚀確変｜🟢値頃｜FAIL_INSEN｜終値6,250｜💰63.5万円｜—｜⚠日程不明
- 3205 Daidoh Limited｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値815｜💰8.1万円｜—｜⚠日程不明
- 6315 Towa Corporation｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,468｜💰25.1万円｜—｜⚠日程不明
- 4027 Tayca Corporation｜granville_tenkan/granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,339｜💰23.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 63.0%
- 9962 MISUMI Group Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,952｜💰39.4万円｜—｜⚠日程不明
- 4587 Peptidream Inc.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,074｜💰10.8万円｜—｜⚠日程不明 📐進捗 遅れ -40.6%
- 4406 New Japan Chemical Co., Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜PASS｜終値264｜💰2.6万円｜—｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明 📐進捗 上振れ 13.9%
  > 📌【業態】オレオケミカル総合メーカー。機能性樹脂原料や医薬中間体等。アルコール、水素添加に強。
  > 📌【いま】終値264円・直近5日+6.45%（材料未確認）
  > 📌【調子】🔥絶好調（9/13）— 🔼加速・🔼進捗先行
  > 📌【水準】💎割安（6.0/7）— PER6.57倍・PEG0.018・52週68.5% ／ 💰単元2.6万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 2678 ASKUL Corporation｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,304｜💰13.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6013 Takuma Co., Ltd.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,550｜💰35.6万円｜—｜⚠日程不明 📐進捗 上振れ 48.5%
- 8051 Yamazen Corporation｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,914｜💰19.0万円｜—｜⚠日程不明 📐進捗 上振れ 31.6%
- 3252 JINUSHI Co.,Ltd.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値2,947｜💰28.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4100 Toda Kogyo Corp.｜granville_tenkan｜🔥絶好調｜💎割安｜FAIL_INSEN｜終値1,870｜💰18.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6482 Yushin Company｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値760｜💰7.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7966 Lintec Corporation｜granville_tenkan｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値5,470｜💰54.5万円｜—｜⚠日程不明 📐進捗 遅れ -12.9%
- 8012 Nagase & Co., Ltd.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値1,267｜💰12.7万円｜—｜⚠日程不明 📐進捗 上振れ 26.1%
- 8697 Japan Exchange Group, Inc.｜granville_tenkan｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,271｜💰22.5万円｜—｜⚠日程不明 📐進捗 上振れ 24.0%
- 2266 Rokko Butter Co., Ltd.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,082｜💰10.9万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 26.4%
- 7944 Roland Corporation｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜終値3,950｜💰39.9万円｜—｜⚠日程不明 📐進捗 上振れ 17.4%
- 4023 Kureha Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値4,410｜💰44.0万円｜—｜⚠日程不明
- 1945 Tokyo Energy & Systems Inc.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値2,105｜💰21.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9075 Fukuyama Transporting Co., Ltd.｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜PASS｜終値6,980｜💰69.8万円｜逆指値6990（上限7059.9） SL6561.2・乖離+0.1%・想定損失幅6.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 10.4% ⚠1単元でリスク枠超過（42,880円）
  > 📌【業態】西日本地盤の路線トラック大手。小口雑貨に強み。セイノーHDと共同運送を推進。
  > 📌【いま】終値6,980円・直近5日+4.18%（材料未確認）
  > 📌【調子】⚡好調（7/13）— 🔼進捗先行
  > 📌【水準】⚪妥当（4.0/7）— PER13.89倍・PEG0.428・52週95.5% ／ 💰単元69.8万円
  > 📌【戦略】当日高値超えの逆指値6990円で順張り参戦を検討。上限7059.9円・SL6561.2円目安／⚠1単元リスク42,880円（枠超過）
- 8803 Heiwa Real Estate Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値2,409｜💰24.1万円｜—｜⚠日程不明 📐進捗 上振れ 24.6%
- 2429 WORLD HOLDINGS CO.,LTD｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,999｜💰29.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 1941 CHUDENKO CORPORATION｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,610｜💰56.6万円｜—｜⚠日程不明
- 6473 JTEKT Corporation｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値2,328｜💰23.1万円｜—｜⚠日程不明
- 3569 Seiren Co.,Ltd.｜granville_tenkan/granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,640｜💰36.0万円｜—｜⚠日程不明
- 6371 Tsubakimoto Chain Co.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,760｜💰27.7万円｜—｜⚠日程不明 📐進捗 上振れ 18.4%
- 8081 Kanaden Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,690｜💰27.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9828 Genki Global Dining Concepts Corp｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,220｜💰32.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -23.5%
- 6958 CMK Corporation｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値765｜💰7.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -42.9%
- 3479 TKP Corporation｜granville_oshime/granville_tenkan｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値2,093｜💰20.8万円｜—｜📐進捗 上振れ 22.3%
- 3486 Global Link Management Inc.｜granville_tenkan｜⚡好調｜💎割安｜FAIL_INSEN｜終値1,970｜💰19.6万円｜—｜⚠日程不明 📐進捗 遅れ -18.2%
- 7972 ITOKI Corporation｜granville_tenkan｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値2,397｜💰24.0万円｜—｜⚠日程不明
- 9252 Last One Mile Co.,Ltd.｜granville_tenkan｜⚡好調｜💎割安｜PASS｜終値4,005｜💰40.0万円｜逆指値4020（上限4060.2） SL3774.1・乖離+0.4%・想定損失幅6.1%｜✅即時可｜—
  > 📌【業態】新電力・ガス、宅配水などインフラサービスの取次ぎ販売。引越・新生活のインフラ代行。
  > 📌【いま】終値4,005円・直近5日+0.38%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 税引前代替
  > 📌【水準】💎割安（6.0/7）— PER7.64倍・PEG0.551・52週49.2% ／ 💰単元40.0万円
  > 📌【戦略】当日高値超えの逆指値4020円で順張り参戦を検討。上限4060.2円・SL3774.1円目安
- 4617 Chugoku Marine Paints,Ltd.｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値3,435｜💰35.7万円｜—｜⚠日程不明 📐進捗 上振れ 16.2%
- 4914 Takasago International Corporation｜granville_tenkan｜⚡好調｜🟢値頃｜FAIL_INSEN｜終値1,378｜💰13.8万円｜—｜⚠日程不明
- 1899 Fukuda Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,600｜💰47.4万円｜—｜⚠日程不明 📐進捗 上振れ 25.8%
- 2206 Ezaki Glico Co., Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値5,178｜💰51.9万円｜—｜⚠日程不明 📐進捗 遅れ -23.3%
- 4403 NOF Corporation｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,743｜💰27.4万円｜—｜⚠日程不明
- 9882 Yellow Hat Ltd.｜granville_tenkan｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,749｜💰17.7万円｜—｜⚠日程不明 📐進捗 上振れ 14.7%
- 4888 STELLA PHARMA CORPORATION｜granville_tenkan｜⚡好調｜🟡やや割高｜PASS｜終値505｜💰5.0万円｜—｜⛔提案なし(指名鮮度切れ 15営業日)｜⚠日程不明 📐進捗 遅れ -38.5%
  > 📌【業態】ステラケミファ系。がん放射線治療用ホウ素医薬品の開発・製造販売。海外も。
  > 📌【いま】終値505円・直近5日+1.81%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 質注意
  > 📌【水準】🟡やや割高（2.8/7）— PER—・PEG—・52週38.2% ／ 💰単元5.0万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 15営業日)）
- 8103 Meiwa Corporation｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値1,041｜💰10.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 9302 MITSUI-SOKO HOLDINGS Co., Ltd.｜granville_tenkan｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値3,228｜💰32.8万円｜—｜⚠日程不明
- 7716 Nakanishi Inc.｜granville_tenkan/granville_oshime｜⚡好調｜🔴過熱｜FAIL_INSEN｜終値1,657｜💰16.9万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 32.3%
- 9890 Makiya Co., Ltd.｜granville_tenkan｜⚡好調｜⏸判定不能（時価総額不整合）｜FAIL_UWAHIGE｜終値1,478｜💰—｜—｜⚠日程不明
- 1417 MIRAIT ONE Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値3,855｜💰38.3万円｜—｜⚠日程不明 📐進捗 上振れ 59.5%
- 6284 日精エー・エス・ビー機械｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値8,880｜💰89.8万円｜—｜⚠日程不明
- 2325 NJS Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値4,120｜💰42.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 37.7%
- 5013 Yushiro Inc.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値3,200｜💰32.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 1820 Nishimatsu Construction Co., Ltd.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値6,267｜💰62.4万円｜—｜⚠日程不明 📐進捗 上振れ 66.1%
- 6908 IRISO Electronics Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜終値2,936｜💰29.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7417 Nanyo Corp.｜granville_tenkan｜✅順調｜🟡やや割高｜PASS｜終値1,866｜💰18.7万円｜逆指値1874（上限1892.7） SL1760.6・乖離+0.4%・想定損失幅6.1%｜✅即時可｜⚠日程不明 📐進捗 上振れ 16.0%
  > 📌【業態】建設機械・産業機械の販売・レンタル会社。下水道更正管ロボットや砕石なども。
  > 📌【いま】終値1,866円・直近5日+2.30%（材料未確認）
  > 📌【調子】✅順調（4/13）— 🔼進捗先行
  > 📌【水準】🟡やや割高（2.0/7）— PER9.94倍・PEG2.021・52週80.2% ／ 💰単元18.7万円
  > 📌【戦略】当日高値超えの逆指値1874円で順張り参戦を検討。上限1892.7円・SL1760.6円目安
- 6965 Hamamatsu Photonics K.K.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,266.5｜💰23.0万円｜—｜⚠日程不明
- 7239 TACHI-S Co., Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値2,631｜💰26.2万円｜—｜⚠日程不明
- 1925 Daiwa House Industry Co., Ltd.｜granville_tenkan/sr_universe｜🔻悪化｜⚪妥当｜FAIL_UWAHIGE｜終値2,412｜💰23.9万円｜—｜⚠日程不明 📐進捗 上振れ 33.0%
- 1928 積水ハウス｜granville_tenkan/sr_universe｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値3,352｜💰33.3万円｜—｜⚠日程不明 📐進捗 上振れ 10.8%
- 5334 Niterra Co.,Ltd.｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_UWAHIGE｜終値3,931｜💰39.3万円｜—｜⚠日程不明 📐進捗 上振れ 75.4%
- 9823 Mammy Mart Holdings Corporation｜granville_tenkan｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,000｜💰10.1万円｜—｜⚠日程不明
- 3231 Nomura Real Estate Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_INSEN｜終値933.1｜💰9.3万円｜—｜⚠日程不明 📐進捗 遅れ -34.8%
- 5461 Chubu Steel Plate Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜終値2,066｜💰20.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -18.7%
- 9003 Sotetsu Holdings, Inc.｜granville_tenkan｜✅順調｜🟡やや割高｜FAIL_UWAHIGE｜終値2,596｜💰25.9万円｜—｜⚠日程不明 📐進捗 上振れ 18.6%
- 9031 Nishi-Nippon Railroad Co., Ltd.｜granville_tenkan｜🔻悪化｜🟡やや割高｜FAIL_UWAHIGE｜終値3,138｜💰31.1万円｜—｜⚠日程不明 📐進捗 上振れ 38.4%
- 1860 Toda Corporation｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値1,586｜💰15.8万円｜—｜⚠日程不明 📐進捗 上振れ 64.9%
- 7984 Kokuyo Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値891｜💰8.8万円｜—｜⚠日程不明 📐進捗 上振れ 16.2%
- 7988 Nifco Inc.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,700｜💰27.0万円｜—｜⚠日程不明 📐進捗 上振れ 13.3%
- 4041 Nippon Soda Co., Ltd.｜granville_tenkan｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値4,125｜💰40.8万円｜—｜⚠日程不明 📐進捗 上振れ 18.8%
- 9755 OYO Corporation｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,750｜💰27.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -16.7%
- 7745 A&D HOLON Holdings Company. Limited｜granville_tenkan｜➖横ばい｜🟡やや割高｜FAIL_UWAHIGE｜終値2,927｜💰29.5万円｜—｜⚠日程不明 📐進捗 遅れ -21.7%
- 8273 Izumi Co., Ltd.｜granville_tenkan｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値1,016｜💰10.2万円｜—｜—
- 6465 HOSHIZAKI Corp.｜granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値2,697.5｜💰26.8万円｜—｜⚠日程不明
- 4826 Computer Institute Of Japan, Ltd.｜granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_INSEN｜終値557｜💰5.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 6951 JEOL Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値7,090｜💰71.9万円｜—｜⚠日程不明 📐進捗 遅れ -52.9%
- 9468 Kadokawa Corporation｜granville_tenkan｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値3,662｜💰36.6万円｜—｜⚠日程不明 📐進捗 遅れ -27.0%
- 6328 Ebara Jitsugyo Co., Ltd.｜granville_tenkan｜⚠減速｜⚪妥当｜FAIL_INSEN｜終値2,503｜💰25.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 2267 Yakult Honsha Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値2,825｜💰28.1万円｜—｜⚠日程不明
- 9726 KNT-CT Holdings Co., Ltd.｜granville_tenkan｜⚠減速｜🔴過熱｜FAIL_UWAHIGE｜終値1,930｜💰19.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 2432 DeNA Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値2,615｜💰25.9万円｜—｜⚠日程不明
- 3401 Teijin Limited｜granville_oshime/granville_tenkan｜業績データ取得不可(経常益予想非開示)｜🟢値頃｜FAIL_INSEN｜終値1,737｜💰17.5万円｜—｜⚠日程不明
- 5101 Yokohama Rubber Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値7,565｜💰75.2万円｜—｜⚠日程不明
- 6141 DMG MORI CO., LTD.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,716｜💰26.6万円｜—｜⚠日程不明
- 8253 Credit Saison Co., Ltd.｜granville_tenkan｜取得不可｜🟢値頃｜FAIL_INSEN｜終値4,959｜💰49.7万円｜—｜⚠日程不明
- 6113 AMADA Co., Ltd.｜granville_tenkan｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値2,547｜💰25.5万円｜—｜⚠日程不明
- 4994 Taisei Lamick Group Head Quarter & Innovation Co.,Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値3,230｜💰32.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 23.8%
- 9344 Axis Consulting Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,558｜💰15.2万円｜—｜⚠日程不明 📐進捗 上振れ 37.9%
- 3053 Pepper Food Service Co., Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値208｜💰2.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 5121 FUJIKURA COMPOSITES Inc.｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,400｜💰33.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7846 PILOT Corporation｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値1,974｜💰20.1万円｜—｜⚠日程不明 📐進捗 上振れ 16.6%
- 3864 Mitsubishi Paper Mills, Ltd.｜granville_oshime｜🔥絶好調｜🟢値頃｜FAIL_UWAHIGE｜終値653｜💰6.4万円｜—｜⚠日程不明
- 8173 Joshin Corporation｜granville_oshime｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値4,330｜💰43.1万円｜—｜⚠日程不明 📐進捗 上振れ 36.2%
- 4919 Milbon Co., Ltd.｜granville_oshime｜🔥絶好調｜🟡やや割高｜FAIL_INSEN｜終値3,670｜💰37.2万円｜—｜⚠日程不明 📐進捗 上振れ 35.7%
- 153A Caulis, Inc.｜granville_oshime｜🔥絶好調｜🔴過熱｜PASS｜終値3,120｜💰31.2万円｜—｜⛔提案なし(指名鮮度切れ 13営業日)｜⚠日程不明 織り込み済みの可能性（押し目待ち推奨圏）
  > 📌【業態】法人向けクラウド型不正アクセス検知サービス提供。金融機関向けマネロン対策に強み。
  > 📌【いま】終値3,120円・直近5日+5.48%（材料未確認）
  > 📌【調子】🔥絶好調（8/13）— ⚠減速
  > 📌【水準】🔴過熱（1.0/7）— PER57.67倍・PEG1.843・52週95.2% ／ 💰単元31.2万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 13営業日)）
- 6730 Axell Corporation｜granville_oshime｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値1,562｜💰15.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -16.7%
- 2207 MEITO CO. LTD.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,028｜💰20.3万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -18.9%
- 2730 Edion Corporation｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値2,580｜💰25.7万円｜—｜⚠日程不明 📐進捗 上振れ 15.4%
- 6036 KeePer Technical Laboratory Co.Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,854｜💰18.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8159 Tachibana Eletech Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,630｜💰46.8万円｜—｜⚠日程不明 📐進捗 上振れ 33.0%
- 4544 H.U.Group Holdings, Inc.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,241｜💰42.4万円｜—｜⚠日程不明
- 8410 Seven Bank, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値346.6｜💰3.5万円｜—｜⚠日程不明
- 4417 Global Security Experts Inc.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値9,390｜💰93.9万円｜指値8540 SL8501.2・乖離-9.1%・寄り前GD-2%超で取消・想定損失幅0.5%｜⏳待機: 到達まで乖離-9.1%｜⚠日程不明
  > 📌【業態】情報・通信業（ITコンサルティング・サイバーセキュリティ・情報セキュリティ関連）
  > 📌【いま】終値9,390円・直近5日+11.52%（材料未確認）
  > 📌【調子】⚡好調（7/13）— ⚠下期依存
  > 📌【水準】🔴過熱（1.0/7）— PER70.71倍・PEG2.092・52週100.0% ／ 💰単元93.9万円
  > 📌【戦略】8540円までの押し目を指値で待つ。SL8501.2円（25日線基準）
- 1762 Takamatsu Construction Group Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値4,575｜💰46.4万円｜—｜⚠日程不明 📐進捗 上振れ 94.5%
- 4848 Fullcast Holdings Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値1,827｜💰18.1万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8158 Soda Nikka Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値1,512｜💰15.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 2602 Nisshin OilliO Group, Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値2,114｜💰21.1万円｜—｜⚠日程不明 📐進捗 上振れ 32.3%
- 7976 Mitsubishi Pencil Co., Ltd.｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,240｜💰32.6万円｜—｜⚠日程不明 📐進捗 上振れ 20.0%
- 2820 Yamami Co.｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜終値4,130｜💰41.3万円｜—｜⛔型不一致(既に支持帯以下)｜⚠日程不明
  > 📌【業態】西日本で豆腐と関連製品を製造・販売。中国地方で高シェア。関東に注力中。
  > 📌【いま】終値4,130円・直近5日+0.12%（材料未確認）
  > 📌【調子】⚡好調（6/13）— 🔼加速・🔼進捗先行
  > 📌【水準】🟡やや割高（2.0/7）— PER27.85倍・PEG1.468・52週87.8% ／ 💰単元41.3万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 6238 FURYU CORP.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値1,879｜💰18.5万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -10.1%
- 6947 Zuken Inc.｜granville_oshime｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値5,690｜💰56.7万円｜—｜⚠日程不明 📐進捗 上振れ 23.2%
- 7085 Curves Holdings Co., Ltd.｜granville_oshime｜⚡好調｜🟡やや割高｜PASS｜終値1,049｜💰10.5万円｜—｜⛔型不一致(既に支持帯以下)｜📑TOPIX低減対象（次 01/29 第2回/8）
  > 📌【業態】女性向けフィットネス施設「カーブス」を運営。欧米でもFC。コシダカHDからスピンオフ上場。
  > 📌【いま】終値1,049円・直近5日+1.84%（材料未確認）
  > 📌【調子】⚡好調（6/13）
  > 📌【水準】🟡やや割高（2.0/7）— PER17.14倍・PEG1.264・52週83.0% ／ 💰単元10.5万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 2805 S&B Foods Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値7,350｜💰72.6万円｜—｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 📐進捗 上振れ 24.6%
- 7947 FP Corporation｜granville_oshime｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値3,360｜💰33.6万円｜—｜⚠日程不明 📐進捗 上振れ 10.5%
- 8200 Ringer Hut Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値2,577｜💰25.7万円｜—｜📐進捗 上振れ 11.9%
- 4972 Soken Chemical & Engineering Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜PASS｜終値6,060｜💰60.6万円｜指値5970 SL5941.2・乖離-1.5%・寄り前GD-2%超で取消・想定損失幅0.5%｜✅即時可｜⚠日程不明
  > 📌【業態】化学
  > 📌【いま】終値6,060円・直近5日+7.64%（材料未確認）
  > 📌【調子】⚡好調（5/13）— 🔼加速
  > 📌【水準】🔴過熱（0.0/7）— PER22.35倍・PEG2.729・52週78.4% ／ 💰単元60.6万円
  > 📌【戦略】5970円までの押し目を指値で待つ。SL5941.2円（25日線基準）
- 8153 Mos Food Services, Inc.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値4,875｜💰48.0万円｜—｜⚠日程不明
- 8179 Royal Holdings Co., Ltd.｜granville_oshime｜⚡好調｜🔴過熱｜FAIL_UWAHIGE｜終値1,770｜💰17.5万円｜—｜⚠日程不明 📐進捗 遅れ -10.8%
- 4547 Kissei Pharmaceutical Co., Ltd.｜granville_oshime｜⚠減速｜⚪妥当｜FAIL_UWAHIGE｜終値4,645｜💰46.0万円｜—｜⚠日程不明
- 9470 Gakken Holdings Co., Ltd.｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,081｜💰10.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 436A CyberSolutions, Inc.｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜終値1,640｜💰16.5万円｜—｜⚠日程不明
- 6080 M&A Capital Partners Co. Ltd.｜granville_oshime｜✅順調｜⚪妥当｜FAIL_INSEN｜終値4,325｜💰43.7万円｜—｜⚠日程不明
- 9889 JBCC Holdings Inc.｜granville_oshime｜✅順調｜🟡やや割高｜PASS｜終値2,379｜💰23.8万円｜指値2178 SL2166.8・乖離-8.4%・寄り前GD-2%超で取消・想定損失幅0.5%｜⏳待機: 到達まで乖離-8.4%｜⚠日程不明
  > 📌【業態】ITサービス大手。超高速開発やクラウド、セキュリティ、データ連携などに強み。
  > 📌【いま】終値2,379円・直近5日+10.86%（材料未確認）
  > 📌【調子】✅順調（4/13）— ⚠減速
  > 📌【水準】🟡やや割高（2.0/7）— PER23.84倍・PEG1.294・52週99.0% ／ 💰単元23.8万円
  > 📌【戦略】2178円までの押し目を指値で待つ。SL2166.8円（25日線基準）
- 4418 Japan Data Science Consortium Co Ltd.｜granville_rebound/granville_oshime｜⚠減速｜🔴過熱｜FAIL_INSEN｜終値1,225｜💰12.5万円｜—｜⚠日程不明 📐進捗 上振れ 74.9%
- 3399 Maruchiyo Yamaokaya Corporation｜granville_oshime/granville_rebound｜✅順調｜🔴過熱｜FAIL_INSEN｜終値4,665｜💰45.8万円｜—｜⚠日程不明
- 3762 TechMatrix Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,750｜💰35.5万円｜—｜⚠日程不明
- 4343 AEON Fantasy Co.,LTD.｜granville_oshime｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値3,785｜💰36.8万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） 📐進捗 上振れ 31.8%
- 7504 Kohsoku Corporation｜granville_oshime｜✅順調｜🔴過熱｜PASS｜終値5,790｜💰57.9万円｜—｜⛔型不一致(既に支持帯以下)｜⚠日程不明 📐進捗 上振れ 24.4%
  > 📌【業態】食品軽包装資材商社。食品加工業向け中心。東北・北関東地盤。M&Aで拡大。
  > 📌【いま】終値5,790円・直近5日+2.12%（材料未確認）
  > 📌【調子】✅順調（4/13）— 質注意・🔼加速・🔼進捗先行
  > 📌【水準】🔴過熱（0.0/7）— PER27.98倍・PEG6.914・52週89.0% ／ 💰単元57.9万円
  > 📌【戦略】発注対象外（⛔型不一致(既に支持帯以下)）
- 7128 UNISOL Holdings Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_INSEN｜終値2,771｜💰28.0万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 上振れ 15.7%
- 7552 Happinet Corporation｜granville_oshime｜✅順調｜🔴過熱｜FAIL_UWAHIGE｜終値6,810｜💰65.7万円｜—｜⚠日程不明 📐進捗 上振れ 52.0%
- 6196 Strike Group Co., Ltd.｜granville_oshime｜➖横ばい｜⚪妥当｜FAIL_UWAHIGE｜終値1,996｜💰19.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 8255 Axial Retailing, Inc.｜granville_oshime｜➖横ばい｜🟡やや割高｜FAIL_INSEN｜終値1,388｜💰14.0万円｜—｜⚠日程不明 📐進捗 上振れ 16.7%
- 338A ZenmuTech,Inc.｜granville_oshime｜🔻悪化｜🔴過熱｜FAIL_INSEN｜終値4,215｜💰42.6万円｜—｜⚠日程不明
- 2004 Showa Sangyo Co., Ltd.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値4,060｜💰40.2万円｜—｜⚠日程不明
- 8163 SRS HOLDINGS CO.,LTD.｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値2,135｜💰20.5万円｜—｜⚠日程不明 📐進捗 遅れ -24.8%
- 9746 TKC Corporation｜granville_oshime｜➖横ばい｜🔴過熱｜FAIL_UWAHIGE｜終値4,345｜💰43.2万円｜—｜⚠日程不明
- 3182 Oisix Inc.｜granville_oshime｜取得不可｜🟢値頃｜PASS｜終値1,780｜💰17.8万円｜指値1740 SL1731.7・乖離-2.2%・寄り前GD-2%超で取消・想定損失幅0.5%・移行措置銘柄: 01/29 の引けにパッシブ売り（8回に分けて低減）。実施日前後の寄り・引けの需給に注意｜⏸位置不適(25日線 下向き -0.24%)｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
  > 📌【業態】有機野菜・青果物、加工品をネット販売。移動店舗、直納強化。傘下にシダックス。
  > 📌【いま】終値1,780円・直近5日-0.22%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】🟢値頃（5.0/7）— PER10.45倍・PEG—・52週73.9% ／ 💰単元17.8万円
  > 📌【戦略】1740円までの押し目を指値で待つ。SL1731.7円（25日線基準）
- 4933 I-ne CO., LTD.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_INSEN｜終値2,246｜💰22.4万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 3932 Akatsuki, Inc.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値1,520｜💰15.2万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7616 Colowide Co., Ltd.｜granville_oshime｜取得不可｜⚪妥当｜FAIL_UWAHIGE｜終値2,463｜💰24.2万円｜—｜⚠日程不明
- 4565 Nxera Pharma Co., Ltd.｜granville_oshime｜業績データ取得不可(経常益予想非開示)｜🟡やや割高｜FAIL_INSEN｜終値2,147｜💰21.5万円｜—｜⚠日程不明
- 7844 Marvelous Inc.｜granville_oshime｜未評価｜－未評価（次回①-9で算定）｜FAIL_UWAHIGE｜終値668｜💰—｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 7360 ONDECK Co., Ltd.｜granville_rebound｜🔥絶好調｜💎割安｜FAIL_UWAHIGE｜終値930｜💰9.2万円｜—｜📐進捗 遅れ -17.6%
- 4616 Kawakami Paint Mfg.Co.,Ltd.｜granville_rebound｜🔥絶好調｜🟢値頃｜PASS｜終値1,054｜💰10.5万円｜—｜⛔提案なし(指名鮮度切れ 21営業日)｜—
  > 📌【業態】三井物産系。塗料中堅。二輪車用で最大手。住宅、機械用も。粉体塗料に力。
  > 📌【いま】終値1,054円・直近5日+4.25%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— 🔼進捗先行
  > 📌【水準】🟢値頃（5.6/7）— PER6.36倍・PEG0.012・52週48.4% ／ 💰単元10.5万円
  > 📌【戦略】発注対象外（⛔提案なし(指名鮮度切れ 21営業日)）
- 3753 FLIGHT SOLUTIONS Inc.｜granville_rebound｜🔥絶好調｜🟢値頃｜FAIL_INSEN｜終値245｜💰2.5万円｜—｜⚠日程不明 📐進捗 遅れ -10.9%
- 4431 Smaregi, Inc.｜granville_rebound｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値3,225｜💰32.9万円｜—｜⚠日程不明 📐進捗 上振れ 10.7%
- 6184 Kamakura Shinsho, Ltd.｜granville_rebound｜⚡好調｜⚪妥当｜FAIL_UWAHIGE｜終値573｜💰5.7万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4052 Ficha Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値599｜💰6.2万円｜—｜⚠日程不明 📐進捗 上振れ 32.0%
- 6533 Orchestra Holdings Inc.｜granville_rebound｜⚡好調｜🟡やや割高｜FAIL_INSEN｜終値1,801｜💰18.6万円｜—｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明
- 4840 TriIs Incorporated｜granville_rebound｜🔻悪化｜🔴過熱｜FAIL_INSEN｜終値826｜💰8.5万円｜—｜⚠日程不明
- 3843 FreeBit Co., Ltd.｜granville_rebound｜✅順調｜🟡やや割高｜PASS｜終値1,992｜💰19.9万円｜指値1992（終値指値） SL1871・想定損失幅6.1%・移行措置銘柄: 01/29 の引けにパッシブ売り（8回に分けて低減）。実施日前後の寄り・引けの需給に注意｜✅即時可｜📑TOPIX低減対象（次 01/29 第2回/8） ⚠日程不明 📐進捗 遅れ -16.5%
  > 📌【業態】ネット接続にインフラ提供サービス。ドコモと提携、MVNOトーン運営。企業DX支援も展開。
  > 📌【いま】終値1,992円・直近5日+4.68%（材料未確認）
  > 📌【調子】✅順調（3/13）— ⚠減速・⚠進捗遅れ
  > 📌【水準】🟡やや割高（2.0/7）— PER9.66倍・PEG1.931・52週84.7% ／ 💰単元19.9万円
  > 📌【戦略】当日終値1992円の指値で反転を取りにいく。SL1871円（直近5日安値）
- 3845 I-Freek Mobile Inc.｜granville_rebound｜🔻悪化｜⚪妥当｜FAIL_INSEN｜終値272｜💰2.7万円｜—｜⚠日程不明 📐進捗 遅れ -10.6%
- 3077 Horiifoodservice Co., Ltd.｜granville_rebound｜判定保留(変則決算)｜🟢値頃｜FAIL_INSEN｜終値1,120｜💰11.4万円｜—｜—
- 4192 SpiderPlus & Co.｜granville_rebound｜取得不可｜🟢値頃｜FAIL_UWAHIGE｜終値304｜💰3.0万円｜—｜⚠日程不明
- 4588 Oncolys BioPharma, Inc.｜granville_rebound｜取得不可｜⏸判定不能｜PASS｜終値4,065｜💰40.6万円｜指値4065（終値指値） SL3500・想定損失幅13.9%｜✅即時可｜📑TOPIX新規採用（2026-10-30 組入） ⚠日程不明 ⚠1単元でリスク枠超過（56,500円）
  > 📌【業態】創薬ベンチャー。希少がんや重症感染症などに主眼。独自のウイルス技術を活用。
  > 📌【いま】終値4,065円・直近5日-39.06%（材料未確認）
  > 📌【調子】取得不可（—/13）
  > 📌【水準】⏸判定不能（—/7）— PER—・PEG—・52週29.2% ／ 💰単元40.6万円
  > 📌【戦略】当日終値4065円の指値で反転を取りにいく。SL3500円（直近5日安値）／⚠1単元リスク56,500円（枠超過）
## 変化点銘柄
変化点の枝は 2026年12月23日 に停止（①-7 は状態の記録へ移行）
## 📡常駐観測（sr_universe のみ）
- 5020 ENEOSホールディングス｜sr_universe｜🔥絶好調｜💎割安｜PASS｜終値1,264｜💰12.6万円｜—｜📡常駐観測（提案なし）｜⚠日程不明 📐進捗 上振れ 65.3%
  > 📌【業態】石油元売り最大手。東燃ゼネラルと統合。機能材や石油・天然ガス開発にも強み。
  > 📌【いま】終値1,264円・直近5日+3.44%（材料未確認）
  > 📌【調子】🔥絶好調（10/13）— 税引前代替・🔼加速・🔼進捗先行
  > 📌【水準】💎割安（7.0/7）— PER5.45倍・PEG0.055・52週35.5% ／ 💰単元12.6万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 6594 ニデック｜sr_universe｜🔥絶好調｜⚪妥当｜FAIL_INSEN｜終値2,179｜💰21.8万円｜—｜⚠日程不明
- 5802 住友電気工業｜sr_universe｜⚡好調｜💎割安｜FAIL_UWAHIGE｜終値1,589｜💰16.0万円｜—｜⚠日程不明 📐進捗 上振れ 19.3%
- 7201 日産自動車｜sr_universe｜⚡好調｜🟢値頃｜FAIL_UWAHIGE｜終値271.3｜💰2.7万円｜—｜⚠日程不明
- 7011 三菱重工業｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,541｜💰35.6万円｜—｜⚠日程不明 📐進捗 上振れ 11.2%
- 8830 住友不動産｜sr_universe｜⚡好調｜⚪妥当｜FAIL_INSEN｜終値3,730｜💰37.3万円｜—｜⚠日程不明
- 8267 イオン｜sr_universe｜⚡好調｜⚪妥当｜PASS｜終値1,184｜💰11.8万円｜—｜📡常駐観測（提案なし）｜📐進捗 遅れ -10.8%
  > 📌【業態】総合小売大手。国内流通で首位。総合、食品スーパーが核、傘下に不動産・金融。
  > 📌【いま】終値1,184円・直近5日+3.54%（材料未確認）
  > 📌【調子】⚡好調（5/13）— ⚠進捗遅れ
  > 📌【水準】⚪妥当（3.0/7）— PER44.85倍・PEG2.321・52週6.0% ／ 💰単元11.8万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 5713 住友金属鉱山｜sr_universe｜⚡好調｜🟡やや割高｜FAIL_UWAHIGE｜終値6,212｜💰62.4万円｜—｜⚠日程不明
- 9603 エイチ・アイ・エス｜sr_universe｜✅順調｜💎割安｜FAIL_INSEN｜終値919｜💰9.2万円｜—｜⚠日程不明
- 6301 小松製作所｜sr_universe｜✅順調｜🟡やや割高｜PASS｜終値6,270｜💰62.7万円｜—｜📡常駐観測（提案なし）｜⚠日程不明
  > 📌【業態】建機最大手、世界2位。現地生産大。産業機械や鉱山機械も。IT活用に強み。
  > 📌【いま】終値6,270円・直近5日+2.30%（材料未確認）
  > 📌【調子】✅順調（4/13）— 税引前代替・質注意
  > 📌【水準】🟡やや割高（2.0/7）— PER14.54倍・PEG7.271・52週42.9% ／ 💰単元62.7万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 7012 川崎重工業｜sr_universe｜✅順調｜⚪妥当｜FAIL_INSEN｜終値2,047｜💰20.5万円｜—｜⚠日程不明 📐進捗 上振れ 52.4%
- 6920 レーザーテック｜sr_universe｜✅順調｜⚪妥当｜PASS｜終値37,700｜💰377.0万円｜—｜📡常駐観測（提案なし）｜⚠日程不明 📐進捗 遅れ -21.7%
  > 📌【業態】先端半導体マスク欠陥検査装置が軸。マスクブランクス検査装置も。EUV光源は独占。
  > 📌【いま】終値37,700円・直近5日-0.53%（材料未確認）
  > 📌【調子】✅順調（3/13）— ⚠進捗遅れ・⚠下期依存
  > 📌【水準】⚪妥当（3.0/7）— PER37.58倍・PEG2.370・52週30.2% ／ 💰単元377.0万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 3289 東急不動産ホールディングス｜sr_universe｜➖横ばい｜🟢値頃｜FAIL_INSEN｜終値1,258.5｜💰12.5万円｜—｜⚠日程不明 📐進捗 遅れ -14.4%
- 7182 ゆうちょ銀行｜sr_universe｜取得不可｜🟢値頃｜FAIL_INSEN｜終値2,866｜💰28.7万円｜—｜⚠日程不明
- 4519 中外製薬｜sr_universe｜取得不可｜⚪妥当｜FAIL_INSEN｜終値7,101｜💰71.1万円｜—｜⚠日程不明
- 7741 HOYA｜sr_universe｜業績データ取得不可(経常益予想非開示)｜⚪妥当｜FAIL_INSEN｜終値24,800｜💰250.8万円｜—｜⚠日程不明
- 8031 三井物産｜sr_universe｜業績データ取得不可(売上予想非開示)｜⏸判定不能｜PASS｜終値4,966｜💰49.7万円｜—｜📡常駐観測（提案なし）｜⚠日程不明
  > 📌【業態】総合商社の名門。鉄鉱石、原油の生産権益量、インフラで強力。海外も収益源。
  > 📌【いま】終値4,966円・直近5日+2.90%（材料未確認）
  > 📌【調子】業績データ取得不可(売上予想非開示)（—/13）— 税引前代替
  > 📌【水準】⏸判定不能（—/7）— PER13.33倍・PEG—・52週24.6% ／ 💰単元49.7万円
  > 📌【戦略】発注対象外（📡常駐観測（提案なし））
- 8306 三菱UFJフィナンシャル・グループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値3,100｜💰31.0万円｜—｜⚠日程不明
- 8316 三井住友フィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値2,999｜💰30.0万円｜—｜⚠日程不明
- 8411 みずほフィナンシャルグループ｜sr_universe｜取得不可｜⏸判定不能｜FAIL_INSEN｜終値7,630｜💰76.5万円｜—｜⚠日程不明
- 8601 大和証券グループ本社｜sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値1,704｜💰17.0万円｜—｜⚠日程不明
- 8604 野村ホールディングス｜sr_universe｜取得不可｜⏸判定不能｜FAIL_UWAHIGE｜終値1,428｜💰14.2万円｜—｜⚠日程不明
## ⚡材料後出し
- その日の足は開示前の情報。判定は参考値
- 6533 Orchestra Holdings Inc.｜FAIL_INSEN｜12-30 16:15 🏛 当社株式の監理銘柄（審査中）指定に関するお知らせ（他1件）
- 8316 三井住友フィナンシャルグループ｜FAIL_INSEN｜12-30 19:15 📌 YES BANK Limited株式の追加取得および三井住友銀行のインド拠点との合併を通じた連結子会社化について（他1件）
- 7261 Mazda Motor Corporation｜FAIL_UWAHIGE｜12-30 17:00 📌 当社システムへの不正アクセスによる個人情報漏えいの可能性に関するお詫びとお知らせ（他1件）
- 6184 Kamakura Shinsho, Ltd.｜FAIL_UWAHIGE｜12-30 16:30 📌 当社子会社への不正アクセスによる個人情報漏えいのおそれに関するお詫びとお知らせ（他1件）
- 7350 Okinawa Financial Group, Inc.｜FAIL_INSEN｜12-30 15:30 📌 株式会社沖縄海邦銀行株式の取得に関するお知らせ
- いずれも PASS ではないため、提案への影響は 0件
## 📢開示
- 使用した一覧URL: https://kabutan.jp/disclosures/?kubun=&date=20261230&page=1〜6・date=20261229&page=1（前回実行以降の掲載は 0件）・フォールバックなし・①-9へ引き渡し 0件
- 🏛 6533 オーケストラ｜12-30 16:15｜当社株式の監理銘柄（審査中）指定に関するお知らせ
- 📌 8316 三井住友ＦＧ｜12-30 19:15｜Consolidation of YES BANK Limited through Additional Share Aquisition and Merger with SMBC's India Operations
- 📌 8316 三井住友ＦＧ｜12-30 19:15｜YES BANK Limited株式の追加取得および三井住友銀行のインド拠点との合併を通じた連結子会社化について
- 📌 7261 マツダ｜12-30 17:00｜Apology and Notice Regarding the Possible Leakage of Personal Information Due to Unauthorized Access to Our Systems
- 📌 7261 マツダ｜12-30 17:00｜当社システムへの不正アクセスによる個人情報漏えいの可能性に関するお詫びとお知らせ
- 📌 6184 鎌倉新書｜12-30 16:30｜Apology and Notice Concerning the Possible Leakage of Personal Information Due to Unauthorized Access to a Subsidiary
- 📌 6184 鎌倉新書｜12-30 16:30｜当社子会社への不正アクセスによる個人情報漏えいのおそれに関するお詫びとお知らせ
- 📌 6533 オーケストラ｜12-30 16:15｜Notice Concerning Designation of the Company’s Shares as Securities Under Supervision (Examination)
- 📌 7350 おきなわＦＧ｜12-30 15:30｜株式会社沖縄海邦銀行株式の取得に関するお知らせ
## 総当りゲート
- **5手法・スキャン**（278）
  - PASS 47: 3374 6570 6862 5027 5537 7318 3556 7678 4477 4441 618A 4060 4175 4188 6877 8233 3086 2433 6460 9166 9308 460A 9432 9433 4062 6857 8035 6981 7735 6146 9984 5411 7832 7203 8058 8591 6963 5367 1605 8795 2914 4478 9861 9531 3091 8218 7630
  - FAIL_UWAHIGE 114: 6167 4238 3277 6264 421A 4434 1436 3915 6418 656A 147A 3675 6071 4377 146A 9556 6387 2980 262A 9560 5038 5136 3798 4743 247A 4255 150A 7261 7550 7581 7956 4887 2782 9706 7740 9336 9024 2726 6412 8111 3349 4776 2685 4527 9627 3038 9843 9869 9008 4967 4324 4755 8698 3131 446A 9434 8793 4063 6505 4658 6702 6701 6861 9501 6762 6758 6988 6501 2802 6723 5401 7267 4307 7013 4502 4684 4568 9020 9202 8801 9201 8766 4005 4661 3382 4689 4680 3397 3197 8804 9143 1878 8113 8252 2269 9532 2875 9021 2810 9007 9602 2502 3003 9064 8227 2503 417A 7453 3563 9041 9989 9022 2002 9042
  - FAIL_INSEN 117: 4249 6998 7480 276A 3475 3696 8704 9341 135A 212A 4286 9211 286A 4771 1435 5892 4058 558A 8151 3496 7409 7047 277A 4259 3560 1960 7685 8346 3498 3186 8392 8524 8386 8388 8344 8393 3116 9069 9621 7545 9536 4784 7564 7350 8022 3769 8923 3291 3279 3097 3880 4751 6463 3099 9010 7381 4506 5831 7322 7389 8304 8343 8359 8360 8361 8399 8544 7337 8358 8600 8541 7173 7184 7380 8387 319A 8616 3994 5218 7747 7921 6521 9880 6503 1961 1969 1980 6367 1982 5302 9960 3407 4452 1801 8802 9983 1812 8951 8952 4716 8309 3391 8282 3092 2587 3050 8276 4912 7649 9948 7419 4927 9887 3088 3048 8194 4704
- **グランビル**（153）
  - PASS 17: 6490 4406 9075 9252 4888 7417 153A 4417 2820 7085 4972 9889 7504 3182 4616 3843 4588
  - FAIL_UWAHIGE 62: 9962 2678 6482 7966 8697 2266 4023 2429 6473 3569 6371 8081 6958 3479 7972 4403 9890 1417 1820 6908 1925 1928 5334 5461 9003 9031 4041 7745 6465 9468 2267 9726 2432 5101 6113 4994 9344 5121 3864 6730 4848 2602 6238 2805 7947 8200 8153 8179 4547 3762 4343 7552 6196 2004 8163 9746 3932 7616 7844 7360 6184 4192
  - FAIL_INSEN 74: 3036 7995 3205 6315 4027 4587 6013 8051 3252 4100 8012 7944 1945 8803 1941 9828 3486 4617 4914 1899 2206 9882 8103 9302 7716 6284 2325 5013 6965 7239 9823 3231 1860 7984 7988 9755 8273 4826 6951 6328 3401 6141 8253 3053 7846 8173 4919 2207 2730 6036 8159 4544 8410 1762 8158 7976 6947 9470 436A 6080 4418 3399 7128 8255 338A 4933 4565 3753 4431 4052 6533 4840 3845 3077
- **変化点**（0）
- **常駐観測**（22）
  - PASS 5: 5020 8267 6301 6920 8031
  - FAIL_UWAHIGE 5: 5802 7201 5713 8601 8604
  - FAIL_INSEN 12: 6594 7011 8830 9603 7012 3289 7182 4519 7741 8306 8316 8411
- 除籍（first_seen から30暦日超・SBIグループ登録解除候補）0件
## 機械詳細
- 評価 453（pool 453）・SKIP 0・log 追記 1件
- 判定: PASS 69／PASS_DOJI 0／FAIL_UWAHIGE 181／FAIL_INSEN 203／SKIP 0・1306 取得 可
- 候補収集: {'kenmo_momentum': 12, 'kenmo_newhigh': 1, 'choruko_reversal': 15, 'stf_kakuhen': 6, 'granville_tenkan': 10, 'granville_oshime': 10, 'ai_momentum': 5, 'an_momentum': 3, 'dm_momentum': 8, 'sr_momentum': 9, 'dm_reversal': 3, 'sr_reversal': 1}・新規 10・除籍 0・未マージPR由来 0（直近24時間の他ブランチはすべて main に反映済み）・熟成由来の候補 0件（うちPASS 0）
- 常駐観測のみの銘柄の last_seen は前夜までと同じく更新していない（更新すると指名の鮮度と nominations の意味が変わるため）
- ヘッドライン: PASS 全 69 件に付与（抜粋なし）・通知は選抜 8件のみ
- gate_history: gate_history/2026-12-30.json 新規作成（verdicts 453／nominations 76（新規 10／再指名 66））
- grades.json 1316銘柄/796KB・業種別PER中央値 30業種（母数不足 5）・spm 付与 1259件
- method_score 保持 63件／null 390件
- kabutan 新規取得: 決算ページ 69件・トップページ 2件・50件上限の打ち切り 0・業種の埋め戻し 0件
- profile_cache 総数 1292・本夜追加 2・業態「未取得」で出た件数 0・業種 付与済み453／未付与0
- earnings_log 総数 545／本夜追記 0／リターン補完 2／日足が無く補完不可 220・gyoseki history 退避 0
- pool_bars.json 456銘柄/384KB（1306 含む）
- 鮮度ゲート: 鮮度切れ除外 21件・nom_age分布 0-2:155/3-10:152/11+:146・last_seen欠損 0件
- トレンド文脈: ctx 合致88／不一致121／レンジ220／判定不能24・PASS のうち ctx 合致 13件・形態が付いた銘柄 231件
- 3日ルール: 判定4銘柄・streak≥3 0・streak=2 2・判定不可0
- 開示の分類別件数: {'📌': 8, '🏛': 1}・⚡材料後出し 5件
- 権利情報: rights_cache 総数 820・本夜 配当更新 14件／優待取得 0件（優待ページが取得拒否のため 1件で打ち切り）・優待は不明のまま
- 次回決算日: 付与 214件（一覧 122/個別 92）／未発表 1102件・前年同期発表日 付与 937件・earnings_calendar.json 1316銘柄/213KB（目安200KB超。過去発表日の本数は減らしていない）
- STEP 4.8 週末ブリーフ: 実行（week_open=true）
- master.json 変更行数: +11463/-12128
