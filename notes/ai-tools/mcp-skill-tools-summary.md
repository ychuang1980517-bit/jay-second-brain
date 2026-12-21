---
title: MCP、Skill 與工具討論摘要 — 方法萃取（2026-12-12 快照，draft）
type: synthesis
aliases: []
categories: [ai-tools, mcp, skills]
sources:
  - url: https://github.com/wonderwhy-er/DesktopCommanderMCP
    title: Desktop Commander MCP 官方 repo
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://github.com/AllanYiin/skills/tree/main/skills/
    title: AllanYiin/skills（SkillOps 三技能原始 repo；2026-12-21 查核 404，連結失效，僅供追溯）
    type: article
    accessed: 2026-12-21
    independent: false
  - url: https://github.com/herdrdev/herdr
    title: herdr 官方 repo
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://github.com/Alishahryar1/free-claude-code
    title: free-claude-code 官方 repo
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://www.microsoft.com/en-us/research/blog/skillopt-agent-skills-as-trainable-parameters/
    title: SkillOpt — Microsoft Research 官方部落格（skill 優化方法依據；Microsoft 獨立筆計在 VS Code reference）
    type: article
    accessed: 2026-12-21
    independent: false
  - url: https://modelcontextprotocol.io/specification/latest
    title: Model Context Protocol 規格（latest，2026-11-24 更新；stateless 架構）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html
    title: OWASP MCP Security Cheat Sheet
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://agentskills.io/specification
    title: Agent Skills 規格（SKILL.md 格式與 description 觸發）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://code.visualstudio.com/docs/agents/reference/agent-skills-reference
    title: VS Code Agent Skills reference（Microsoft）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
    title: Anthropic Agent Skills 文件（安全考量；與 Agent Skills 規格同源，不另計獨立）
    type: article
    accessed: 2026-12-21
    independent: false
  - url: https://github.com/microsoft/mcp-for-beginners/blob/main/03-GettingStarted/05-stdio-server/README.md
    title: Microsoft mcp-for-beginners — stdio transport（target MCP 規格 2026-07-28；同機構不另計獨立）
    type: article
    accessed: 2026-12-21
    independent: false
  - url: https://github.com/python/cpython/blob/main/Doc/library/venv.rst
    title: CPython venv 官方文件（venv 不可搬移／複製）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://playwright.dev/dotnet/docs/browsers
    title: Playwright 官方文件 — Browsers（共用 cache 與 PLAYWRIGHT_BROWSERS_PATH；Microsoft，同機構不另計獨立）
    type: article
    accessed: 2026-12-21
    independent: false
  - url: https://github.com/Randy-C-X/allanyiin_skills
    title: Randy-C-X/allanyiin_skills（追蹤 allanyiin npm skill 的集中 repo；未核對三技能原文；追蹤／彙編型，旁證，不計獨立）
    type: article
    accessed: 2026-12-21
    independent: false
  - url: https://blog.modelcontextprotocol.io/posts/2026-07-28/
    title: MCP 官方部落格：The 2026-07-28 Specification（stateless core；roots／sampling／logging deprecated，SEP-2577；與 S6 同發布者，不另計獨立）
    type: article
    accessed: 2026-12-21
    independent: false
  - url: https://modelcontextprotocol.io/docs/draft/learn/architecture
    title: MCP 官方架構文件（statelessness 與 deprecated 替代做法；與 S6 同發布者，不另計獨立）
    type: article
    accessed: 2026-12-21
    independent: false
status: draft
stale_after: 2027-01-21
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-12
updated: 2026-12-21
reviewed:
  by: 阿文（2026-12-21 逐項現況查核，開官方文件與第二機構原文）；人工簽核待使用者
  at: 2026-12-21
  signoff: pending cross-sign（麻糬 2026-12-21 退回小修，修正後待複審；人工簽核待維護者）
---

# MCP、Skill 與工具討論摘要 — 方法萃取（2026-12-12 快照，draft）

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> **狀態說明（維持 draft）**：本頁是 2026-12-10 至 2026-12-12 討論與實測的方法萃取快照，不是工具現況清單。原頁曾列個人環境盤點（已連服務、裝置與遠端控制細節），組合起來構成私人環境地圖，2026-12-17 止血已全數移除，本版只保留通用方法。維持 draft 的理由：內容是時間點快照、工具現況變動快，且逐項主張的原始實測紀錄在私人區、公開版無法逐條對帳——方法可重用，現況結論不可引用。工具現況以各官方文件與當下實測為準。

