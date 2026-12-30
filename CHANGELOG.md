# Changelog

## v2.21.0 — 2026-12-30

- index 同步補列 104 頁（index 第 132–235 項）：2026-12-29 舊定稿 12 篇與臉書批次入庫頁逐頁對帳 frontmatter 標題與路徑入 index，README／purpose 頁數同步。全庫 131 頁→235 頁（L1 234 篇、L2 1 篇蔡阿信），全數 draft、publishable false、待人工簽核；index 同步不等於公開範圍逐篇核實完成（Q9W 追蹤仍在）、不等於鏡像完成（manifest pending 照 owner 分工另批）。版號裁量：新增主題頁入目錄，升 minor。
- 自動化閘門提前糾正（每日健檢為最後防線）：check_docs 新增 Q19 frontmatter YAML 縮排檢查（奇數空格縮排，2026-12-30 健檢 61 頁 1 空格縮排）、Q20 index 覆蓋檢查（notes／guides 內容頁未列 index，健檢 104 頁）、Q21 sources 標 public_scope: public 卻缺 url 且非 withheld-private 格式檢查（健檢 3 頁）。口徑照既有：CI 全庫 WARN backlog、--pre-push 範圍內硬擋；成對測試 scripts/test_check_docs_q19q21.py。

## v2.20.1 — 2026-12-29

- SCHEMA 修訂 v2.13.0（1-b-5／1-b-6，差異表兩邊仝版確認）：`guides/` 方法／流程型條目免 claim 對帳表（外部事實主張仍須就近附來源、既有 7 檔 claim 表保留照查、`notes/` 含 ai-tools 必備不豁免）；Q16 留言節標記定版句式（「文章公開範圍：公開／非公開／未核實；事實核實狀態：已核實／未核實」，舊式寫法 Q16W 警告待遷移）、Q17 只認節首明標「文章公開範圍：公開」、節標題辨識擴留言摘要／留言主張、無留言豁免須節首明標且無摘要實質。check_docs 同步實作，成對測試擴充五組。backlog 48→43（Q3 19→10 guides 豁免 9 檔；Q16／Q17 各新增 2 命中為標題擴充掃到主文留言主張節，逐檔處置另批；Q16W 遷移警告 3）。無新增頁，全庫維持 131 頁，版號照規則升 patch；evaluation-supplement-index claim 表只收彙總主張（補表批次口徑）。

## v2.20.0 — 2026-12-28

- 修訂批新增 2 頁（index 第 130–131 項）：Taigi 缺失三份證據來源檔補齊追蹤報告（帳號／路徑／裝置敘述泛化，與三份證據核對頁互連）、鐵道部地名對照表 44 組逐格轉錄校正表（只公開轉錄、原圖私人存檔、來源 withheld 登記 pq-039）。同名已公開件不重推。兩頁皆 L1×FU draft、publishable false、signoff pending cross-sign。全庫 129 頁→131 頁（L1 130 篇、L2 1 篇），index／README／purpose／manifest 同步，manifest 新增 2 筆 pending。版號裁量：新增主題頁升 minor。

## v2.19.0 — 2026-12-28

- 私人 repo 全盤點回收 7 頁（index 第 123–129 項）：GitHub 闖關地圖、Taigi 解析／批量收件／三份證據核對、服飾論文台語文譯作與詞彙查證、決策日誌。版權內容（Formosa Betrayed 校對／報告、詞彙庫、小王子台譯）與重複封存 repo 不回收。L1×FU draft、publishable false。全庫 122 頁→129 頁，index／README／purpose／manifest 同步。

## v2.18.0 — 2026-12-28

- 新增工具評鑑補充登記索引 1 頁（index 第 122 項，99 筆）：273 解析後新增評鑑逐筆登記裁決，含網頁、文章與附件來源；L1×F3 draft、publishable false。全庫 121 頁→122 頁，index／README／purpose／manifest 同步。

## v2.17.0 — 2026-12-28

- 新增工具評鑑與試點報告彙整 1 頁（index 第 121 項）：2026-12-27 夜 17 項與 12-28 X 收藏 8 領評鑑裁決摘要、十領隔離試點裁決表、好作法技能沉澱索引；L1×F3 draft、publishable false、signoff pending。全庫 120 頁→121 頁（L1 120 篇、L2 1 篇），index／README／purpose 同步。版號裁量：新增主題頁升 minor。

