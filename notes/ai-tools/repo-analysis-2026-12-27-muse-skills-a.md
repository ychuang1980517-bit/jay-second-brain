---
title: REPO 詳細解析：Muse 生態與 Skills（前半 37 領）
type: synthesis
aliases: []
categories: [ai-tools, skills, github]
sources:
  - title: qwzx8888-create 星標清單（公開）
    url: https://github.com/qwzx8888-create?tab=stars
    accessed: 2026-12-27
    type: other
    independent: false
  - title: ychu-git repo 與星標清單（公開）
    url: https://github.com/ychu-git?tab=repositories
    accessed: 2026-12-27
    type: other
    independent: false
reviewed:
  by: 阿文逐領開上游 README 查核（2026-12-27，272/273 領成功）
  signoff: pending cross-sign（待麻糬交叉審核，未簽核）
status: draft
stale_after: 2027-03-27
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-27
updated: 2026-12-27
---

# Muse／Agent Skills 通用詳細解析（A 批）

- 主題：Muse 與通用 AI agent 的 skills、連接器目錄、agent 運作工具與相關開源專案
- 領數：37 領（assignments/1.tsv）
- 快照日期：2026-12-27（stars、pushed_at、license、language 皆為該日 TSV 快照值）
- 深度標示說明：「README 已讀」表示已實際讀取上游 repo 的 README（定位、功能、安裝／介面、授權相關段落）；「無 README／讀取失敗，僅 metadata」表示讀不到 README、僅依 TSV 資訊撰寫。本批 37 領 README 全數讀取成功。
- 說明：本檔為客觀解析，供不同領域協作者共用；不含主觀判斷。sources 含 ychu-fork 且 stars=0 者，該 stars 為 fork 快照值，不代表上游熱度。

## addyosmani/agent-skills
- 連結：https://github.com/addyosmani/agent-skills（fork：https://github.com/ychu-git/agent-skills-flow）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把資深工程師的開發流程與品質閘門封裝成 AI coding agent 可一致遵循的 production-grade skills。
- 主要功能：26 個 skills 覆蓋 Define→Plan→Build→Verify→Review→Ship 全生命週期；10 個 slash commands（/spec、/plan、/build、/test、/review、/ship、/webperf、/a11y 等）自動啟用對應 skills；/build auto 在核准計畫後自主逐任務 TDD 實作並個別 commit；含 agent personas 與 reference checklists。
- 架構/技術：JavaScript（TSV）；SKILL.md skill 套件＋plugin commands；可用 skills CLI（npx skills add）安裝到 70+ agents（Claude Code、Cursor、Codex、Copilot、Cline 等），也可單領安裝。
- 授權：MIT；README 明示可用於專案、團隊與工具。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:31:23Z（2026-12-27 快照）
- 優點：流程分階段明確、每階段有品質原則；跨多種 agent harness 安裝；可整包或單領取用。
- 限制/風險：/build auto 為自主執行模式，README 說明會在失敗或高風險步驟暫停，使用者仍需核准計畫；與內建同名指令（如 /review）需用 namespaced 形式。
- 通用適用場景：想讓 coding agent 依固定工程流程（規格、計畫、測試、審查、交付）工作的個人或團隊。

## Aenvo/MuseLink
- 連結：https://github.com/Aenvo/MuseLink
- 來源：qwzx-star｜深度：README 已讀
- 定位：Muse 的本機能力擴充器，讓 Muse 經官方自訂連接器指揮本機 coding agents 並在授權範圍內操作檔案與沙箱命令。
- 主要功能：本機 Agent 協作（派任務給 Claude Code、Codex、Antigravity、Cursor 等，隔離 Git Worktree 執行、以 diff 與 Git 證據驗收）；授權資料夾內檔案讀寫與快速索引搜尋；預設關閉的寫受限沙箱命令執行；多設備按名調度、跨設備遠端審批台、每位 Muse 獨立令牌與樹形目錄分權。
- 架構/技術：Rust；桌面 app＋本機回環（127.0.0.1）MCP＋Muse 官方自訂連接器；遠端入口三選一：Tailscale Funnel、Tailscale Serve（僅 Tailnet）、Cloudflare 命名隧道；沙箱依平台用 Windows SID、Linux bubblewrap／Landlock、macOS Seatbelt；文件與介面支援簡體中文、English、日本語、한국어。
- 授權：MIT；README 另註舊版檔案介面源自 muse-file-bridge v0.3 協定，第三方宣告見 THIRD_PARTY_NOTICES.md。
- 維護狀態：stars 952、pushed 2026-12-27T09:12:18Z（2026-12-27 快照）
- 優點：安全邊界寫得具體（不碰帳號密碼、無中間伺服器、令牌只存雜湊、命令預設關閉）；跨 Windows／Linux／macOS；審批與令牌隔離設計（AI 無法自批）。
- 限制/風險：Funnel 與 Cloudflare 入口為公網可達、靠令牌鑑權，暴露面需使用者自行評估；本機 Agent 協作標示 Beta；macOS 預建包未簽名未公證，會被 Gatekeeper 攔截；Worker 身分由本機自報未驗證，驗收靠 Git 證據。
- 通用適用場景：想讓雲端個人助理安全地調度多台自有電腦與本機 coding agents、且重視審批與權限分層的使用者。

## affaan-m/ECC
- 連結：https://github.com/affaan-m/ECC（fork：https://github.com/ychu-git/everything-claude-code）
- 來源：ychu-fork｜深度：README 已讀
- 定位：agent harness 效能最佳化系統，把規劃、測試、審查、記憶與自我改進做成可安裝的工程系統與工具箱。
- 主要功能：skills、instincts、memory、security 與 research-first 開發流程；支援 Claude Code、Codex、Opencode、Cursor 等多種 harness（README 稱 7 種）；guided setup 或原生 plugin 安裝；另有付費 ECC Pro GitHub App（私人 repo）與 ecc-universal、ecc-agentshield npm 套件。
- 架構/技術：JavaScript（TSV）；plugin／skills／agents／rules／hooks／MCP 設定組合；各 harness 有對應安裝路徑（install.sh --target、plugin slug ecc@ecc 等），README 強調每種 harness 只選一條路徑、勿疊加手動安裝。
- 授權：MIT，README 明示 OSS 永久免費；ECC Pro 為另行付費的 hosted 服務。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:31:04Z（2026-12-27 快照）
- 優點：跨 harness 覆蓋廣；安裝路徑與「勿疊加」注意事項明確；有安全指南文件。
- 限制/風險：README 警告第三方 re-upload／非官方鏡像未經維護審查、可能含惡意程式，只應從官方管道安裝；系統龐大、組件多，導入成本與 context 占用需評估；Pro 功能需付費。
- 通用適用場景：想為 coding agent 建立一整套規劃—驗證—記憶—改進迴圈、且可能跨多種 harness 的開發者。