## 背景

MCP（Model Context Protocol）讓 AI 客戶端以標準方式連接外部工具與資料：server 暴露 tools／resources／prompts，host 為每個 server 建立一個 client 與之對話，傳輸分本機 stdio 與遠端 Streamable HTTP。現行規格（2026-07-28 revision 起，2026-12-21 查核 latest 規格頁）為 stateless 架構：每領 request 自帶 protocol version 與 capabilities，不再有 protocol-level session；roots／sampling／logging 已 deprecated，新實作不應再依賴[F1：MCP 官方規格／部落格原文，見附錄拆列]。Skill 則是把可重複工作流程寫成觸發式文件（SKILL.md），讓 agent 在正確時機穩定執行[F2]。兩者一管「能連什麼」、一管「何時怎麼做」，本頁萃取的是同時經營兩者的方法；方法主張屬 F3（見附錄 claim 對帳），不作事實定論。

## 萃取知識（方法層，可重用）

### Skill 經營

- 方法只做成筆記不夠：沒有可觸發的 skill，agent 不會穩定在正確時機執行，等於白做。`description` 就是觸發器：規格要求它同時講清「做什麼」與「何時用」並含關鍵字，啟動時只載入 name／description、觸發後才載入全文[F2]。尾加 Do-not-use 排除是本地慣例，非規格要求[F3]。
- 第三方 skill 不要整包搬：官方指引要求只用可信來源、不可信來源徹底 audit 全部檔案（SKILL.md、scripts、resources）並視同安裝軟體；本地做法是輕量改寫成目標格式，本地腳本、專屬寫法、API key 方法不搬，工具對應到目標環境的真實能力[F3]。
- 上架前兩道門檻：promise 稽核查承諾有沒有兌現，security 稽核掃機密、外洩、遠端執行、隱藏字元。靜態掃描乾淨不代表絕對安全，執行行為要另外觀察[F3]。
- skill 生命週期分工（creator 建立、evolution 從失敗學、optimizer 有評分資料才決定採納或回退）源自 2026-12 快照，其原始 repo 連結已失效（2026-12-21 查核 404），公開版無原始證據可對帳，維持 F3／FU，詳見附錄。其中 optimizer 的 held-out gate 有 Microsoft Research SkillOpt 方法支持：candidate 只有在 held-out validation 嚴格勝出才採用、被拒編輯留作負回饋；其效能數字為作者自評，不在此引用。沒有配對 held-out 證據，不宣稱改進。

### 工具評估

- 已有官方連接器的平台優先用官方連接器；第三方擷取／搜尋工具的價值在官方到不了的地方（本機字幕、站內搜尋），評估時先問「官方路徑缺什麼」。
- 連接器限制不是藉口：某條路被權限擋下，就換一條真實的路；工具不行就換路，查不到就如實標示，不拿舊盤點數字冒充現況。
- 盤點方法：清點能力時區分「已連接／可連接未連接／地區受限」三態；個別帳號已連哪些服務屬私人環境資訊，不寫入公開頁——這正是本頁止血移除的內容類型。
- 本機環境先盤點再安裝：先確認既有 runtime 與執行原則限制，缺的用免管理員方式補；已裝工具不搬位——CPython 官方文件明言 venv 不可搬移或複製、搬移須重建；共用基礎（瀏覽器／語言 runtime 與快取）先檢查已裝的、不要重裝，Playwright 官方文件即以 OS cache 共用 browser binaries、可指定 shared location；位置與容量細節只記私人區[F3，子主張見附錄]。

### 遠端與擷取工具的授權原則

- 遠端控制類 MCP 連接器：接入前確認傳輸方式、授權範圍與工具清單。MCP 規格明言 tools 代表 arbitrary code execution、host 須在呼叫前取得使用者 explicit consent，且未受信 server 的 tool annotations 視為 untrusted；高風險工具在用戶端擋下不給呼叫，server 端自述的 guardrail（如目錄限制、指令封鎖）不當安全邊界——以 Desktop Commander 為例，其官方 README 明言 guardrails「不是 sandbox」，且設定類工具本身能改授權範圍，應列為高風險。檔案、終端、程序、設定層級控制是工具面，即使附預覽 UI 或 Remote 通道，也不等於遠端桌面 GUI[F3]。
- 寫入、刪除、安裝、改設定要在授權範圍內，高風險操作先列計畫等確認；長指令等結果、不要重試同一領指令。
- 擷取類工具只用於公開頁面，不用於需登入頁面或大量爬取；固定流程自動化保留截圖與動作記錄作證據，不用於登入或付款流程。
- 驗證規則：AI 網頁回答要列來源連結，開原文確認後才寫入知識庫；投票不能決定真相。