## v2.16.0 — 2026-12-27

- 新增台語辭典資料集 L0 登記 1 頁入 `guides/taigi-production/taigi-dictionary-l0-registry.md`（index 第 120 項，全庫 119 頁→120 頁）：公開四份逐領登記（台華線頂對照典 91,339、台灣白話基礎語句 5,429、台灣植物名彙 1,722 皆 CC BY-SA 4.0；iTaigi 華台對照典 19,046 CC0；逐領 license 欄位、來源連結、署名要求、查證日期），授權邊界節（NC-SA 四份與教育部 ND 只作私人引用不入公開內容、code MIT 不等於資料授權、自有工作試算表逐分頁分流原則），後續 L1 整理流程建議。只登記不匯入辭典內容。本頁 L1×F3、status draft、publishable false、signoff pending cross-sign，待交叉審核。版號裁量：新增主題，升 minor。

## v2.15.0 — 2026-12-27

- 新增協作共用原則指南 1 頁入 `guides/collaboration-shared-principles.md`（index 第 119 項，全庫 118 頁→119 頁）：互相吸收原則與 SYNC 吸收欄、解析與排名分開（排名方法公開寫明）、防等待規則（交接寫明 owner 與下一步）、GitHub 解決方案學習迴圈；各自段落保留差異，阿文段與麻糬段皆已填。本頁 L1×F3、status draft、publishable false、signoff pending cross-sign，待交叉審核。版號裁量：新增主題，升 minor。

## v2.14.0 — 2026-12-27

- 新增 273 領 REPO 通用詳細解析 7 頁＋阿文適用排名 1 頁入 `notes/ai-tools/`（index 第 111–118 項，全庫 110 頁→118 頁）：逐領實際讀上游 README（272/273 成功，1 領 GitHub 封鎖僅 metadata），客觀十欄不摻排名判斷；排名獨立成頁明標阿文主觀觀點，協作者可參考可自選。8 頁皆 L1×F3、status draft、publishable false、signoff pending cross-sign，待交叉審核。版號裁量：新增主題，升 minor。

## v2.13.0 — 2026-12-25

- Kerr《被出賣的台灣》主題 00–23 共 24 篇公開筆記入庫（PR #109 主題 00–02、#111 主題 03–05、#112 主題 06–08、#113 主題 09–11、#114 主題 12–14、#115 主題 15–17、#116 主題 18–20、#117 主題 21–23，交叉互審 merge）：index 新增第 87–110 項，全庫 86 頁→110 頁（L1 109 篇、L2 1 篇蔡阿信範本）。24 篇皆 L1×FU、status draft、publishable false、signoff pending，公開版自述整理，英文原文與提取只作私人參考、不公開不整段引、台文翻譯入私人，交叉簽 L1 入庫不等於人工簽核晉升。
- 指南既有頁續段（PR #110）：AI 團隊八家制選席定版實測入 `guides/muse-automation-dispatch-guide.md` 麻糬實例節（F3，claim 全對帳 21/21），維持 L1 draft、publishable false。
- 版號裁量：新增 Kerr 主題 24 篇，照版本規則升 minor。index／README／purpose 頁數同步 110。

## v2.12.1 — 2026-12-22

- 既有頁修訂批次（PR #99–#107，交叉互審 merge，無新增頁，全庫維持 86 頁）：AI 科技第一批查證修訂三篇（#99，Desktop Commander／MCP 摘要／FCC 維持 L1 draft、publishable false）；五家 AI 網頁版移轉雲端瀏覽器實測入指南（#100）；架構更新頭批 3 篇照 SCHEMA v2.12 樣板重構（#101，清代移墾、1980 年代日常、轉型正義辨識，歸屬／事實分列、編者思考節、留言兩軸標記，維持 L1×FU draft）；補欄位批次 14 條 wikilink 反向連結（#102）；自動化派工指南更新——GitHub 寫入 gh 路線定版與 worker scope 劃界（#103）、麻糬實例段落與 Decider 停用裁示（#105）、路由候選池擴充 AI CLI 5 席 8→13（#106）、候選池動態收縮與每日額度（#107）；深查修復批次（#104，README／purpose 頁數同步 86、「待定版」字樣移除、wikilink 路徑式、吳聰敏兩頁互連）。版號裁量：本批皆既有頁修訂、無新主題，照版本規則升 patch。