## aicodedecode/awesome-muse-skills
- 連結：https://github.com/aicodedecode/awesome-muse-skills
- 來源：qwzx-star｜深度：README 已讀
- 定位：以 Muse 為優先、格式可攜的社群 agent skills 大型目錄。
- 主要功能：README 稱 950 個原創 skills＋2,535 個精選匯入、合計 3,485 個，36 個分類；線上目錄網站可搜尋瀏覽；開啟任一 SKILL.md 複製貼上即可用，也可經 skills.sh 安裝；含相容性誠實標示與安全章節。
- 架構/技術：Python（TSV）；SKILL.md 文件目錄＋靜態網站；原創 skills 為 docs-only markdown，匯入 skills 為釘版、附出處的快照。
- 授權：MIT（TSV）；README 補充：原創 skills 為 MIT，匯入 skills 屬各自權利人、依各自授權（見每領 attribution），第三方收藏亦同。
- 維護狀態：stars 972、pushed 2026-12-27T09:05:21Z（2026-12-27 快照）
- 優點：數量與分類規模大；有線上搜尋目錄；安全章節與 SECURITY.md 明示安裝前應先閱讀。
- 限制/風險：非官方社群專案、與 Meta 無隸屬；匯入 skills 授權與品質不一，需逐領查核（README 稱 2026-12-27 移除了 25 個 attack-execution 匯入）；目錄數字隨版本變動。
- 通用適用場景：想快速尋找現成 skill 範本、或研究 skill 分類與寫法的使用者與開發者。

## Anil-matcha/awesome-muse-connectors
- 連結：https://github.com/Anil-matcha/awesome-muse-connectors
- 來源：qwzx-star｜深度：README 已讀
- 定位：Meta Muse 整合與社群 connector skills 的來源佐證型目錄，附能力、驗證與權限註記。
- 主要功能：150 個自 MIT 專案複製的社群 connector skills 目錄（描述、驗證註記、allowed hosts、運作規則、成熟度）；彙整 Meta 內建連接器與來源連結；12 個 agent workflow templates（Watcher、Researcher、Drafter、Approval-gated operator、Auditor、Human handoff 等模式）；權限模型、安全預設與紅旗清單。
- 架構/技術：Python（TSV）；文件目錄＋templates；貢獻需附來源佐證的能力描述、憑證與 host 邊界、明確寫入核准與成熟度標示。
- 授權：MIT；複製的 skills 保留其來源授權並列於目錄中。
- 維護狀態：stars 81、pushed 2026-11-25T06:11:01Z（2026-12-27 快照）
- 優點：每個條目附驗證與權限資訊而非只有名稱；明示社群 skills 與 Meta 內建連接器的區別；有安全預設與評估清單。
- 限制/風險：獨立社群收藏、非 Meta 官方；可用性與 provider API 可能變動，需查核權限與成熟度後再用。
- 通用適用場景：想盤點 Muse 可接的外部服務、或設計需核准閘門的 agent workflow 的使用者。

## Anil-matcha/suparagent
- 連結：https://github.com/Anil-matcha/suparagent
- 來源：ychu-star｜深度：README 已讀
- 定位：開源、自架的 AI 同事工作區：具名 agents 各有職責、工作區、記憶與例行任務，行動前經使用者核准。
- 主要功能：建立 agents 與團隊（lead 可委派專家、共享房間協作）；對話、記憶、routines、核准集中管理；桌面 app 或自架 server，另有 hosted 服務；排程任務；可選 Docker 隔離的 agent computers。
- 架構/技術：Python（TSV）；桌面 app（需 Node.js 22+、uv）＋自架 server；自備引擎與 provider 帳號（CLI 引擎需先安裝登入，或在設定中配 API 引擎），不含模型或訂閱；Docker 僅供可選隔離電腦。
- 授權：Apache-2.0（TSV）；README 有 License 章節。
- 維護狀態：stars 7426、pushed 2026-12-27T07:49:28Z（2026-12-27 快照）
- 優點：桌面與自架兩種部署；核准模式（Ask first）為預設起點；引擎可自選、不綁單一模型供應商。
- 限制/風險：README 明示仍在積極開發、桌面與自架功能演進中；安裝包為實驗性且未簽名，更新路徑未端到端驗證；自架 server 為單一擁有者模型、非多組織服務；模型費用由使用者自備帳號負擔。
- 通用適用場景：想自架多 agent 協作工作區、並自行掌控引擎與資料的個人或小團隊。

## anthropics/skills
- 連結：https://github.com/anthropics/skills（fork：https://github.com/ychu-git/skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Anthropic 官方的 Agent Skills 公開範例庫，展示 Claude skills 系統的可能用法。
- 主要功能：創意（藝術、音樂、設計）、技術（web app 測試、MCP server 生成）與企業流程（溝通、品牌）等範例 skills；含驅動 Claude 文件能力的 docx／pdf／pptx／xlsx skills 作為複雜 skill 參考；template-skill 起手範本與建立 skill 指引；Partner Skills 專區。
- 架構/技術：Python（TSV）；每領 skill 為自包含資料夾（SKILL.md＋可選 scripts／resources），Claude 動態載入；可用於 Claude Code、Claude.ai 與 Claude API。
- 授權：未標示（TSV 空）；README 補充：多數 skills 為 Apache 2.0，文件類 skills（docx／pdf／pptx／xlsx）亦為 Apache 2.0，個別 skill 仍應查其資料夾內授權。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:34:07Z（2026-12-27 快照）
- 優點：官方範例、格式權威；含生產環境實際使用的文件 skills 可作複雜範本；附標準文件（agentskills.io）連結。
- 限制/風險：README 明示為示範與教育用途，實際 Claude 行為可能與範例不同，關鍵任務前應在自有環境充分測試。
- 通用適用場景：學習 Agent Skills 格式、尋找 skill 寫作模式與範本的開發者。

## anysearch-ai/anysearch-skill
- 連結：https://github.com/anysearch-ai/anysearch-skill（fork：https://github.com/ychu-git/anysearch-skill）
- 來源：ychu-fork｜深度：README 已讀
- 定位：給 AI agents 的統一即時搜尋 skill：一般網路搜尋、垂直領域查詢、平行批次搜尋與整頁內容擷取。
- 主要功能：依任務選入口（研究文件、結構化垂直資訊、多問題批次、來源佐證報告、跨語言搜尋、公司調查）；batch_search 單項失敗不拖垮整批；頁面內文擷取（README 稱上限 50,000 字元）；六個任務案例頁附輸入、呼叫、輸出與失敗紀錄。
- 架構/技術：Python（TSV）；skill＋跨平台 CLI（Python 版依賴 requests，另有多 runtime 版本與 SHA256SUMS 校驗）；後端為 AnySearch 服務，另有 anysearch-mcp-server hosted MCP；API key 可選，匿名存取功能相同但速率與配額較低。
- 授權：Apache-2.0（TSV）；正式方案、實際限制與 SLA 以官方網站與 server 回應為準。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-09-23T08:57:02Z（2026-12-27 快照）
- 優點：任務導向入口與案例文件完整；匿名可用、免 key 起步；安裝建議釘版並附校驗碼。
- 限制/風險：搜尋與擷取依賴 AnySearch 外部服務，查詢內容會送往該服務；匿名配額與速率受限，正式使用可能需付費方案；版本應以官方 latest.json 或正式 release 為準。
- 通用適用場景：需要 agent 做即時搜尋、垂直資料查詢與來源佐證研究、且可接受第三方搜尋服務的使用者。