## 快照紀錄（2026-12-12，僅供追溯）

2026-12-12 快照的完成與未完事項類型已過時（F4），移至附錄追溯，不作現況引用；工具現況以各官方文件與當下實測為準。

## 出處與回訪

本頁方法主張的公開依據（逐項實測紀錄在私人區，公開版以相關條目對帳）：

- Desktop Commander 官方 repo：https://github.com/wonderwhy-er/DesktopCommanderMCP （檔案／終端／程序／設定工具面與 Remote MCP；guardrails 非 sandbox，詳見 [[notes/ai-tools/desktop-commander-mcp-gemini|Desktop Commander + MCP]]）
- SkillOps 原始 repo：https://github.com/AllanYiin/skills/tree/main/skills/ （2026-12-17 與 2026-12-21 查核均 404，連結失效；另有追蹤型 repo https://github.com/Randy-C-X/allanyiin_skills，未核對三技能原文，不作證據。缺口見 [[notes/ai-tools/skillops-suite-comparison|SkillOps 三技能對照表]]）
- herdr 官方 repo：https://github.com/herdrdev/herdr （coding agent 的 terminal runtime／multiplexer，詳見 [[notes/ai-cli/herdr-multi-agent|herdr 多 Agent 編排]]）
- FCC 官方 repo：https://github.com/Alishahryar1/free-claude-code （多 harness／多 provider 模型供給層；免費額度由各 provider 控制、變動快，不寫死數字，詳見 [[notes/ai-cli/fcc-team-integration|FCC 免費 AI-CLI 團隊整合]]）
- MCP 規格：https://modelcontextprotocol.io/specification/latest ；MCP 官方部落格 2026-07-28 規格發布：https://blog.modelcontextprotocol.io/posts/2026-07-28/ ；MCP 官方架構文件：https://modelcontextprotocol.io/docs/draft/learn/architecture ；OWASP MCP Security Cheat Sheet：https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html
- Agent Skills 規格：https://agentskills.io/specification ；VS Code Agent Skills reference：https://code.visualstudio.com/docs/agents/reference/agent-skills-reference

## 附錄：查證紀錄、矛盾與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| MCP server 暴露 tools／resources／prompts、host／client／server、stdio 與 Streamable HTTP | S6 MCP 規格、S7 OWASP | F2 |
| stateless 架構（2026-07-28 起，每 request 自帶 protocol version 與 capabilities、無 protocol-level session） | S15 MCP 官方部落格、S16 MCP 官方架構文件（同發布者，規格原文定位） | F1 |
| roots／sampling／logging deprecated（SEP-2577，新實作不應採用） | S15、S16（同發布者，規格原文定位） | F1 |
| Skill 為 SKILL.md 目錄、description 講 what＋when 並作觸發、progressive disclosure | S8 Agent Skills 規格、S9 Microsoft VS Code、S10 Anthropic（同源旁證） | F2 |
| description 尾加 Do-not-use；第三方 skill 輕量改寫；promise／security 兩道稽核 | 本頁方法萃取（S10 支持 audit 前提） | F3 |
| skill 生命週期 creator／evolution／optimizer 分工 | S2 已失效（404）；S14 僅證明追蹤 repo 存在；S5 支持 held-out gate 方法 | F3 |
| 工具評估、盤點三態、遠端授權、擷取原則、驗證規則 | 本頁方法萃取（S6／S7 支持 consent 與 least privilege 前提） | F3 |
| venv 不可搬移；Playwright browser 共用 cache | S12 CPython 官方文件；S13 Playwright 官方文件（各單一權威來源，複合列取最弱） | F3 |
| Desktop Commander／herdr／FCC 存在與官方自述定位 | S1、S3、S4 官方 repo | F3 |
| 2026-12-12 快照完成事項類型與數字 | 快照紀錄（已過時，移附錄） | F4 |
| AllanYiin 原始 repo 連結可用 | 2026-12-21 實開 404 | F4 |