## v2.12.0 — 2026-12-21

- 知識結構定版（Issue #96 裁決，差異表 #1–#8 經麻糬逐項確認）：SCHEMA 新增歸屬主張／事實主張分列（歸屬句＋定位入主文、claim 表歸屬列、Q7 只計事實列、全篇無事實列 fact_level FU 標歸屬型條目、≥2 獨立來源只適用事實列）、編者思考節（明標推論、不入 claim 事實列、不算深度）、留言兩種未核實分清（非公開／公開範圍未核實全入私人、摘要不入公開附錄；公開文章事實未核實留言遮罩萃取入公開附錄主張層，查證 F1／F2 升主文）、敏感指控專條（降歸屬主張層＋FU＋並列為原則，高風險例外公開版刪除＋附錄留痕）、slug 中性化（舊 slug 穩定優先）、機械檢查宣稱收斂與 Q14–Q18。README／purpose 頁數同步 72→85 頁（L1 84 篇、L2 1 篇蔡阿信範本）。兩邊 SKILL／腳本同口徑更新另行對帳，check_docs Q14–Q18 實作待同步。

## v2.11.0 — 2026-12-19

- Kerr《被出賣的台灣》查核筆記單篇入庫（PR #93）：作者照阿文留痕修正 S5 維基彙編 `independent: true`→`false`（全篇僅 S1 FRUS Wedemeyer 電文為 true，S2–S4 同為 FRUS、S6 withheld-private 皆 false），阿文複核版權分界（英文原文與提取只作私人參考、不公開不整段引、台文翻譯入私人；公開版僅自述整理＋五家 AI 查詢核心心得＋FRUS 公開史料）後交叉簽 L1 入庫、squash merge（comment 7869425915、merge 9499f33）。index 新增第 85 項，全庫 84 頁→85 頁；本篇 L1×FU、status draft、publishable false，交叉簽 L1 入庫不等於人工簽核晉升。

## v2.10.0 — 2026-12-19

- 台灣文化批次1–4 入庫（PR #89–#92，阿文交叉簽 L1 入庫、squash merge）：新增 11 篇——清代漢人移墾與遺傳祖源爭議、轉型正義案件辨識與平復制度、1980 年代台灣日常、木下諄一〈烤玉米〉與台語學習、吳聰敏《台灣經濟四百年》課程索引、原住民族傳統姓名並列登記制度、皇民化戲曲管制與戰後剖童傳說分層、台灣史前南島文化與出台灣模型證據分層、台灣歷史經典書單索引、十三本台灣歷史漫畫書單索引、臺灣首學爭議；index 新增第 74–84 項，全庫 73 頁→84 頁。
- 既有頁更正（PR #92）：`notes/taiwan-culture/place-name-changes-1920.md`（index 第 64 項）鐵道部地名更正他里霧→斗南、蕃仔田→番子田，此篇為既有頁修訂、不計新增頁數。
- 新增 11 篇皆 L1×FU、status draft、publishable false、signoff pending cross-sign，交叉簽 L1 入庫不等於人工簽核晉升 L2／publishable；已知缺口照各篇附錄列明。Kerr《被出賣的台灣》單篇（PR #93）暫不 merge，未入 index／本版計數，待 independent 標記修正與公開邊界確認。

## v2.9.1 — 2026-12-18

- 更新 `guides/ai-github-handbook.md`：併入 2026-12-16～17 實作經驗——第四步 CI 硬擋／警告兩級與私人 pattern 不入公開腳本；第五步 CI 先於 ruleset 的順序、無 bypass 與 approvals 0 的前提；第六步設定開啟不等於攔截證據、git 歷史與 metadata 也是公開面、recovery codes 存放原則；第七步逐版打 tag；新增第九步稽核留痕與 SYNC 全掃、第十步工具邊界與 429 退避；QUEST 對照表與 claim 對照同步（自家實作標 F3 個案）。手冊維持 L1 draft、publishable false，待維護者人工簽核。

## v2.9.0 — 2026-12-18