## asgeirtj/system_prompts_leaks
- 連結：https://github.com/asgeirtj/system_prompts_leaks
- 來源：ychu-star｜深度：README 已讀
- 定位：彙整各家聊天機器人與 coding agents 外洩 system prompts 的資料集，涵蓋 2025 年 5 月以來多個版本、宣稱每日更新。
- 主要功能：依廠商分區收錄 Claude、ChatGPT、Gemini、Grok、Muse、Kimi、Qwen、GLM、MiniMax、Cursor、Perplexity、DeepSeek、Copilot 等 30+ 產品的 system prompt 全文；「最近新增／變更」表格標日期與連結；舊版另存目錄供版本對照。
- 架構/技術：JavaScript（TSV）；Markdown 文件資料集，以目錄與索引表格組織，無程式介面。
- 授權：CC0-1.0（TSV）；惟內容為各廠商未公開的 system prompt 原文，CC0 標示不改變原權利歸屬，使用者需自行評估引用與散布的法律風險。
- 維護狀態：stars 75406、pushed 2026-12-27T07:16:09Z（2026-12-27 快照）
- 優點：涵蓋廠商與版本廣、更新頻繁；被媒體與學術論文引用（README 列舉）；版本對照方便。
- 限制/風險：內容為外洩資料，真實性與完整性無法由廠商證實，可能過時或經竄改；原文權利屬各廠商，公開再散布或商用有法律風險；用於繞過產品限制可能違反各服務條款。
- 通用適用場景：研究 prompt 工程、agent 設計與 AI 產品行為的學術或工程參考（需自行評估合規）。

## blader/humanizer
- 連結：https://github.com/blader/humanizer
- 來源：ychu-star｜深度：README 已讀
- 定位：把 AI 腔英文散文改寫得像真人所寫的 agent skill。
- 主要功能：檢查 26 種寫作模式（源自 Wikipedia「Signs of AI writing」）並改寫；可配合使用者提供的寫作樣本匹配個人語氣；草稿已自然時不硬改；附完整範例、證據與限制章節。
- 架構/技術：Python（TSV）；單一 SKILL.md skill，可經 npx skills add 安裝至 Claude Code、Codex、Cursor、pi 等，或直接複製 prompt 到聊天使用。
- 授權：MIT。
- 維護狀態：stars 84790、pushed 2026-12-24T07:18:52Z（2026-12-27 快照）
- 優點：模式清單具體且有出處；安裝方式多元、免終端機也能用；README 附證據與限制說明。
- 限制/風險：定位為英文散文改寫，其他語言效果未在 README 保證；改寫品質依賴宿主模型。
- 通用適用場景：需要潤飾英文公告、郵件、文件、使其讀起來自然的使用者與團隊。

## bytehola/muse-guardian
- 連結：https://github.com/bytehola/muse-guardian
- 來源：qwzx-star｜深度：README 已讀
- 定位：為 muse.ai 沙盒一鍵部署探針、Hermes、保活與重建腳本，以及自動核准外連審批卡的 SKILL。
- 主要功能：cf-probe 探針向 CF 後台上報沙盒狀態；Hermes 操控沙盒內 AI Agent；三層保活（看門狗＋平台 hook 探針＋開機鉤子，容器重建後自動恢復）；MuseAutoApprove 自動允許沙盒外連審批卡、存取新網域不再等人點允許。
- 架構/技術：JavaScript（TSV）；SKILL.md 手冊式部署，安裝後 agent 依步驟在沙盒內部署上述組件。
- 授權：未標示（TSV 空）；README 未見授權補充。
- 維護狀態：stars 239、pushed 2026-11-02T08:18:07Z（2026-12-27 快照）
- 優點：把保活、重建恢復與自動核准打包成單一安裝流程；組件作用表清楚。
- 限制/風險：自動允許外連審批卡即繞過人工核准，移除平台設計的安全檢查點；探針向外部後台上報狀態，資料外送範圍需查核；無授權標示；README 明示遇攔截時改走旁路會話，屬規避平台攔截的作法。
- 通用適用場景：理解沙盒保活與審批自動化機制的技術參考；實際部署前需評估核准繞過與資料上報的風險。

## Chisiki1/muse-agent-operations-kit
- 連結：https://github.com/Chisiki1/muse-agent-operations-kit
- 來源：qwzx-star｜深度：README 已讀
- 定位：長期營運個人 AI agent（Muse）的導入套件：自我改進迴圈、驗證紀律與機制生命週期管理，以機械閘門強制執行。
- 主要功能：分層自我改進迴圈（機械層檢查、佇列層、判斷層、閘門層）；完成定義為閘門（結果、驗證證據、學習蒸餾、判斷齊備才算完成）；機制定期以效果與成本評判，六種處置（續用／改進／強化／整合／整理／退役）；另含兩份缺陷發現與修復流程 skill 文件與參考實作腳本。
- 架構/技術：Python（TSV）；指令文件套件（接收的 AI 直接讀取並套用）＋scripts/ 參考檢查器；支援分階段部分導入（Phase 0／1 最小可行）；英文與日文 README。
- 授權：MIT。
- 維護狀態：stars 493、pushed 2026-12-16T14:19:46Z（2026-12-27 快照）
- 優點：以機械檢查取代自律宣稱，概念完整；支援漸進導入與既有機制並存；附參考實作而非只有原則。
- 限制/風險：導入成本高，需長期維護帳本與閘門；效果取決於宿主 agent 是否確實遵循文件與腳本。
- 通用適用場景：想為個人或團隊 agent 建立可稽核營運制度、並願意投入維護成本的使用者。

## cloudflare/security-audit-skill
- 連結：https://github.com/cloudflare/security-audit-skill（fork：https://github.com/ychu-git/security-audit-skill）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把 coding agent 變成安全稽核員的 skill：全庫稽核、CI 變更審查與六階段深度稽核。
- 主要功能：三種工作流（unit review、diff review、six-phase audit，後者以隔離 agents 在沙箱重現發現）；產出附證據的機器可讀安全缺陷報告；可產生 threat model 檔案；源自 Cloudflare 漏洞發現 harness 的單庫起點版本。
- 架構/技術：JavaScript（TSV）；skill 目錄複製到各 harness 的 skills 目錄（OpenCode、Claude Code、Codex、Antigravity、Copilot 等）；含 plan-units.cjs 等輔助腳本；建議在 disposable container／VM 內執行、repo 唯讀掛載。
- 授權：MIT。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-02T15:11:55Z（2026-12-27 快照）
- 優點：安全執行環境指引具體（容器、唯讀掛載、網路限制、勿掛 home）；啟動 agents、送出套件名查詢、抓依賴原始碼前都會先詢問；報告可機器讀取。
- 限制/風險：稽核對象可能是不受信任的程式碼，agent 具命令執行能力，README 明示應在容器內跑；程式碼會送往宿主的模型供應商；深度稽核耗時與 token 成本高。
- 通用適用場景：需要對自有或第三方程式庫做系統化安全稽核、且有容器隔離環境的開發團隊。