### 查證與止血紀錄

- 2026-12-12：原頁建立，sources 為空、宣稱「都經過實測或開原文核對」超出公開證據可對帳範圍。
- 2026-12-17：P0 止血移除個人環境盤點（已連服務清單、私人電腦環境、遠端控制能力細節），status 改 draft；本次編譯補 sources 物件格式、明標快照日期與 draft 理由，方法層與快照層分開。
- 組合暴露教訓：單一細節無害，清單組合起來就是環境地圖；公開頁只寫方法，不寫「我連了什麼、我有什麼裝置」。

### 2026-12-21 現況查核紀錄

- MCP：原 claim 表以三個工具 repo 支撐協定主張，證據不對應，已改引 MCP 官方規格＋OWASP／Microsoft；補 stateless 現況（2026-07-28 revision 起）與 roots／sampling／logging deprecated。
- Desktop Commander：現有 Remote MCP 與 File Preview UI，原「不是遠端桌面 GUI」改寫為工具面界定；官方明言 guardrails 非 sandbox，設定類工具列高風險。設定工具授權邊界細節未開官方 SECURITY.md 原文逐字核對，列未裁決。
- herdr：定位由「編排層」更新為 coding agent terminal runtime／multiplexer。FCC：維持模型供給層定位；數量與免費額度為廠商自述，不入主文數字。
- SkillOps：原始連結 2026-12-17、2026-12-21 兩次查核均 404（F4）；追蹤型 repo 存在但未核對三技能原文，分工維持 F3，不以追蹤 repo 替代原始證據。
- 快照層：2026-12-12 完成事項類型（盤點方法、六 repo 五 skill 研究、一批 skill 上架過稽核、遠端與擷取試驗結論）與未完事項型態標 F4 移附錄追溯；方法可重用、快照不可引用。
- SkillOpt 效能數字為作者團隊自評（單一機構），無獨立複現查核，不入主文；僅引 held-out gate 方法。
- 交叉審核小修（2026-12-21 麻糬退回、阿文修正待複審）：附錄平台口徑段舊文修正（S2 AllanYiin 404 改 false），與 frontmatter 一致；S14 追蹤型 repo `independent` 改 false 旁證，獨立發布者重算為 8 家；MCP 複合列拆列，stateless 與 deprecated 子主張補登記 S15 官方部落格與 S16 官方架構文件原文定位（2026-12-21 開原文核對），S7／S11 不再支撐該兩子主張，兩子主張標 F1。維持 L1 draft、publishable false、`fact_level` F3。

### 未裁決清單（FU）

- FU：SkillOps 三技能原文待取得可公開對帳的原始來源；在此之前分工主張維持 F3。
- FU：Desktop Commander 設定工具的授權邊界待開官方 SECURITY.md 與 Remote 文件原文核對。
- FU：擷取原則的 robots／網站條款面未查；本頁僅述授權原則，不作合法性結論。
- FU：本頁升 active 條件未定：方法主張 F3 屬規範性內容，是否改寫為純方法頁並接受 F3 上限、或逐項補實證，待人工簽核時決定。

- 平台口徑（2026-12-17 裁決，2026-12-21 交叉審核小修同步）：github.com 為平台網域、不算機構；independent 依發布者判定——S1 wonderwhy-er、S3 herdrdev、S4 Alishahryar1 為不同發布者，可各自 independent: true；S2 AllanYiin 原連結 2026-12-21 查核 404，`independent: false`，僅供追溯；S14 Randy-C-X 為追蹤／彙編型 repo，未核對三技能原文，`independent: false` 旁證；S15／S16 與 S6 同為 MCP 官方發布者，不另計獨立。同一發布者多 repo 不獨立。

## 相關筆記

- [[notes/ai-tools/skillops-suite-comparison|SkillOps 三技能對照表]]
- [[notes/ai-tools/desktop-commander-mcp-gemini|Desktop Commander + MCP]]
- [[notes/second-brain/how-to-build-second-brain|如何建立個人第二大腦]]
- [[notes/ai-tools/gradient-descent-to-mingpt]]
- [[notes/ai-tools/programming-as-foreign-language]]