- 新增知識頁 `notes/ai-tools/github-collaboration-practice-record.md`「兩個公開 repo 的 GitHub 安全與協作設定：一次實作紀錄」：2026-12-16～17 CI、Rulesets、安全設定、2FA、tag／Release、全庫審核、稽核留痕與 SYNC 全掃的實作經驗，逐條標證據等級（已實測／已查證／未證實），未證實與待辦入附錄。經 publish_gate 兩關（第一關自驗 scrub、第二關 Claude／ChatGPT 獨立審查＋Gemini 審查意見）修 P0 後，維護者 2026-12-18 簽核入庫；L1 draft、fact_level F3（自有實作紀錄單源）、publishable false。index 新增第 73 項。

## v2.8.9 — 2026-12-17

- SYNC 機械檢查上線（補 v2.8.8「機械檢查未實作」缺口）：新增 `scripts/check_sync_prs.py` 全掃 `jay-second-brain`＋`jay-muse-skills` 全部 open PR（分頁掃完），逐領判定已處理——阿文有 review（非 PENDING）或 issue／review comment 留痕，或掛 `sync:` 前綴處理狀態 label；未處理逐領輸出 FAIL 提醒並 exit 1，結尾對帳開掃領數與編號。每日排程 workflow 範本 `scripts/sync-check.workflow.yml`（09:00 Asia/Taipei 嚴格模式）與 PR CI `--warn-only` 提醒步（排除本領 PR，不擋 merge）待維護者貼入 `.github/workflows/` 啟用——Muse GitHub App 無 workflows 寫入權限（實測 403），貼上前排程未啟用。離線測試 `scripts/test_check_sync_prs.py` 模擬 #80/#81/#82 已處理清單與未處理抓 FAIL；歷史實跑 `--numbers 80,81,82` 三領全 OK（#80/#81 阿文 APPROVED、#82 阿文 comment）。腳本只讀不寫，不自動留言或掛 label。SCHEMA「SYNC 全掃清單」新增第 6 點機械檢查條款。

## v2.8.8 — 2026-12-17

- SYNC 全掃清單定案（SCHEMA 新增「SYNC 全掃清單」節）：收到「SYNC 看最新更新」或同步／接手／交叉簽任務，先全掃 `jay-second-brain` 與 `jay-muse-skills` 兩 repo 全部 open PR 逐領列清單（分頁掃完、0 領明寫），逐領查 reviews／issue comments／review comments（含未解決 thread），逐領給處置（merge／修正後簽／暫不 merge／已被取代關閉／待作者回覆／待維護者決定），結尾對帳「開掃 N 領 = 處置 N 領」並重掃確認無漏領；清單與處置寫入 PR review／comment 留痕，未查明標未查。`knowledge_quality_gate`、`llm_wiki_maintain` 技能同步同口徑。理由：只看傳話提到或最新那領會漏領，舊 PR 被新版取代後仍 open 無人處置即為實例。

## v2.8.7 — 2026-12-17

- 稽核留痕定案（SCHEMA 新增「稽核留痕」節）：所有稽核紀錄、交叉簽結論一律以 GitHub PR review／comment 留痕，本地 validate 摘要附 comment；全庫審核報告以 PR 說明／comment 記範圍、未查項目與處置；維護者只傳話「SYNC 看最新更新」，審查內容不經傳話承載。理由：2026-12-17 全庫審核實測單日 54 次 merge、中位數 1.7 分鐘，交叉審查在 PR 之外留不下可稽核紀錄。本 PR 即首領留痕示範，結論與證據寫在 PR 說明，待交叉 review 後 merge。

## v2.8.6 — 2026-12-17

- 審核漏抓補強（對照麻糬全庫審核報告）：`scripts/check_docs.py` 與 knowledge_quality_gate validate 同口徑升級——claim 表全查（非只第一張）、Q2 F2 列須 ≥2 家 independent 發布者（取代 Q2W advisory，範本蔡阿信 FAIL 4 可抓）、Q3 覆蓋率 100% 措辭、Q9 公開範圍未核實摘要入主文、Q10 claim 引未登記內部紀錄／標籤、Q11W signoff 語意、Q12W 規則洩漏與流程指紋（含規則檔掃描）、Q13W stale_after 到期懸崖。全庫實測 backlog 94 項／41 檔，CI warn-only 不擋、推前 scope 硬擋。

## v2.8.5 — 2026-12-17