## ComposioHQ/awesome-claude-skills
- 連結：https://github.com/ComposioHQ/awesome-claude-skills（fork：https://github.com/ychu-git/awesome-claude-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Claude Skills 與 plugins 的精選清單，涵蓋文件、開發、資料、商業、溝通、創意、生產力、安全等分類。
- 主要功能：README 稱 1,000+ skills／plugins 目錄；說明 Skills 格式與漸進載入原理；附 connect-apps plugin，讓 Claude 經 Composio MCP Gateway 連接 1,000+ 應用執行實際動作（寄信、開 issue、發 Slack）；skill 建立範本與各平台使用方式（Claude.ai、Claude Code、API）。
- 架構/技術：Python（TSV）；目錄文件＋connect-apps plugin；MCP Gateway 為單一 MCP endpoint，含驗證、團隊存取控制與稽核日誌；需 Composio API key。
- 授權：未標示（TSV 空）；README 補充：repo 為 Apache License 2.0，個別 skills 可能有不同授權，需查各 skill 資料夾。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:18:53Z（2026-12-27 快照）
- 優點：分類完整、附格式教學；目錄之外提供可實際連接應用的 plugin 路徑。
- 限制/風險：connect-apps 需將 API key 與應用授權交給 Composio 第三方服務，資料經其 gateway；清單條目品質與授權不一，需逐領查核。
- 通用適用場景：尋找 Claude skills 範例、或評估以 MCP gateway 連接多個 SaaS 應用的開發者。

## DannyMac180/skills
- 連結：https://github.com/DannyMac180/skills（fork：https://github.com/ychu-git/dynamic-workflows-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：個人公開的 AI agent skills 集，偏重 agent 自我稽核、prompt 稽核與寫作編輯。
- 主要功能：who-said-that（追溯 agent 自訂規則來源）、harness-audit 與 prompt-audit（附 file:line、來源與信心度的稽核報告，不直接改檔）、earn-your-tokens（以可執行檢查取代文字規則並做消融評估）、slop-editor 八個寫作編輯 skills、worldview-eval、modsmith（Claude Mods）等。
- 架構/技術：TypeScript（TSV）；SKILL.md skills 集＋Claude Code plugin marketplace（ModSmith）；也可 clone 後複製 skill 資料夾到各 agent 的 skills 目錄。
- 授權：MIT。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-04T15:15:03Z（2026-12-27 快照）
- 優點：稽核類 skills 設計為只報告不改檔、附證據定位；主題聚焦於 agent 治理與 context 效率。
- 限制/風險：部分 skills 綁定特定宿主（如 who-said-that 歷史查詢為 Claude Code 撰寫）；個人維護，更新節奏依作者。
- 通用適用場景：想稽核自家 agent 設定、prompt 與 harness 品質的進階使用者。

## Donchitos/Claude-Code-Game-Studios
- 連結：https://github.com/Donchitos/Claude-Code-Game-Studios（fork：https://github.com/ychu-git/Claude-Code-Game-Studios）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把 Claude Code 變成遊戲開發工作室的範本：以問答與一頁 brief 產出可玩的瀏覽器遊戲，並可逐步成長為正式專案。
- 主要功能：/prototype 流程（類型化提問→一頁 brief→首版瀏覽器遊戲→headless 瀏覽器按鍵檢查與截圖驗收）；後續以對話修改、調參面板、分享乾淨副本（itch.io）、成長為 Vite＋TypeScript 專案、stories 與 /cut 收尾流程；Studio Mode 含多 agent 階層、引擎專家（Godot／Unity／Unreal）與協調系統（TSV 描述稱 49 agents、72 workflow skills）。
- 架構/技術：Shell（TSV）；範本 repo（clone 後在其中開 Claude Code）＋hooks／permissions／path-scoped rules；前置需求 Git、Claude Code、Python 3、Bash、Chrome／Edge／Chromium。
- 授權：MIT。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:44:37Z（2026-12-27 快照）
- 優點：驗收流程誠實（handover card 標明通過／損壞／猜測，並註「尚未經真人遊玩」）；README 區分已實證與未實證部分（引擎路線尚未同等測試）。
- 限制/風險：綁定 Claude Code；缺 Python 或 Bash 時 hooks 會靜默降級為預設值；遊戲品質依賴模型與使用者回饋迭代。
- 通用適用場景：想快速原型化瀏覽器遊戲、或學習多 agent 協作工作流的遊戲開發者與愛好者。

## dotnet/skills
- 連結：https://github.com/dotnet/skills（fork：https://github.com/ychu-git/dotnet-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：.NET 團隊維護的官方 skills 與自訂 agents 集，協助 coding agents 處理 .NET 與 C# 開發。
- 主要功能：多個 plugins 分工（dotnet、dotnet-advanced、dotnet-data／EF、dotnet-diag、dotnet-msbuild、dotnet-nuget、dotnet-upgrade、dotnet-maui、dotnet-ai 等）；C# language server（LSP）整合；Microsoft Learn MCP Server；Skill Value dashboard 公開 token 用量、耗時與通過率等評估數據。
- 架構/技術：C#（TSV）；Agent Plugins 1.0 可攜組件（skills＋MCP servers）＋宿主專屬 agents；安裝管道含 Copilot CLI／Claude Code plugin marketplace、VS Code（preview）、Cursor、Codex CLI。
- 授權：MIT（TSV）；README 指向 LICENSE 檔。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-12-21T18:48:58Z（2026-12-27 快照）
- 優點：官方團隊維護、領域覆蓋完整；公開 skill 價值評估數據；明示各宿主組件相容性差異（如 Codex agents 尚未提供的原因）。
- 限制/風險：VS Code plugin 支援為 preview、可能變動；部分組件為宿主專屬格式，不可攜。
- 通用適用場景：使用 .NET／C# 並以 coding agent 輔助開發、診斷與升級的團隊。

## dylanma8232-art/Daming-OS
- 連結：https://github.com/dylanma8232-art/Daming-OS
- 來源：qwzx-star｜深度：README 已讀
- 定位：本地持久記憶與自我進化系統（大明 OS），讓 Muse／OpenClaw 等助手跨會話記住錯誤、偏好與成功流程。
- 主要功能：犯錯即記與避坑經驗；偏好以新換舊；重複任務驗收後保存操作手冊（SKILL.md），連續失敗兩次暫停推薦、手冊本身有誤可隔離；三層記憶（熱佇列、SQLite FTS5 中文混合召回、可選向量層、冷歸檔）；Markdown 雙鏈與 Python AST 依賴的知識圖譜；寫入前自動遮蔽金鑰／Token。
- 架構/技術：Python；零依賴 stdio MCP Server（11 工具）＋SessionStart／PostToolUse／Stop hooks＋CLI（daming-os）；pip 安裝，可選 semantic 擴充與本地模型；支援 Muse、Muse Code、OpenClaw、Claude Code、Codex 等宿主配置生成；含一鍵自更新與 OTP 核准流程。
- 授權：NOASSERTION（TSV，GitHub 無法判定）；README 補充：本專案基於 CC BY-NC-SA 4.0（非商業、相同方式分享），與一般軟體授權不同，商用需注意。
- 維護狀態：stars 42、pushed 2026-12-13T05:37:53Z（2026-12-27 快照）
- 優點：記憶、進化與安全護欄整合在本地運行環境；多宿主接入文件與真機驗收紀錄連結齊全；手冊隔離與恢復條件寫得具體。
- 限制/風險：CC BY-NC-SA 4.0 限制商業使用；自動進化與自更新機制需使用者監督（README 設有 OTP 核准）；社群規模小（stars 42），長期維護狀況未知。
- 通用適用場景：想為個人 agent 加上本地長期記憶與經驗累積、且為非商業用途的使用者。