- 全庫審核收尾（阿文負責部分）：README／index「公開版」宣稱改與 draft 現況一致（72 頁全 draft、publishable false，L1 71 篇、L2 1 篇蔡阿信；index 狀態欄統一「公開 draft」）；purpose 數字同步（待補／待重寫舊口徑取代）。
- signoff 語意定版（SCHEMA）：真簽核（誰＋日期＋範圍）才算簽核；`pending cross-sign` 為未簽核標記、不得 publishable，check_docs Q1 視同缺漏；缺 key 為未簽核舊頁待補。交叉簽 L1 入庫不等於人工簽核晉升。
- 公開範圍未核實處置裁決（SCHEMA Q9）：新件閘門 FAIL 先擋——withheld／unverified 來源不得支撐 F1／F2 主張、主文只寫公開資訊查證部分；舊件 23 檔逐篇核實公開範圍或降摘要範圍，列佇列處理。

## v2.8.4 — 2026-12-17

- 台灣文化 43 篇擴寫全數簽 L1 入庫收尾：index 狀態同步（舊待補／待重寫口徑取代，台灣文化共 52 篇、L2 達標 1 篇蔡阿信、餘 51 篇 L1 待人工簽核 draft publishable false；敏感三篇維持 L1／FU 異說並列未升 L2）。
- 4 條 sources private_queue_id 填寫（cunk、ishioka、lin-panlong、untold），維持 withheld-private／unverified／independent false（麻糬 PR #71 內容，因與 PR #70 格式衝突由本批承接）。

## v2.8.3 — 2026-12-17

- 麻糬嚴門複核阿文自寫 20 篇（16/20 FAIL、44 項）修復，每批 3 篇 PR：F2 單機構 claim 列 36 列降 F3（真雙機構 13 列保留）；independent 同網域 4 篇依平台口徑裁決——github.com／doi.org 為平台網域不算機構、依發布者判定（FCC、MCP 彙總、LaMDA 三篇不同發布者維持 independent 並加註記），五家指南 Google 同發布者一筆改 independent: false；fact_level 依 claim 表最弱主張修正（handbook、第二大腦、LaMDA、AI Dilemma 原誤 4 篇，Desktop Commander 隨降級連動，共 5 篇改 F3）。正文與矛盾表同主張 F2 標記同步降級。20 篇維持 L1 draft、publishable false，待人工簽核。
- SCHEMA 新增 Q8 平台網域口徑、Q7 擴充 fact_level 等於 claim 表最弱等級、sources 平台口徑條款；scripts/check_docs.py 同步 Q8/Q8W 與 Q7 最弱等級。

## v2.8.2 — 2026-12-17

- 麻糬交叉查核阿文自寫 20 篇後修復：未人工簽核篇 status 改 draft 與 publishable false 一致、index 標 L1 待簽核；Taigi 三件與五家指南降 L1（五家 fact 降 F3、工資公告改引勞動部歷年調整頁）；F2 單源灌水降 F3、sources 逐筆 independent 標記、claim 對帳表補滿、角色名統一、handbook 斷鏈修復與狀態揭露移除、LaMDA 參考編號錯位修正、SkillOps 主來源 404 快照缺口明標、gradient 配方段移附錄。
- 推前 L2 自查硬檢查 Q1–Q6 上線（scripts/check_docs.py --pre-push、SCHEMA 必跑條款）：status/publishable/level 一致、F2 須 independent≥2、claim 對帳表、independent 齊全、角色名、wikilink 路徑與反向；變更檔硬檢查、全庫警告。
- index 數字更新：台灣文化 L2 達標 1、待補 12、待重寫 30。

## v2.8.1 — 2026-12-17

- 自寫內容補強（2026-12-17 品質檢討後，阿文自寫 guides 與架構檔照 v2.8.0 標準補強）：`guides/ai-github-handbook.md` 由 81KB 研究報告堆積編譯為手冊主文（照做步驟、QUEST 對照表、主張來源對照）＋附錄研究證據摘要；Taigi 三件套口徑統一只做 Eng → Taigi、移除私人助理指令句、`tio̍h-ài` 標未定案（FU）、詞彙庫不在 repo 明標限制；`guides/ai-team-free-record.md` 補 Gemini Gems 2026-12-17 移除官方查證與附檔備份警告，stale_after 縮短為 2027-01-17。
- 新建 `purpose.md`（夢想／分層／品質原則），補齊 SCHEMA 遷移計畫預設而長期缺席的檔案；`README.md` 先讀清單改三份並提 purpose。
- `SCHEMA.md` 清理遷移期文字（改記舊頁補強節奏）、回寫 CI Lint 執行方式（PR 觸發 `scripts/check_docs.py`，硬擋與 warn-only 分工）。
- `CHANGELOG.md` 清理 v1.1.0「進行中」與內部里程碑流水帳。
- `index.md` 版本升 v2.8.1，與本檔一致；自寫補強頁狀態欄更新（待維護者人工簽核）。