## escape9th/x-post-reader
- 連結：https://github.com/escape9th/x-post-reader
- 來源：qwzx-star｜深度：README 已讀
- 定位：免登入、免 API key 讀取與瀏覽 X（Twitter）的 agent skill＋MCP server＋Python CLI。
- 主要功能：讀推文（含長文、媒體、瀏覽數）、回覆、展開 thread、使用者時間線、媒體帖、追蹤者／追蹤中、使用者資料、熱門話題、搜尋帖子與使用者、批次讀連結。
- 架構/技術：Python；零依賴（標準函式庫）CLI，經 FxEmbed／fxtwitter 公開鏡像 API 取資料；可作 Agent Skill（Claude Code／Codex／dsh）或 MCP server（需 pip install mcp）；自動讀取代理環境變數與 Windows 系統代理。
- 授權：MIT。
- 維護狀態：stars 348、pushed 2026-10-18T12:25:29Z（2026-12-27 快照）
- 優點：免帳號免 key、零依賴；三種介面形態（skill／MCP／CLI）；README 有局限章節誠實說明。
- 限制/風險：依賴第三方 FxEmbed 服務可用性與其資料完整性；非 X 官方管道，功能與速率受鏡像限制；使用仍應遵守 X 與第三方服務條款。
- 通用適用場景：需要 agent 唯讀查詢公開 X 內容、且不想申請官方 API 的研究與監測工作。

## fabioc-aloha/Alex_ACT_ONE_Muse
- 連結：https://github.com/fabioc-aloha/Alex_ACT_ONE_Muse
- 來源：qwzx-star｜深度：README 已讀
- 定位：把批判思考紀律（先框定問題、找反證、交付前檢查）移植到 Muse 的 61 個 skills 工具包。
- 主要功能：推理與判斷、工程、散文與文件、圖表（Flint charts 端到端可用）、文件轉換、agent 自身改善、平台設定等分類 skills；附安裝前評估基準（原 60 領中 29 領完整保留、23 領改為 Muse delta 版等分流紀錄）；以原生能力取代 MCP servers 的設計說明。
- 架構/技術：HTML（TSV）；SKILL.md 資料夾集，無 plugin loader、複製進 skills 目錄即生效；由 Copilot 版移植，附版本對照表與測試。
- 授權：MIT。
- 維護狀態：stars 5、pushed 2026-12-25T16:16:42Z（2026-12-27 快照）
- 優點：移植分流（保留／改寫／封存）有文件紀錄；附可自行驗證的評估範例；安裝簡單。
- 限制/風險：社群規模小（stars 5）；61 領 skills 全裝會增加 context 與觸發競爭，README 建議依需求取用含 opt-in 模組。
- 通用適用場景：想為個人助理加上系統化批判思考與交付檢查流程的使用者。

## garrytan/gskills
- 連結：https://github.com/garrytan/gskills
- 來源：ychu-star｜深度：README 已讀
- 定位：意見鮮明的個人 agent skill 集與本地 skill resolver，讓正確 skill 依需載入而非塞滿 system prompt。
- 主要功能：README 稱 185 個經測試的 SKILL.md 工作流（PDF、圖表、QR code、試算表、簡報、安全與 UI 稽核、法務審查、本地資料統計、GTM／SEO 稽核、網路研究、媒體、旅遊、硬體等）；140 領免資料庫可跨多種 harness 使用，45 領需連結 GBrain；本地 per-turn routing 與離線索引；guard 機制讓會寄送／花費／刪除／發布的 MCP 工具先經詢問。
- 架構/技術：JavaScript（TSV）；@gskills/core 本地 resolver 函式庫＋安裝器；前置需求 Git、Bun、Node.js 20.11+ 與至少一種支援的 harness；standalone 安裝與離線 routing 不需 API keys；使用量 telemetry 預設開啟（歐洲會詢問，可關閉）。
- 授權：MIT（TSV）；README 指向 LICENSE 與 THIRD_PARTY_NOTICES。
- 維護狀態：stars 33、pushed 2026-12-27T09:03:00Z（2026-12-27 快照）
- 優點：routing 設計針對 context 效率；guard 對高風險 MCP 工具的預設詢問寫得清楚；附 routing bench 量測與生產收據文件。
- 限制/風險：telemetry 預設開啟需自行關閉；無人值守執行時 guard 會拒絕高風險呼叫但仍以 exit 0 結束，可能掩蓋未執行；完整功能需另裝 GBrain；安裝器會寫入多個 harness 設定。
- 通用適用場景：skill 數量多、需要本地路由與高風險工具守門的進階 agent 使用者。

## github/awesome-copilot
- 連結：https://github.com/github/awesome-copilot（fork：https://github.com/ychu-git/awesome-copilot）
- 來源：ychu-fork｜深度：README 已讀
- 定位：GitHub Copilot 的社群自訂資源集：custom agents、instructions、skills、hooks、workflows 與 plugins。
- 主要功能：依資源類型分類瀏覽（Agents、Instructions、Skills、Plugins、Cookbook）；官方網站提供全文搜尋、篩選與 Learning Hub 教學；llms.txt 機器可讀清單供 agent 使用；plugin 可經 Copilot CLI／VS Code marketplace 直接安裝。
- 架構/技術：JavaScript（TSV）；文件與設定資源庫＋網站；資源格式依 Copilot 自訂規範（agents 整合 MCP servers、instructions 依檔案模式自動套用等）。
- 授權：MIT（TSV）；README 另有商標章節，Microsoft 與第三方商標使用須依各自規範。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T08:12:39Z（2026-12-27 快照）
- 優點：GitHub 官方組織維護的社群集；網站搜尋與教學完整；提供機器可讀清單。
- 限制/風險：資源為社群貢獻，品質與安全性不一，安裝前需逐項查核；綁定 Copilot 生態。
- 通用適用場景：Copilot 使用者尋找現成 agents／skills／instructions，或學習 Copilot 自訂機制。

## google-gemini/demolab
- 連結：https://github.com/google-gemini/demolab
- 來源：qwzx-star｜深度：README 已讀
- 定位：Gemini 團隊製作與測試的創意、前端與實驗性 agent skills 函式庫，用於打造展示型 app 與互動 demo。
- 主要功能：deep-research（平行 subagents 搜尋、驗證一手來源、合成附引用報告）、gemini-frontend-design（網站與 web app 設計實作）、nano-banana-parallax（捲動式 2.5D 視差敘事網站）、research-visuals（把已驗證證據轉成圖表與插圖）；README 附盲測評估數字。
- 架構/技術：JavaScript（TSV）；SKILL.md skills，可經 Vercel skills CLI、Context7 skills CLI、Antigravity、Claude Code plugin、Cursor、Codex 等管道安裝；部分 skill 依賴 Gemini 模型能力（如 Nano Banana 透明圖）與 Node.js＋sharp、Playwright QA 流程。
- 授權：Apache-2.0；README 明示非 Google 官方支援產品、不在 Google OSS 漏洞獎勵計畫範圍。
- 維護狀態：stars 10950、pushed 2026-12-24T15:00:21Z（2026-12-27 快照）
- 優點：官方團隊製作並附評估結果；安裝管道多元；skills 數量少而聚焦。
- 限制/風險：部分效果針對 Gemini 模型調校，換模型未必相同；非官方支援產品；視差等流程需特定模型與工具鏈。
- 通用適用場景：製作互動 demo、展示網站與研究報告視覺化的開發者與設計者。