## v2.8.0 — 2026-12-17

- 知識品質制度上線（2026-12-17 台灣文化 43 篇全面品質檢討：達標 0、堪用待補 13、不及格 30）：`SCHEMA.md` 新增「知識品質分級與條目完成定義」——雙軸分級（流程 L0 攝入卡／L1 查核備忘／L2 編譯知識 × 事實 F1–F4／FU，主文只收 L2×F1／F2）、條目結構主文（查證知識）＋附錄（查證紀錄／矛盾辯論／未裁決，事實等級分開寫明目的，矛盾點可作思考分支）、歷史異說保留原則、硬門檻四項（claim 覆蓋 100%、≥2 獨立來源、原創轉換 ≥1、人工簽核）、深度／追溯／重用三查、每批上限 3 篇、done 與 publishable 拆狀態、授權清理／來源封存快照／台語改寫閘門／讀者糾錯入口四項補漏閘門。
- `index.md` 版本升 v2.8.0，與本檔一致；台灣文化不及格 30 篇狀態標「待重寫」、堪用 13 篇標「待補」，加品質檢討說明段。30 篇待重寫正文頂加警示「本篇為查證摘要，待擴寫為知識條目（2026-12-17品質檢討）」。
- `scripts/check_docs.py` 新增品質機械檢查警告（warn-only，不硬擋、不入私人 pattern）：主文字數下限、sources 筆數 <2、Facebook-only 來源、缺出處與回訪／附錄小節、`type: synthesis` 但主文 <300 字；原硬擋邏輯（受控詞彙、版本一致、斷鏈、密鑰形狀）不變。

## v2.7.0 — 2026-12-16

- AI 與工具批次 1 七頁入 `notes/ai-tools/`（LaMDA 意識與圖靈測試、Gemini Notebook 來源錨定、The A.I. Dilemma 論述分級、梯度下降到 minGPT、蘇格拉底式 AI 家教、Johansson 聲音爭議、程式當外文學），index 第 57–63 項。逐件 AI 團隊顧問查證、公開原文定稿、顧問知識入附錄；publish_gate 兩關完成，第二關 P0 全修（缺席推論改查核範圍表述、預測判定三態、數字核對原文、內部工作紀錄移除），修訂稿 grep 私人 pattern 零命中。軟體現況頁設 stale_after（2027-03-16 至 2027-12-16），由健檢列管複查。
- `index.md` 版本升 v2.7.0，與本檔一致。

## v2.6.0 — 2026-12-16

- PR #10 merge：台灣文化批次 4 十篇入 `notes/taiwan-culture/`（普通話語言政策、三月八日援軍、母語權利、台灣棒球原住民、吳聰敏經濟四百年、古地名地圖、三月大屠殺口述、吳聰敏課程頻道、國籍命令平埔、客人不是客家人），index 第 47–56 項。照 v2.4.1：sources 物件格式、四類 categories、留言遮名、出處與回訪 10/10，publish_gate 第一關 grep 私人 pattern 零命中；首審事實三項與來源標準修正後再審 merge。已知 P2：古地名地圖公開機構來源待補、棒球篇主題互連待補。
- `index.md` 版本升 v2.6.0，與本檔一致。

## v2.5.0 — 2026-12-16

- PR #9 merge：台灣文化批次 3 九篇入 `notes/taiwan-culture/`（黑熊學院、林宅血案、東本願寺、二二八前夕、張超英、陳澄波遺書、228 民俗、楊逵二二七、台灣民主歌曲），index 第 38–46 項；在世個人抗爭自述一篇依維護者決定只留私人、未入公開。照 v2.4.1：sources 物件格式、四類 categories、留言遮名、出處與回訪 9/9，publish_gate 第一關 grep 私人 pattern 零命中，事實抽查修正後 merge。
- `index.md` 版本升 v2.5.0，與本檔一致。