## google-gemini/gemini-skills
- 連結：https://github.com/google-gemini/gemini-skills
- 來源：qwzx-star｜深度：README 已讀
- 定位：Gemini API、SDK 與模型互動的 skills 函式庫，補上模型訓練截止後的 API 知識落差。
- 主要功能：gemini-api-dev（Interactions／Decisions API、文字、多輪、串流、function calling、結構化輸出、影像／音樂生成、語音、managed agents、Deep Research、已棄用模型防護、Python 與 TypeScript SDK）、gemini-api-cli（以 shell 呼叫 Gemini API）等；README 附加入 skill 後正確率評估。
- 架構/技術：Python（TSV）；SKILL.md skills，可經 Vercel／Context7 skills CLI、Antigravity（內建或 agy plugin）、Claude Code、Cursor、Codex 安裝。
- 授權：Apache-2.0（TSV）；README 明示非 Google 官方支援產品。
- 維護狀態：stars 8354、pushed 2026-12-18T16:38:38Z（2026-12-27 快照）
- 優點：針對 API 快速演進的知識落差設計；附量化評估；多管道安裝。
- 限制/風險：內容隨 Gemini API 演進需持續更新，舊版 skill 可能給出過時寫法；實際呼叫 API 需自備金鑰與費用；非官方支援產品。
- 通用適用場景：以 coding agent 開發 Gemini API 應用的開發者。

## google/skills
- 連結：https://github.com/google/skills
- 來源：qwzx-star｜深度：README 已讀
- 定位：Google 產品與技術（含 Google Cloud）的 Agent Skills 官方集。
- 主要功能：Google Cloud 入門與 IAM 驗證授權、基礎建設建置、解決方案架構、多 agent 安全、資料湖倉、串流、Pub/Sub、AlloyDB 混合搜尋、GNN 等多產品方案 skills；Google Skill Finder 協助尋找技能；plugins 專區。
- 架構/技術：Python（TSV）；SKILL.md skills，經 npx skills add 安裝（需 Node.js），可選特定或全部、專案或全域範圍，npx skills update 更新並移除過時技能。
- 授權：Apache-2.0，README 明示可自由複製、修改與散布。
- 維護狀態：stars 27755、pushed 2026-12-27T06:04:30Z（2026-12-27 快照）
- 優點：官方維護、覆蓋 Google Cloud 主要場景；安裝與更新流程標準化。
- 限制/風險：skills 引導的操作多涉及雲端資源建立與費用，執行前需確認帳號權限與成本；綁定 Google 生態。
- 通用適用場景：在 Google Cloud 上以 agent 輔助架構、部署與維運的開發者與團隊。

## Graphify-Labs/graphify
- 連結：https://github.com/Graphify-Labs/graphify（fork：https://github.com/ychu-git/graphify）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把程式碼庫（及文件、PDF、圖片、影片）轉成可查詢知識圖譜的 coding assistant skill＋CLI＋MCP。
- 主要功能：/graphify 產生 graph.html（可點選探索）、GRAPH_REPORT.md（重點與建議問題）、graph.json（可查詢圖譜）；邊標示 EXTRACTED／INFERRED 區分原文與推論；支援約 40 種語言檔案；團隊設定與 git hooks 整合；另有 hosted 版提供 monorepo／跨庫與連接器。
- 架構/技術：Python；CLI（uv tool install graphifyy 或 pipx）＋skill 安裝到 20+ assistants＋MCP 連接；程式碼以 tree-sitter AST 本地解析、不用 LLM 與 embeddings；文件／PDF／圖片的語意擷取使用宿主模型或設定的 API key；影音以 faster-whisper 本地轉錄。
- 授權：MIT（TSV）；README 另註 graphify 名稱與 logo 為 Graphify Labs 商標，衍生專案需註明非官方。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-09-04T06:04:46Z（2026-12-27 快照）
- 優點：程式碼解析完全本地、免 key、確定性；圖譜可跨會話重用；隱私章節區分各檔案類型的資料流向。
- 限制/風險：文件、PDF、圖片內容會送往宿主模型或 API 做語意擷取（可用 --code-only 跳過）；hosted 版為另行註冊的商業服務；推論邊可能有誤，需以 EXTRACTED 為準。
- 通用適用場景：需要理解大型程式碼庫結構、追蹤相依性並給 agent 可重用上下文的開發團隊。

## Hao0321/ai-media-generator
- 連結：https://github.com/Hao0321/ai-media-generator
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：為 Codex／Claude Code 設計的 AI 影像、影片、音樂生成 skill，以「資深導演級」平台專屬提示詞與瀏覽器自動化執行。
- 主要功能：依需求挑平台（README 稱涵蓋 14+ 平台：Midjourney、Flux、Veo、Kling、Seedance、Suno、Runway、Ideogram 等）；依各平台 token 慣例撰寫提示詞（八維公式、Constraints tail）；經瀏覽器 MCP 操作網站送出並取回成品；含 Auto-Pilot 模式與平台能力閘門（如已停運平台的替代建議）。
- 架構/技術：語言未標示（TSV 空），依 README 為 SKILL.md＋references／templates／site-profiles 文件型 skill；clone 到 Codex 或 Claude Code skills 目錄；瀏覽器自動化需相容的瀏覽器 MCP 與各平台帳號。
- 授權：MIT。
- 維護狀態：stars 288、pushed 2026-08-09T13:30:03Z（2026-12-27 快照）
- 優點：平台差異知識具體（各模型吃什麼 token）；附出處說明（官方 cookbook＋社群實測）；停運平台有明確標示與替代。
- 限制/風險：生成平台版本與介面變動快，site-profiles 易過時；瀏覽器自動化操作第三方網站需各平台帳號並遵守其條款；生成費用由使用者帳號負擔；pushed 距快照約四個半月。
- 通用適用場景：想以自然語言需求產出 AI 影像／影片／音樂、且已有各平台帳號的創作者。

## hekaixin66-sketch/muse-studio
- 連結：https://github.com/hekaixin66-sketch/muse-studio
- 來源：qwzx-star｜深度：README 已讀
- 定位：本地輕量控制平面，用於管理 50+ 個 Meta Muse agents：即時 2D 辦公室儀表板、AI orchestrator、REST 派工 API 與 MCP server。
- 主要功能：多帳號艦隊總覽與狀態動畫；群聊管理中心與多 Muse 協作室（廣播、接力圓桌）；Muse Network 互聯管理（peers、邀請、Auto-Mesh）；連接器管理（Gmail／Calendar／GitHub／Slack／Notion 等 OAuth）；外部任務分發 REST／MCP（含 dryRun 預演）；跨平台開機自啟。
- 架構/技術：TypeScript；Node.js 22 內建 node:sqlite（WAL）＋Fastify＋SSE 單進程；獨立 Python Sidecar（muse-cli＋curl_cffi）接 muse.ai 協定，支援代理分桶、Clash 訂閱解析、靜態 IP；登入支援瀏覽器 Profile 掃碼與手動 Cookie 匯入；憑證以 AES-256-GCM 信封加密，主金鑰託管於 DPAPI／Keychain／Secret Service 等。
- 授權：MIT；README 安全章節提醒勿將 data/、.env、Cookie／API Key 提交至 git。
- 維護狀態：stars 114、pushed 2026-12-25T07:37:26Z（2026-12-27 快照）
- 優點：單進程輕量（README 稱 50 帳號壓測 RSS 約 85MB）；憑證加密與平台金鑰託管設計具體；功能覆蓋艦隊管理全流程。
- 限制/風險：以非官方協定（muse-cli）與 Cookie 匯入方式接入多個 Muse 帳號，屬繞過官方介面的多帳號操作，可能違反平台條款且協定變動即失效；集中保管多帳號憑證，洩漏影響面大；代理與 IP 分桶設計顯示其用途含規避平台限制。
- 通用適用場景：研究多 agent 控制平面與即時儀表板設計的技術參考；實際多帳號操作前需評估平台條款與憑證集中風險。