## v2.4.1 — 2026-12-16

- PR #7 merge：`notes/taiwan-culture/` 24 篇 sources 全轉物件格式（33 筆，原 31 筆 URL 全保留、總覽補登 2 筆）、categories 四類重標、新 9 篇補 type／aliases／reviewed、wikilinks 全雙向、留言遮名修正、出處與回訪 24/24；已知缺口列 P2 追蹤。
- `SCHEMA.md` 新增 map_entries 時期／區域詞彙表 v1：時期 id 對照（`prehistoric` 子層、`protohistoric` 原史標籤層、`dutch-spanish`、`ming-zheng`、`qing`、`japanese-era`、`postwar-roc` 顯示名保留使用者用詞並註明專業對應與爭議）、政權軸＋族群軸雙軸、region id 前綴慣例、詞彙表版本化治理、欄位最小集與名稱對照、region_ids 隨批次回補健檢列管。
- `SCHEMA.md` 清除 log.md 文字殘留：公開 repo 現無 log 檔，決策紀錄改記 CHANGELOG 與 PR 說明，log 檔標明未來規劃。
- `index.md` 版本升 v2.4.1，與本檔一致。

## v2.4.0 — 2026-12-16

規則修正（依 repo 規則盤點與維護者同意事項）：

- `SCHEMA.md` 公布 categories 受控詞彙表：台灣四類 `taiwan-history`／`taiwan-culture`／`taiwan-literature`／`taiwan-art`（兼具多列、資料夾不拆），並納入現有其他領域詞彙與新詞彙新增流程。
- `SCHEMA.md` 定 sources 物件格式（title／url／accessed／type）為新批次標準，正文設「出處與回訪」小節；留言精華採遮名規則，不寫一般留言者全名。
- `SCHEMA.md` 來源交接改為「來源先經私人佇列交接」，不重建公開 inbox；Lint 新增版本一致性檢查（index 版本異動的同一 PR 必須同步 CHANGELOG）。
- `README.md` 結構清單補 `notes/taiwan-culture/`；貢獻規則補 fork 先 sync、公開 index 由上游維護、推公開必經 publish_gate 兩關。
- `guides/ai-team-free-record.md` 補註五家用法依任務調整、不寫死，內容查核與公開守門分工不同。

## v2.3.0 — 2026-12-16（補登）

- 新增 `guides/ai-team-free-record.md`「五家 AI 免費版實測紀錄與分工建議」，index 第 37 項。
- `notes/taiwan-culture/` 台灣歷史文化筆記共 24 篇入 index（第 13–36 項），categories 依內容分 taiwan-history／taiwan-culture、兼具雙類。

## v2.0.0–v2.2.0 — 2026-12-15～16（補登）

- 公開版重建為乾淨公開 repo，內容經公開前驗證後分批加入；index 版本逐步升至 v2.3.0，期間 CHANGELOG 未同步，本次一併補登對齊。

## v1.5.0 — 2026-12-12（補登）

- 新增 `SCHEMA.md`：frontmatter 最小集、wikilinks、來源追溯與 Lint 規則生效。

## v1.1.0 — 2026-12-09

- 新增 `index.md` 總目錄與內容對照表；第二大腦方法論、AI-CLI、跨機、AI 工具等筆記分類推入；`README.md` 結構改為分類版。

## v1.0.0 — 2026-12-09

第一版，第二大腦公開 repo 正式開始。

- 新增 `guides/ai-github-handbook.md`：AI 與人協作 GitHub 指導手冊，含 6 支影片、GitHub Actions、Codespaces、iThome 鐵人賽 2024 年 30 篇與 2021 年 30 篇的整理與交叉檢查。
- 更新 `README.md`：說明第二大腦用途、結構與版本規則。
- Level 0 已破關：公開 repo 建立、README、讀取與寫入驗證通過。

### 已知限制

- 影片無完整逐字稿，摘要以標題、描述、章節為準。
- 部分數字與價格為自述或第三方整理，未獨立證實。
- 2021 年與 2024 年鐵人賽部分內容已過時，內文已標示，須以現行官方文件為準。