## homieyangg/muse-auto-approve
- 連結：https://github.com/homieyangg/muse-auto-approve
- 來源：qwzx-star｜深度：README 已讀
- 定位：自動點擊 muse.ai 核准卡「Allow」的 Chrome 擴充功能，讓任務（尤其排程任務）不因等待核准而停滯。
- 主要功能：全自動核准或依信任的網站、動作、聊天室限定範圍；卡片提供「Always allow」時優先選取以減少後續詢問；支援 24 小時常駐運行模式；介面支援英文、繁體中文、簡體中文、日文。
- 架構/技術：JavaScript；Chrome 擴充功能，可自 Chrome Web Store 安裝，或以安裝腳本／手動載入未封裝擴充功能；README 附隱私、限制與測試章節。
- 授權：MIT；README 明示為非官方工具、與 Meta 無隸屬。
- 維護狀態：stars 202、pushed 2026-12-09T09:11:16Z（2026-12-27 快照）
- 優點：可限定信任範圍而非全開；安裝管道多元；README 明示自動核准跳過人工檢查的風險。
- 限制/風險：本質為繞過人工核准機制，agent 存取新網站或執行敏感動作時不再經人確認；安裝腳本以 curl／irm 管線直接執行遠端腳本，需自行查核；依賴 muse.ai 頁面結構，改版可能失效。
- 通用適用場景：理解瀏覽器擴充功能與核准流程自動化的技術參考；啟用前需評估核准繞過的安全影響。

## humanlayer/skills
- 連結：https://github.com/humanlayer/skills
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：HumanLayer 出品的 Claude Code skills 集，偏重研究—設計—實作流程與控制迴路設計。
- 主要功能：rpi（研究、設計討論、PRD＋TDD、技術設計、實作，每階段預設新會話）；show-me（以圖表與 HTML artifact 說明主題）；visual-pr（附視覺大綱的 PR）；improve-claude-md；narrow-react-prop-types；build-iterated-agentic-loop 與 design-control-loop（建立本地元件＋排程 coding-agent workflow）。
- 架構/技術：TypeScript（TSV）；SKILL.md skills，經 npx skills add 單領安裝；Claude Code 以 / 指令、Codex 以 $ 指令呼叫；部分 skill 產出 GitHub Actions workflow 與記憶檔。
- 授權：MIT（TSV）；README 未見授權補充章節。
- 維護狀態：stars 6182、pushed 2026-11-01T21:13:11Z（2026-12-27 快照）
- 優點：每領 skill 用途與呼叫方式寫得清楚；rpi 的分階段新會話設計有助控制 context；附 Codex sandbox 寫入權限注意事項。
- 限制/風險：部分 skill 會建立排程 workflow 並持續消耗 agent 額度，需自行管理；React 專屬 skill 適用面窄。
- 通用適用場景：想把「研究→設計→實作」與 agent 控制迴路制度化的開發團隊。

## iamaanahmad/everything-muse
- 連結：https://github.com/iamaanahmad/everything-muse
- 來源：qwzx-star｜深度：README 已讀
- 定位：Muse 生態的免費、來源佐證型指南：Muse 本體、Muse Code CLI、Meta Model API、連接器平台、MCP、Chrome 擴充功能與 Poppy 協定。
- 主要功能：依角色的快速入門（一般使用者、創作者、開發者、企業）；日常任務、影像影片、社群排程、PDF 報告等指南；設定教學、安全註記、可複製 prompts 與程式範例；社群邀請碼目錄；名詞辨析表區分 Muse 各產品線。
- 架構/技術：語言未標示（TSV 空）；Markdown 文件庫（docs/、prompts/、examples/ 等目錄），無程式介面。
- 授權：MIT；貢獻規則為官方來源優先、未驗證標 UNVERIFIED、不放秘密、不虛構 schema。
- 維護狀態：stars 98、pushed 2026-12-26T16:14:54Z（2026-12-27 快照）
- 優點：主張盡量附官方連結、未驗證項目有標示；產品線辨析清楚；依角色組織入門路徑。
- 限制/風險：獨立社群專案、非 Meta 官方，價格、地區與限制等細節變動快，README 提醒使用前再查證；邀請碼目錄內容由社群提供。
- 通用適用場景：初次接觸 Muse 生態、想一次看懂產品線與用法的使用者與開發者。

## jasonbitsmith/muse-skills
- 連結：https://github.com/jasonbitsmith/muse-skills
- 來源：qwzx-star｜深度：README 已讀
- 定位：300 條中文 Muse 生活化玩法集：每條一句痛點＋三步做法＋一句「實話」邊界說明。
- 主要功能：生活日常、工作效率、購物省錢、檔案雲盤、社交創作、出行預訂、健康運動、中國大陸本土生活服務（54 條）、開發建站、智能設備、分人群推薦、組合技、時令熱點等分類；新手先看 10 條；「實話實說」分類專講 Muse 做不到的事。
- 架構/技術：語言未標示（TSV 空）；單一大型 README 文件集，無程式碼，做法為複製三步指令與 Muse 對話。
- 授權：未標示（TSV 空）；README 未見授權補充。
- 維護狀態：stars 1742、pushed 2026-10-20T05:44:36Z（2026-12-27 快照）
- 優點：每條附邊界說明（哪一步須本人動手）；分類貼近日常場景；免安裝、複製即可試。
- 限制/風險：無授權標示；內容大量涉及中國大陸本土服務與邀請碼推廣；部分做法涉及匯出並貼上 Cookie 給 agent，屬憑證外送、風險高；登入、付款、刷臉、申報步驟 README 明示須本人操作；醫療理財內容僅供資訊整理。
- 通用適用場景：中文使用者尋找個人助理日常應用靈感；涉及憑證與付款的條目需自行評估風險。

## Jonnyhlkw/muse-xkit
- 連結：https://github.com/Jonnyhlkw/muse-xkit
- 來源：qwzx-star｜深度：README 已讀
- 定位：免費、免登入的 X 工具包：讀帖、評論、時間線、搜尋、趨勢與中文平台熱榜，一條命令一個入口。
- 主要功能：15 條命令（status 通道健康矩陣、read、comments、scrape、search、trends、hot、watch 關鍵詞漲速、user、followers／following、batch、thread、media、search-users），全部支援 --json 統一信封輸出；多通道回退鏈（FxEmbed、Nitter 公開實例、本地 SearXNG、Exa、RSSHub、瀏覽器兜底），通道失效自動落下一條；MCP 形態 12 個工具。
- 架構/技術：Python，標準函式庫零依賴；CLI（scripts/xkit.py 或 pip install 成 xkit 命令）＋SKILL.md skill＋stdlib 手寫 JSON-RPC stdio MCP server；安全設計含重定向同主機 https 檢查、回應大小與時限、伺服器欄位淨化與不可信資料標記。
- 授權：MIT；README 註明通道均為第三方公開服務，可用性隨上游變化，應遵守各服務與 X 條款、僅讀公開內容。
- 維護狀態：stars 747、pushed 2026-12-18T08:02:06Z（2026-12-27 快照）
- 優點：回退鏈與 status 探針讓通道失效可見；唯讀、免 cookie 為硬規矩；安全審計與殘餘風險（如 Grok 通道工具黑名單覆蓋不全）寫得具體。
- 限制/風險：依賴多個第三方公開通道，穩定性與資料完整性不受控；Nitter 等志工實例需輕量使用；非官方管道，使用需遵守 X 條款。
- 通用適用場景：需要 agent 唯讀監測公開 X 內容與熱榜趨勢的研究與輿情工作。

## JuliusBrussee/caveman
- 連結：https://github.com/JuliusBrussee/caveman
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：讓 coding agent「少說、少讀」的 token 節省 skill＋本地 proxy，程式碼保持精確、原文可還原。
- 主要功能：Say less（caveman 語氣壓縮輸出）、Read less（壓縮工具輸出與上下文，README 稱整體 session 成本降低 42.9%）、Auto 模式、Blocks（code mode，腳本寫一次重用）；另有 Caveman Code 桌面 app（多 coding agents 同窗）與 Caveman Cloud；附 benchmark 方法與引用（Adobe Research、JetBrains 等）。
- 架構/技術：Go（TSV）；skill＋本地 proxy＋桌面 app；可安裝至 Claude Code plugin（互動會話自動啟動、含 subagents）、Gemini CLI 等；使用既有訂閱與金鑰。
- 授權：Apache-2.0 全 repo；「Caveman」與石頭 logo 為作者商標，舊版與第三方宣告見 LICENSING.md／NOTICE。
- 維護狀態：stars 128955、pushed 2026-12-23T03:28:39Z（2026-12-27 快照）
- 優點：節省效果附量測方法、樣本與信賴區間，並註明 benchmark 設定與出貨版差異；原文可還原的設計降低資訊遺失風險；有隱私章節。
- 限制/風險：壓縮輸出改變溝通風格，可能影響可讀性與細節傳達；benchmark 為作者自測、條件特定，效果依模型與任務而異；proxy 介入 agent 與模型之間，需信任其本地處理。
- 通用適用場景：token 成本敏感、長時間使用 coding agent 且能接受精簡輸出風格的開發者。

## K-Dense-AI/scientific-agent-skills
- 連結：https://github.com/K-Dense-AI/scientific-agent-skills（fork：https://github.com/ychu-git/scientific-agent-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：177 個科學與研究 agent skills 集，涵蓋研究、科學、工程、分析、財務與寫作。
- 主要功能：各科學領域的程序性知識與工作流（附測試範例、驗證、出處與安全邊界）；版本更新紀錄與新工作流公告；配套 K-Dense BYOK 桌面 AI co-scientist（自備金鑰、40+ 模型、100+ 科學資料庫）；附論文（arXiv）與引用格式。
- 架構/技術：Python（TSV）；SKILL.md skills，經 npx skills add、GitHub CLI（gh skill，可釘版與更新檢查）、Agent Plugins 等管道安裝至 Claude Code、Cowork、Codex、Gemini CLI、Antigravity、Cursor。
- 授權：MIT（TSV，K-Dense Inc.）；README 補充：每領 skill 在其 SKILL.md metadata 有各自授權，可能與 repo MIT 不同並含額外條款，使用者需逐領查核。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:40:07Z（2026-12-27 快照）
- 優點：領域覆蓋廣、附安全掃描與 skill 測試 CI 徽章；安裝支援版本釘選；有學術論文描述方法。
- 限制/風險：個別 skill 授權不一；科學工作流結果需在目標環境驗證，README 亦提醒查核範例；部分 skill 需外部資料庫或 API 金鑰。
- 通用適用場景：研究人員與工程師以 agent 輔助科學計算、資料分析與文獻工作。

## kaochenlong/spectra-app
- 連結：https://github.com/kaochenlong/spectra-app（fork：https://github.com/ychu-git/spectra-app）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Spec-Driven Development 工具：桌面 app＋CLI＋coding agent skills，視覺化管理規格文件、變更與任務。
- 主要功能：瀏覽與編輯 specs 與 change proposals、自動解析 Markdown checklist 任務進度、一鍵封存完成變更；skills 覆蓋 discuss（釐清需求）→propose→apply→ingest→verify 流程，支援 Claude Code、Codex、Cursor、Copilot、Antigravity、Junie；矛盾與缺口掃描；變更暫存（park／unpark）、平行任務執行、多國語言介面（英／日／繁中／簡中）。
- 架構/技術：TypeScript；桌面 app（macOS Homebrew cask、Windows／Linux 下載）＋npm CLI（@kaochenlong/spxa，指令 spxa，需 Node.js 22.14+）；原生執行檔以精確版本 optionalDependencies 安裝，安裝與執行不另下載；桌面版與 CLI 為獨立更新通道。
- 授權：NOASSERTION（TSV，GitHub 無法判定）；README 指向 npm/spxa 目錄的授權說明，桌面 app 授權需另行查核。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-09-13T05:40:13Z（2026-12-27 快照）
- 優點：規格流程與視覺化管理結合；CLI 可獨立於桌面 app 使用；多 agent skills 支援。
- 限制/風險：授權狀態不明確（NOASSERTION），商用或再散布前需查核；桌面與 CLI 指令名不同（spectra／spxa）易混淆；pushed 距快照逾三個月。
- 通用適用場景：使用 spec-driven 開發、想以 GUI 追蹤規格與任務進度的開發者。

## kcchien/hc-reasoning
- 連結：https://github.com/kcchien/hc-reasoning（fork：https://github.com/ychu-git/hc-reasoning）
- 來源：ychu-fork｜深度：README 已讀
- 定位：檢查證據、問題界定與決策盲點的 AI agent skill：「這個結論，真的站得住腳嗎？」
- 主要功能：沿結論往回查資料能支持什麼、解法是否對得上問題，再決定下一步；三種用法（貼報告檢查、檢查待執行計畫、描述狀況釐清）；附客服成效、轉職準備、AI 採購等情境範例；參考手冊依問題取用；繁中手冊、回答跟隨使用者語言。
- 架構/技術：HTML（TSV）；SKILL.md skill，多種安裝入口：Claude 網頁／Desktop 上傳 skill ZIP、Codex 桌面 plugin 市集、ChatGPT 網頁上傳、Skills CLI（npx skills add，需 Node.js 與 Git）。
- 授權：MIT（原創手冊）；README 補充：外部來源原文、名稱與商標依原權利人授權，本授權不重新授權外部文件。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-09-08T02:46:05Z（2026-12-27 快照）
- 優點：安裝指引依介面分流、步驟具體；範例貼近日常決策情境；授權邊界（原創與外部來源）寫得清楚。
- 限制/風險：效果依賴使用者提供的資料品質與宿主模型推理；pushed 距快照逾三個月。
- 通用適用場景：面對報告結論、營運數字變化或採購決策、想系統化檢查證據與盲點的使用者。

## 相關筆記

- [[notes/ai-tools/repo-analysis-2026-12-27-overview|273 領 REPO 通用詳細解析總覽（2026-12-27 快照）]]
