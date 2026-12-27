---
title: REPO 詳細解析：CLI／Agent 編排／基礎設施（前半 52 領）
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

# 通用詳細解析 04：CLI／Agent 基礎設施 A

- 主題：CLI 工具、coding agent、agent harness／編排、瀏覽器與桌面自動化、規格驅動開發、系統工具等 repo 的客觀解析。
- 領數：52 領（assignments/4.tsv）。
- 快照日期：2026-12-27；stars 與 pushed_at 為該日 TSV 快照值。sources 含 ychu-fork 且 stars=0 者，stars 為 fork 快照值、不代表上游熱度，逐領已註明。
- 深度標示說明：「README 已讀」表示已實際讀取上游 repo 的 README（定位、功能、安裝／介面、授權相關段落）；「無 README／讀取失敗，僅 metadata」表示只能依 TSV 資訊描述。本批 52 領 README 全數讀取成功，無失敗。
- 本文件為通用客觀解析，不含主觀取捨判斷；功能與數字宣稱（如效能倍數、benchmark）均為各 README 自述，未經獨立驗證者已標明。

## ABIvan-Tech/copilot-agentic-workflows
- 連結：https://github.com/ABIvan-Tech/copilot-agentic-workflows（fork：https://github.com/ychu-git/copilot-agentic-workflows）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把 GitHub Copilot（VS Code Agents）組織成有治理的多 agent 工程系統的控制平面範本。
- 主要功能：單一使用者面對的 Orchestrator 負責路由、審查、除錯迴圈與記憶決策；Planner 以 Quick Change／Feature Track／System Track 三種軌道產出含範圍、相依、驗證與缺口的計畫；隱藏的 Explore 專家做廣到窄的探索；Verifier 在審查後以測試、build、lint 等客觀訊號做獨立驗收。
- 架構/技術：語言 TSV 未標示，依 README 為 agent 定義、skill 與範本文件組成的 repo；介面型態為 VS Code Copilot agent 設定／範本；持久知識放 `.agent-memory/`，草稿與暫時脈絡留在 session memory。
- 授權：TSV 未標示；README 未見授權補充段落。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-07-29T08:30:30Z
- 優點：角色分工與 readiness gate 明確，計畫未就緒可擋下執行；驗收與審查分離；記憶分層避免範本被暫時內容污染。
- 限制/風險：無授權標示，再散布與改作權利不明確；綁定 VS Code Copilot agent 機制；範本需自行調整才能套用到實際專案。
- 通用適用場景：已在使用 VS Code Copilot、想把多 agent 協作流程制度化的開發團隊或個人。

## Adamchanadam/agent-handoff-kit
- 連結：https://github.com/Adamchanadam/agent-handoff-kit
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：以 context engineering 為核心的 session 接力工具，把進度、決策與下一步留在專案資料夾供不同 AI 工具接手。
- 主要功能：跨對話保存目標、修正、重要決定與未完事項；記錄文件用途與連動更新關係；依任務類型（寫作、研究、程式、雲端文件）自動選做法；Dashboard 呈現進度、歷程與文件關係。
- 架構/技術：JavaScript；介面型態為專案資料夾內的檔案慣例＋常用指令入口＋Dashboard，文件對應程式版本 v0.4.8；不是雲端同步工具，不自動帶走未保存對話。
- 授權：MIT；README 未見額外授權補充。
- 維護狀態：stars 16、pushed 2026-11-21T08:59:10Z
- 優點：中文文件完整並附影片介紹；安全原則寫明（重要操作先核對批准、秘密不寫入紀錄）；跨工具共用同一份專案脈絡。
- 限制/風險：版本尚在 0.x，README 含尚未發布更新、實際功能以已發布版為準；效果取決於使用者與 AI 是否確實保存交接內容。
- 通用適用場景：長任務開發、需要在多個 AI 工具或多次對話間交接的個人與小團隊。

## AllanYiin/Harnessable
- 連結：https://github.com/AllanYiin/Harnessable
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：provider 中立的 LLM runtime 控制平面 Python 套件，把 chat、agent、多 agent 活動統一成事件模型並以規則治理。
- 主要功能：HarnessEvent 統一事件模型；Rule Engine 註冊、比對、評估規則並轉成決策；Capability Gateway 讓模型、工具、記憶、資源、agent 與外部動作共用同一控制生命週期；State/Trace/Replay 以本機檔案友善方式記錄軌跡與重播報告；ConsequenceGate／PublicationGateway 做發布風險把關。
- 架構/技術：Python 套件（函式庫）；決策代數（HarnessDecision）具確定性優先序；fallback 由政策驅動且不繞過安全邊界。
- 授權：TSV 未標示；README 未見授權補充。
- 維護狀態：stars 3、pushed 2026-06-14T05:23:28Z
- 優點：抽象層完整（事件、規則、決策、閘道、軌跡、fallback）；本機檔案友善，便於稽核與重播。
- 限制/風險：無授權標示；社群規模小（stars 3），生態與文件成熟度需自行評估；屬基礎設施層，需自行組裝上層應用。
- 通用適用場景：自建 agent runtime、需要統一治理與稽核軌跡的開發者。

## amontlabs/lcu
- 連結：https://github.com/amontlabs/lcu（fork：https://github.com/ychu-git/lcu）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把 Codex 的 computer use runtime 從 Codex app 解耦，供任意 harness 使用。
- 主要功能：讀取視窗、點擊、輸入、截圖等桌面操作；啟用後可透過官方擴充功能讀取與控制 Chrome 分頁；以 Touch ID 管理已核准 app；Claude Code 跨 turn 保留 computer use。
- 架構/技術：Python；介面型態為 harness 整合元件／Claude Code plugin；不需 Codex 認證，但本機仍須安裝官方 ChatGPT desktop app 提供 runtime 與指令，LCU 負責設定與整合。
- 授權：MIT；README 補充：release 封存含第三方設定相依，OpenAI app 與其指令來自本機安裝、保留其自身條款。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T08:13:22Z
- 優點：讓非 Codex 的 harness 也能用同一套 computer use；app 核准與 Touch ID 管理設計明確。
- 限制/風險：依賴本機官方 ChatGPT desktop app 及其條款；桌面控制涉及系統權限核准；平台以 macOS（Apple Silicon）為主。
- 通用適用場景：自建或使用第三方 agent harness、需要桌面 GUI 操作能力的開發者。

## anthropics/claude-code
- 連結：https://github.com/anthropics/claude-code（fork：https://github.com/ychu-git/claude-code）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Anthropic 官方 agentic coding 工具，住在終端機、理解 codebase 並以自然語言執行開發任務。
- 主要功能：執行例行任務、解釋複雜程式碼、處理 git 工作流；可在終端機、IDE 使用，或在 GitHub tag @claude；支援 plugins。
- 架構/技術：TypeScript；介面型態為 CLI（另有 IDE 與 GitHub 整合）；安裝走官方 install script、Homebrew、WinGet 等，npm 安裝已標示 deprecated。
- 授權：TSV 未標示；README 未給開源授權，指向 Anthropic Commercial Terms 與 Privacy Policy，並有資料收集、使用與保留說明段落。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T08:12:21Z
- 優點：官方維護、文件完整；多種安裝管道；隱私與資料使用有專段說明。
- 限制/風險：非開源授權，使用受商業條款約束；需 Anthropic 帳號／訂閱或 API，程式碼與對話資料送往雲端處理。
- 通用適用場景：想在終端機以自然語言進行程式開發、重構與 git 操作的開發者。

## anthropics/claude-code-security-review
- 連結：https://github.com/anthropics/claude-code-security-review（fork：https://github.com/ychu-git/claude-code-security-review）
- 來源：ychu-fork｜深度：README 已讀
- 定位：用 Claude 分析程式碼變更安全漏洞的 AI 安全審查 GitHub Action。
- 主要功能：diff-aware 掃描（PR 只分析變更檔案）；自動在 PR 留言安全發現；理解程式語意而非僅模式比對；false positive 過濾；語言無關。
- 架構/技術：Python；介面型態為 GitHub Action，底層用 Claude Code 做深度語意分析；需設定 workflow 與 pull-requests write 權限。
- 授權：MIT；README 補充同為 MIT。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-02-11T18:01:23Z
- 優點：官方出品、整合 PR 流程；語意分析可補傳統 SAST 模式比對不足。
- 限制/風險：需 Anthropic API key（須同時啟用 Claude API 與 Claude Code），程式碼 diff 送往雲端；AI 判斷可能有誤報／漏報，不能取代人工審查；pushed 時間較早。
- 通用適用場景：在 GitHub PR 流程中加入 AI 安全審查的開發團隊。

## antigravity-hub/Antigravity-Shield
- 連結：https://github.com/antigravity-hub/Antigravity-Shield
- 來源：qwzx-star｜深度：README 已讀
- 定位：Antigravity 與 Gemini 的多帳號管理與本機 proxy gateway，主打消除 403、避免 sandbox 偵測，支援 Claude Code 與 Cursor。
- 主要功能：多帳號額度路由與自動 failover；訂閱層級（Pro／Free／Ultra）額度遙測與視窗倒數；IDE 帳號熱切換免重啟；內建 1,000+ agent skills marketplace（README 自述）；本機 SQLite 保存金鑰與 token 並做記憶體 scrubbing。
- 架構/技術：TypeScript（README 自述 Rust Axum/Tokio＋React 19／Tauri 2.x 桌面 app）；本機 reverse proxy 監聽 127.0.0.1:8045 與 8765，橋接 Antigravity、Claude Code CLI、Cursor、Windsurf、Gemini CLI、Zed。
- 授權：TSV 為 NOASSERTION；README 徽章標示 CC-BY-NC-SA-4.0（非商業、相同方式分享），與一般軟體授權不同，商用前需確認。
- 維護狀態：stars 40、pushed 2026-12-24T23:02:55Z
- 優點：功能整合度高（帳號、額度、proxy、skills）；強調本機保存憑證、零遙測外送。
- 限制/風險：多帳號輪換與 anti-ban／避免偵測的設計，可能牴觸上游服務條款、帳號有被限制風險；需託管多組帳號憑證於本機；授權為 NC-SA，商業使用受限。
- 通用適用場景：同時使用多個 AI 訂閱帳號、需要在多個 IDE／CLI 間切換額度的重度使用者（需自行評估服務條款）。

## aquasecurity/trivy
- 連結：https://github.com/aquasecurity/trivy（fork：https://github.com/ychu-git/trivy）
- 來源：ychu-fork｜深度：README 已讀
- 定位：綜合型安全掃描器，掃容器、Kubernetes、程式 repo、雲端等的漏洞與設定問題。
- 主要功能：掃描目標含 container image、filesystem、git repo、VM image、Kubernetes；偵測 OS 套件與相依（SBOM）、已知 CVE、IaC 設定錯誤、secrets、軟體授權。
- 架構/技術：Go；介面型態為 CLI（另有 Docker 等散布方式）；支援多數主流語言、作業系統與平台。
- 授權：Apache-2.0；README 徽章一致。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:34:27Z
- 優點：單一工具涵蓋漏洞、設定、secrets、SBOM、授權多類掃描；文件與社群成熟。
- 限制/風險：掃描結果依賴漏洞資料庫更新；誤報需人工判讀；README 未見明顯風險訊號（除一般掃描工具注意事項）。
- 通用適用場景：CI/CD 安全檢查、容器與 IaC 稽核、SBOM 產生的 DevSecOps 流程。

## AutoHotkey/AutoHotkey
- 連結：https://github.com/AutoHotkey/AutoHotkey（fork：https://github.com/ychu-git/AutoHotkey）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Windows 巨集建立與自動化腳本工具，以自訂腳本語言把子程式綁到鍵盤快捷鍵。
- 主要功能：hotkey 綁定與自動化重複任務；自訂腳本語言；社群論壇支援（v1／v2 分區）；可自原始碼編譯、VS Code 開發設定。
- 架構/技術：C++；介面型態為 Windows 桌面工具＋腳本語言；平台限 Windows。
- 授權：GPL-2.0；README 未見額外補充。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:50:05Z
- 優點：歷史悠久、社群與範例豐富；輕量、啟動快。
- 限制/風險：僅 Windows；自動化腳本可能被防毒軟體誤判（README 提及 false positives 說明）；v1／v2 語法差異需留意。
- 通用適用場景：Windows 使用者的鍵盤巨集、視窗操作與重複作業自動化。

## block/buzz
- 連結：https://github.com/block/buzz
- 來源：ychu-star｜深度：README 已讀
- 定位：可自架的「人與 AI agent 同房協作」工作空間，底層是自有 relay 的 Nostr 事件日誌。
- 主要功能：人類與 agent 共用房間、訊息／反應／工作流步驟／審查核准／git 事件皆為簽署事件；單一身分模型與稽核軌跡；可自架 relay 或用託管；含桌面與行動 app。
- 架構/技術：Rust（多個 crate）；介面型態為自架伺服器＋客戶端 app；自架需 Docker 與 Hermit（或 Rust 1.88+、Node 24+、pnpm 10+、just）；社群以 relay URL 界定。
- 授權：Apache-2.0；README 一致。
- 維護狀態：stars 38235、pushed 2026-12-24T21:05:10Z
- 優點：人與 agent 同一事件模型、稽核一致；自架掌握資料；Block 出品、社群熱度高。
- 限制/風險：README 自述部分功能「being wired up」、強意見待實作，成熟度需評估；自架維運成本（relay、Docker）由使用者承擔。
- 通用適用場景：想自架團隊協作空間並讓 AI agent 以一等公民身分參與的團隊。

## bmad-code-org/BMAD-METHOD
- 連結：https://github.com/bmad-code-org/BMAD-METHOD（fork：https://github.com/ychu-git/BMAD-METHOD）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Agile AI Driven Development 方法論與工具集，把想法或變更需求轉成可運作軟體且保留決策脈絡。
- 主要功能：BMad Agent 作為 chief of staff 協調設定、更新與下一步；互動式或 headless 安裝器挑選模組與 coding 工具；可選 skills 模組；BMad Loop CLI/TUI 編排器（經 uv 安裝）；支援原生 plugin marketplace 安裝。
- 架構/技術：Python；介面型態為方法論＋agent／workflow 定義＋CLI；流程依工作規模伸縮，小變更直達實作、複雜工作走完整深度。
- 授權：TSV 為 NOASSERTION；README 補充為 MIT、100% free、無付費牆 workflow。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:25:15Z
- 優點：決策顯性化、脈絡可延續；同一方法涵蓋原型到大型系統；文件站完整。
- 限制/風險：方法論學習曲線與流程開銷；效果依賴所搭配的 coding agent 與模型品質。
- 通用適用場景：用 AI coding assistant 做完整產品開發、希望流程結構化的個人與團隊。

## Bndrwe/bob
- 連結：https://github.com/Bndrwe/bob
- 來源：qwzx-star｜深度：README 已讀
- 定位：為 AI agent 設計的 3D 建模、打光與渲染引擎，單一小檔案、零相依。
- 主要功能：agent 撰寫 Bob script 建模，依引擎回傳的檢查訊息自我修正，產出模型、圖片或影片；CPU path tracer 支援 HDRI、物理天空、真實金屬／玻璃／次表面散射；檔案可在 Blender 等 3D 工具開啟手動編輯。
- 架構/技術：Python（TSV）；介面型態為單一靜態 binary（README 自述約 1.27 MB、零相依）＋腳本語言；效能宣稱（相對 Blender 倍數）為 README 自述 benchmark。
- 授權：MIT；README 一致。
- 維護狀態：stars 4309、pushed 2026-12-27T08:21:42Z
- 優點：零相依、檔案小、啟動快；檢查回饋迴圈適合 agent 迭代；產出可與主流 3D 工具互通。
- 限制/風險：功能範圍與成熟度不及完整 3D 套件；benchmark 為作者自測、條件需看原文；README 未見明顯風險訊號。
- 通用適用場景：讓 AI agent 程式化產生 3D 模型與渲染圖的創作與自動化流程。

## browser-use/browser-use
- 連結：https://github.com/browser-use/browser-use
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：給 AI agent 的 stealth 瀏覽器基礎設施，模型以 Python 在真實瀏覽器中執行任務。
- 主要功能：持久 REPL＋browser-harness helpers＋原始 Chrome DevTools Protocol（CDP）操作 Chrome；三條路徑：全託管 Cloud、CLI、Python 函式庫；支援任意 LLM、本機或雲端執行；README 自述 Stealth Bench 與 BrowserArena 成績。
- 架構/技術：Python 3.11+；介面型態為 Python 函式庫／CLI／雲端服務；雲端路徑需 API key，以 uv 或 pip 安裝。
- 授權：MIT；README 一致。
- 維護狀態：stars 124463、pushed 2026-12-26T16:58:17Z
- 優點：架構簡潔（模型＋REPL＋CDP）；本機與雲端雙路徑；社群規模大。
- 限制/風險：瀏覽器自動化涉及登入態、cookie 與目標站服務條款；README 說明啟用 telemetry 時會記錄匿名 library_auth 事件（含 installation ID，不含 API key 等）；雲端路徑資料送往服務商。
- 通用適用場景：需要 agent 操作真實瀏覽器完成多步驟網頁任務的開發者。


## catplaysdev/vibe-launcher
- 連結：https://github.com/catplaysdev/vibe-launcher
- 來源：ychu-star｜深度：README 已讀
- 定位：Windows 桌面啟動器，管理官方 Codex CLI 與 Claude Code 在本機與 SSH 環境的帳號與專案。
- 主要功能：每帳號獨立 profile、不碰使用者自己的 `~/.codex`／`~/.claude`；專案不綁帳號、開啟時再選；SSH 遠端工作以 tmux 在關窗後續跑、可重新 attach／停止／召回；內建終端機工作空間；支援 Codex `/resume` 原生歷史選擇器。
- 架構/技術：Python；介面型態為 Windows 10/11 桌面 app（Linux 版規劃中）；登入在官方 CLI／瀏覽器完成，啟動器不處理 OAuth token；遠端需 Linux host 與 tmux。
- 授權：GPL-3.0；README 補充為 GPL v3.0 or later，第三方元件授權見 THIRD_PARTY_NOTICES。
- 維護狀態：stars 22、pushed 2026-10-16T08:18:00Z
- 優點：帳號隔離設計清楚；遠端工作可續跑且 detach／stop 回報經驗證結果；不經手 OAuth token。
- 限制/風險：目前僅 Windows；社群規模小；管理多帳號仍須遵守各服務條款。
- 通用適用場景：在 Windows 上同時使用多個 Codex／Claude 帳號與遠端主機的開發者。

## chenjackle45/SayIt
- 連結：https://github.com/chenjackle45/SayIt
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：按住說話、放開貼上的語音打字工具，AI 自動整理口語，支援 Mac、Windows、iPhone。
- 主要功能：口誤與贅字自動移除、改口只留最後說法；人名公司名改一次就記住；選取文字後以語音指令改寫（如改客氣、翻英文）；整理程度可調；歷史紀錄本機搜尋；Mac 與 iPhone 同 Apple 帳號同步詞庫與設定。
- 架構/技術：TypeScript；介面型態為桌面 app＋iPhone 鍵盤；轉文字用 Groq，整理可選 Groq／OpenAI／Anthropic／Gemini，需自備服務金鑰；Mac 參考畫面文字為實驗功能、預設關。
- 授權：MIT；README 未見額外補充。
- 維護狀態：stars 152、pushed 2026-12-26T20:35:12Z
- 優點：免費開源、費用直接付給自選服務；中文口語整理情境貼合；隱私與費用有專段說明並附隱私權政策。
- 限制/風險：語音與文字送往所選雲端 AI 服務處理；需申請並保管 API 金鑰，免費額度依服務商規定；同步含服務金鑰，須留意 Apple 帳號安全。
- 通用適用場景：大量以語音輸入訊息、信件與文件的一般使用者。

## ChrisTitusTech/winutil
- 連結：https://github.com/ChrisTitusTech/winutil（fork：https://github.com/ychu-git/winutil）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Windows 系統工具集，整合程式安裝、debloat tweaks、修復設定與 Windows Update 配置。
- 主要功能：安裝常用程式；tweaks 精簡系統；config 疑難排解；更新政策設定；Automation／Presets 可套用預定義組態免手動勾選。
- 架構/技術：PowerShell；介面型態為以系統管理員權限執行的 GUI 腳本；README 提供遠端腳本一鍵執行方式（stable／dev 分支）。
- 授權：MIT；README 未見額外補充。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:44:21Z
- 優點：新裝 Windows 一次處理多類設定；preset 支援自動化；社群知名度高。
- 限制/風險：須以 Administrator 執行並做全系統變更，tweaks 可能影響系統行為、應先備份；遠端腳本直接執行（irm | iex）模式需信任來源。
- 通用適用場景：新安裝或重灌 Windows 後快速配置系統的使用者與 IT 人員。

## ChromeDevTools/chrome-devtools-mcp
- 連結：https://github.com/ChromeDevTools/chrome-devtools-mcp
- 來源：qwzx-star｜深度：README 已讀
- 定位：Chrome DevTools 官方團隊的 MCP server，讓 coding agent 控制與檢視即時 Chrome 瀏覽器。
- 主要功能：效能 trace 錄製與洞察；網路請求分析、截圖、console 訊息（含 source-mapped stack trace）；以 Puppeteer 做可靠自動化；另提供 CLI 與可安裝的 skills（如 cookie-debugging）。
- 架構/技術：TypeScript；介面型態為 MCP server＋CLI＋skills；需本機 Chrome 與支援 MCP 的 agent（Antigravity、Claude、Cursor、Copilot 等）。
- 授權：BSD-3-Clause；README 未見額外補充。
- 維護狀態：stars 64824、pushed 2026-12-25T12:44:42Z
- 優點：官方出品、DevTools 能力完整；MCP 與 CLI 雙介面；文件與工具參考齊全。
- 限制/風險：README 有 Disclaimers 與 Usage statistics 段落，使用統計資料由 Google 依其隱私政策處理；agent 可操作瀏覽器含登入態，權限範圍大；另有 update checks。
- 通用適用場景：需要 agent 做網頁除錯、效能分析與瀏覽器自動化的前端開發者。

## cli/cli
- 連結：https://github.com/cli/cli
- 來源：ychu-star｜深度：README 已讀
- 定位：GitHub 官方命令列工具 gh，把 PR、issue 等 GitHub 概念帶到終端機。
- 主要功能：repo、issue、PR、release、Actions 等全套操作；支援 GitHub.com、Enterprise Cloud 與受支援的 Enterprise Server；提供 agent skill 供 coding agent 駕駛 gh（`gh skill` 指令安裝／更新）；macOS、Windows、Linux 全平台。
- 架構/技術：Go；介面型態為 CLI＋擴充功能生態（gh extension）；自 v2.108.0 起 `gh auth login` 預設使用會自動刷新的到期 token。
- 授權：MIT；README 未見額外補充。
- 維護狀態：stars 47831、pushed 2026-12-25T14:02:22Z
- 優點：官方維護、功能覆蓋完整；腳本與 CI 友善；binary 驗證有文件說明。
- 限制/風險：需 GitHub 帳號認證、token 須妥善保管；README 未見明顯風險訊號。
- 通用適用場景：日常在終端機操作 GitHub 的開發者與自動化腳本。

## cline/cline
- 連結：https://github.com/cline/cline（fork：https://github.com/ychu-git/cline）
- 來源：ychu-fork｜深度：README 已讀
- 定位：開源 coding agent，同一引擎提供 CLI、桌面 app、VS Code 擴充、JetBrains plugin 與 SDK。
- 主要功能：跨專案檔案編輯、執行 bash 指令、瀏覽網頁；Plan／Act 模式；Rules 與 Skills；支援多家模型；以 plugin／MCP server 擴充；multi-agent teams 與 scheduled agents。
- 架構/技術：TypeScript；介面型態多元（CLI 以 npm 安裝、桌面 app、IDE 擴充、SDK `@cline/sdk`）；人類核准（human-in-the-loop）為預設互動。
- 授權：Apache-2.0；README 標示 Apache 2.0 © Cline Bot Inc.。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-15T07:33:30Z
- 優點：介面覆蓋面廣、同一引擎行為一致；模型選擇自由；SDK 可自建 agent 應用。
- 限制/風險：agent 可執行指令與改檔，核准流程不可輕忽；模型 API 費用與資料外送依所選 provider。
- 通用適用場景：想在 IDE 或終端機使用可自選模型的開源 coding agent 的開發者。

## CopilotKit/OpenBot
- 連結：https://github.com/CopilotKit/OpenBot
- 來源：ychu-star｜深度：README 已讀
- 定位：可自架的 AI coworker 工作空間，模組化、自選模型與 agent、掌握自有基礎設施。
- 主要功能：bot 可操作瀏覽器與工具、互動式回覆、送出前等使用者核准；web、mobile、chat 多端；AG-UI 連接 agent、MCP 連接工具；筆電自含 app（前端＋Docker 後端）或 Kubernetes 部署。
- 架構/技術：TypeScript；介面型態為自架 web app／桌面 app＋後端服務；建立於 CopilotKit 與 AG-UI 之上。
- 授權：MIT（應用範本）；README 補充：CopilotKit Intelligence（持久對話、記憶、自動學習、企業治理）為另行授權元件，可在自有 Kubernetes 運行，授權條件依部署方式不同。
- 維護狀態：stars 16890、pushed 2026-12-27T08:07:53Z
- 優點：範本 MIT 可白牌與深度客製；agent／工具／前端解耦；自架掌握資料。
- 限制/風險：完整功能含另行授權元件，成本與條款需確認；自架（Docker／Kubernetes／雲端）維運與安全責任在使用者；bot 具瀏覽器與工具操作能力需權限治理。
- 通用適用場景：想自架企業內 AI coworker 平台、整合既有 agent 的團隊。

## CycloneDX/cyclonedx-cli
- 連結：https://github.com/CycloneDX/cyclonedx-cli（fork：https://github.com/ychu-git/cyclonedx-cli）
- 來源：ychu-fork｜深度：README 已讀
- 定位：CycloneDX SBOM 的 CLI 工具，做分析、合併、diff 與格式轉換。
- 主要功能：add（補檔案資訊）、analyze、convert（含 CSV、SPDX 格式）、diff、merge；keygen 產生 RSA 金鑰對、sign／verify 簽署 BOM。
- 架構/技術：C#；介面型態為 CLI（另有 Docker image）；圍繞 CycloneDX BOM 標準格式。
- 授權：Apache-2.0；README 一致。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-07-23T23:45:18Z
- 優點：標準組織出品、指令覆蓋 SBOM 全生命週期；支援簽署與驗證。
- 限制/風險：僅處理 BOM 文件本身，不產生 SBOM（需搭配其他工具）；README 未見明顯風險訊號。
- 通用適用場景：軟體供應鏈安全、SBOM 交換與合規流程。

## D4Vinci/Scrapling
- 連結：https://github.com/D4Vinci/Scrapling
- 來源：qwzx-star｜深度：README 已讀
- 定位：Python 網頁擷取框架，整合快速 HTTP、stealth 瀏覽器、強力解析與並發爬取。
- 主要功能：靜態頁擷取、JavaScript 渲染、網站互動、背景 API 擷取；Cloudflare Turnstile／Interstitial 處理（README 自述）；session 重用、proxy 輪換、自動重試、pause/resume、資料匯出；整站擷取為乾淨 Markdown。
- 架構/技術：Python；介面型態為函式庫＋CLI＋MCP server＋Agent Skill，另有 Docker；可選相依依功能安裝。
- 授權：BSD-3-Clause；README 補充第三方元件授權（如 Parsel BSD）與免責聲明：僅供教育研究、使用者須遵守當地與國際擷取及隱私法規。
- 維護狀態：stars 110696、pushed 2026-12-26T16:04:24Z
- 優點：一套涵蓋擷取、解析、爬蟲全流程；介面多元（程式、終端機、agent）；文件完整。
- 限制/風險：擷取行為可能牴觸目標站服務條款與法規，合規責任在使用者；stealth／反偵測功能用於繞過站方防護時風險更高；proxy 與 session 涉及憑證管理。
- 通用適用場景：需要穩定擷取公開網頁資料的研究、監測與資料工程工作。

## DietrichGebert/ponytail
- 連結：https://github.com/DietrichGebert/ponytail（fork：https://github.com/ychu-git/ponytail）
- 來源：ychu-fork｜深度：README 已讀
- 定位：讓 AI agent 以「最懶的資深工程師」思維寫程式的 skill，主張最好的程式碼是不寫的程式碼。
- 主要功能：以 prompt／skill 改變 agent 產出風格、減少過度工程；提供 review 與 audit 指令；task to PR 流程；README 附 benchmark（程式量、時間、成本、token 降幅與安全任務通過率，作者自測）。
- 架構/技術：JavaScript；介面型態為 agent skill／prompt 套件，安裝於 Claude Code 等 agent；核心是提示設計而非執行引擎。
- 授權：MIT；README 一致。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:51:48Z
- 優點：概念簡單、導入成本低；附 benchmark 方法與逐任務表可查核。
- 限制/風險：效果依賴模型與任務，benchmark 為作者自測條件；過度精簡風格不適合所有情境（如需完整防禦性程式）；README 未見明顯風險訊號。
- 通用適用場景：覺得 agent 產出過度複雜、想降低程式量與成本的開發者。

## doggy8088/ask-bridge
- 連結：https://github.com/doggy8088/ask-bridge（fork：https://github.com/ychu-git/ask-bridge）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Rust CLI，透過真實 Chrome 瀏覽器自動操作 ChatGPT、Gemini、Claude 網站並把回覆帶回終端機。
- 主要功能：以 MCP＋CDP 控制 Chrome 輸入 prompt、送出、取回回覆；provider 可切換（預設 ChatGPT）；供 coding agent 把探索性研究委派給網站型 AI；選用 SIWC 後端走 ChatGPT 訂閱額度的官方 OAuth＋Responses API、免 API key；附 Agent Skill 安裝。
- 架構/技術：Rust 單一 binary；內建 doggy8088/mcp-cli library 搭配 chrome-devtools-mcp；session cookie、登入狀態與對話紀錄持久保存。
- 授權：MIT；README 未見額外補充。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-08-26T18:58:10Z
- 優點：把手動複製貼上的跨 AI 查詢自動化；額度分流概念明確；中文文件詳盡。
- 限制/風險：自動操作 AI 網站可能牴觸各站服務條款、帳號有風險；持久保存登入 cookie 須防外洩；網站介面改版會使自動化失效。
- 通用適用場景：想讓 coding agent 委派背景研究給網站型 AI 的開發者（需自行評估服務條款）。

## doggy8088/better-rm
- 連結：https://github.com/doggy8088/better-rm（fork：https://github.com/ychu-git/better-rm）
- 來源：ychu-fork｜深度：README 已讀
- 定位：更安全的 rm 替代命令，刪除改為移至垃圾桶並保護重要目錄。
- 主要功能：防止刪除 `/`、`/home`、`/usr`、`.git` 等重要目錄；垃圾桶保留原始完整路徑結構便於還原；相容常見 rm 參數（-r、-f、-i、-v）；環境變數自訂垃圾桶與狀態位置；彩色輸出。
- 架構/技術：HTML（TSV 語言標示；README 描述為 Linux/Unix/macOS shell 工具）；介面型態為 CLI，經 alias 取代 rm、不覆蓋系統原命令。
- 授權：MIT；README 未見額外補充。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:34:35Z
- 優點：防誤刪且可還原；相容既有使用習慣；安裝方式提供手動選項。
- 限制/風險：快速安裝為遠端腳本直接執行並改 shell 設定檔，需信任來源；垃圾桶占用磁碟需定期清理；腳本行為與系統 rm 細節差異需留意。
- 通用適用場景：常在終端機刪檔、怕誤刪的 Linux/macOS 使用者。

## doggy8088/ChatGPTToolkitExtension
- 連結：https://github.com/doggy8088/ChatGPTToolkitExtension
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：Chrome 擴充功能，提升 ChatGPT 等 AI 網站使用體驗。
- 主要功能：從 URL 自動填入提示（書籤保存常用 prompt）；回應處出現自動提示按鈕；雙擊已提問文字直接編輯；內建提示連結產生器（書籤、Markdown 連結、網址列搜尋捷徑），支援 ChatGPT、Claude、Gemini、Groq、Perplexity 與自訂網址；AutoFill／AutoSubmit。
- 架構/技術：JavaScript；介面型態為 Chrome 擴充功能（Chrome 線上應用程式商店上架）。
- 授權：TSV 未標示；README 未見授權補充。
- 維護狀態：stars 194、pushed 2026-11-01T17:39:32Z
- 優點：常用 prompt 書籤化、跨多家 AI 網站；商店上架安裝方便。
- 限制/風險：無授權標示；擴充功能可存取 AI 網站頁面內容，權限範圍需留意；網站改版可能使功能失效。
- 通用適用場景：重度使用多家 AI 網站、想快速重用提示詞的使用者。

## doggy8088/copilot-cli
- 連結：https://github.com/doggy8088/copilot-cli
- 來源：ychu-star｜深度：README 已讀
- 定位：GitHub Copilot CLI 的繁體中文說明版 repo，介紹終端機中的 Copilot coding agent。
- 主要功能：自然語言建置、編輯、除錯、重構；存取 repo、issue、PR；MCP 擴充（預設含 GitHub MCP server）；動作執行前預覽核准；LSP server 設定；實驗模式。
- 架構/技術：TSV 語言未標示；介面型態為 CLI 文件／中文版說明，支援 Linux、macOS、Windows（PowerShell v6+）；需有效 Copilot 訂閱，可用 PAT 驗證。
- 授權：NOASSERTION；README 未見授權補充（內容對應官方 Copilot CLI）。
- 維護狀態：stars 33、pushed 2026-10-27T10:09:03Z
- 優點：繁體中文完整說明，降低入門門檻。
- 限制/風險：非官方 repo，內容可能落後官方更新；實際使用需 Copilot 訂閱與 GitHub 帳號。
- 通用適用場景：想以中文了解 Copilot CLI 的開發者。

## doggy8088/copilot-cli-for-beginners
- 連結：https://github.com/doggy8088/copilot-cli-for-beginners
- 來源：ychu-star｜深度：README 已讀
- 定位：GitHub Copilot CLI 新手入門課程的繁體中文版。
- 主要功能：以 Python 書籍收藏應用為例，逐步練習提問、產生應用、審查程式、產生測試、除錯與自動化；指令參考；Copilot 家族介紹；可於 GitHub 直接學習或用 Codespaces。
- 架構/技術：Tape（TSV 語言標示，課程內容）；介面型態為教學課程 repo。
- 授權：MIT；README 一致。
- 維護狀態：stars 26、pushed 2026-12-17T02:17:37Z
- 優點：實作導向、不需 AI 經驗；中文版降低門檻。
- 限制/風險：課程內容隨 Copilot CLI 更新可能過時；練習需 Copilot 訂閱。
- 通用適用場景：初學終端機 AI 協作的開發者與學生。

## doggy8088/github-copilot-configs
- 連結：https://github.com/doggy8088/github-copilot-configs（fork：https://github.com/ychu-git/github-copilot-configs）
- 來源：ychu-fork｜深度：README 已讀
- 定位：作者整理的 GitHub Copilot 最佳設定，搭配其 Copilot 課程使用。
- 主要功能：GitHub 支援開發工具安裝；VS Code 顯示語言切繁體中文；VS Code 擴充功能清單；Copilot 建議設定值（逐項測試整理，含 telemetry 關閉等設定）。
- 架構/技術：TSV 語言未標示；介面型態為設定文件／指南。
- 授權：TSV 未標示；README 未見授權補充。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:23:55Z
- 優點：設定逐項實測整理、中文說明；含隱私相關設定建議。
- 限制/風險：無授權標示；設定建議帶個人偏好、隨 VS Code／Copilot 改版需複查；README 含課程推廣連結。
- 通用適用場景：使用 VS Code＋Copilot、想快速套用一套完整設定的開發者。

## doggy8088/leak-hunter
- 連結：https://github.com/doggy8088/leak-hunter（fork：https://github.com/ychu-git/leak-hunter）
- 來源：ychu-fork｜深度：README 已讀
- 定位：本機優先的防禦型 repo secret 掃描 CLI，單一跨平台 binary。
- 主要功能：掃描 GitHub repo URL、owner/repo 簡寫、SSH target 或本機資料夾；輸出 Text／JSON／Markdown 報告；偵測 OpenAI、Google API key、GitHub/GitLab token、Stripe、Slack、Sentry、Docker Hub PAT 等；降低 lockfile integrity hash、Firebase public key、文件範例等常見噪音。
- 架構/技術：Rust 核心；介面型態為 CLI，cargo 安裝或 npm wrapper（`leak-hunter` 套件安裝原生 binary）；多語言 README。
- 授權：MIT；README 未見額外補充。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:29:04Z
- 優點：本機掃描、報告格式多元；噪音過濾設計；單一 binary 部署簡單。
- 限制/風險：掃描遠端 repo 需網路存取；偵測規則不可能涵蓋所有 secret 型態，漏報需靠其他防線；npm wrapper 下載 binary 需信任 release 來源（README 提供 checksums 說明）。
- 通用適用場景：公開 repo 前或定期稽核的 secret 外洩檢查。

## elie222/rakazo
- 連結：https://github.com/elie222/rakazo
- 來源：ychu-star｜深度：README 已讀
- 定位：開源、可自架的 Grok Bot 替代方案，每個 AI bot 有自己的記憶、例行任務、app 與電腦。
- 主要功能：routines（排程任務）、memory、computer／browser use、私人或共享團隊電腦、Pages、connected apps；web、desktop、iPhone、Android 多端；sandbox 可用 Docker、雲端或本機。
- 架構/技術：TypeScript；介面型態為自架服務＋多端 app；快速啟動需 Docker Engine、Compose、curl、OpenSSL；遠端 sandbox provider（e2b、daytona 等）需對應 API key；自選模型。
- 授權：Apache-2.0；README 未見額外補充。
- 維護狀態：stars 12668、pushed 2026-12-27T09:10:24Z
- 優點：自架、自選模型與 sandbox；bot 各自有電腦與記憶的模型完整；多端覆蓋。
- 限制/風險：自架維運與安全（bot 具電腦操作能力）責任在使用者；雲端 sandbox 與模型 API 涉及費用與資料外送；另有 pre-alpha／alpha 實驗客戶端，成熟度不一。
- 通用適用場景：想自架個人或團隊 AI bot 平台的使用者。

## farion1231/cc-switch
- 連結：https://github.com/farion1231/cc-switch
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：跨平台桌面 All-in-One 管理器，一鍵切換多家 coding agent 的 API provider 並統一管理 MCP、Skills、Prompts。
- 主要功能：支援 Claude Code、Codex、Gemini CLI、OpenCode、OpenClaw、Hermes Agent、GitHub Copilot CLI 等眾多工具（README 清單）；provider 切換免手改 JSON/TOML/YAML；用量與成本追蹤；session 管理與 workspace；多語言介面。
- 架構/技術：Rust（Tauri 桌面 app）；介面型態為桌面 GUI；直接讀寫各工具設定檔。
- 授權：MIT；README 含 License 段落。
- 維護狀態：stars 164337、pushed 2026-12-27T07:39:43Z
- 優點：支援工具數量多、設定集中管理；用量成本可視化；社群規模大、更新頻繁。
- 限制/風險：集中保管多家 API 金鑰與設定，須防本機外洩；直接改寫各工具設定檔，工具改版可能不相容；README 含贊助商 API gateway 推廣，第三方 provider 需自行評估；官方網站僅 ccswitch.io，慎防仿冒。
- 通用適用場景：同時使用多家 coding agent 與多個 API provider 的開發者。

## FFmpeg/FFmpeg
- 連結：https://github.com/FFmpeg/FFmpeg
- 來源：qwzx-star｜深度：README 已讀
- 定位：多媒體處理函式庫與工具集，處理音訊、影片、字幕與相關 metadata（GitHub 為 git.ffmpeg.org 的 mirror）。
- 主要功能：libavcodec 編解碼、libavformat 串流協定與容器、libavfilter 濾鏡圖、libavdevice 裝置存取、libswresample／libswscale 重採樣與縮放；ffmpeg 轉檔串流 CLI、ffplay 播放器、ffprobe 分析工具。
- 架構/技術：C；介面型態為函式庫＋CLI 工具；編譯選項決定啟用元件。
- 授權：NOASSERTION（TSV）；README 補充：主體主要為 LGPL、選用元件為 GPL，散布時依編譯組態判定，詳見 LICENSE。
- 維護狀態：stars 70702、pushed 2026-12-27T03:23:12Z
- 優點：多媒體處理事實標準、格式覆蓋極廣；函式庫與 CLI 雙介面。
- 限制/風險：授權依編譯組態（LGPL／GPL）與編解碼專利需自行確認；命令列參數複雜；mirror repo，開發主線在官方 git。
- 通用適用場景：影音轉檔、串流、擷取與自動化媒體處理流程。

## Fission-AI/OpenSpec
- 連結：https://github.com/Fission-AI/OpenSpec（fork：https://github.com/ychu-git/OpenSpec）
- 來源：ychu-fork｜深度：README 已讀
- 定位：給 AI coding assistant 的規格驅動開發（SDD）框架，強調流動、迭代、易用、支援既有專案。
- 主要功能：以 slash 指令流程探索、提案（proposal／specs／design／tasks）、實作；需求以 ADDED Requirements 與 Scenario 形式撰寫；可從個人專案擴展到企業。
- 架構/技術：TypeScript；介面型態為 CLI（npm 套件 `@fission-ai/openspec`）＋agent 指令整合；在專案內產生 `openspec/` 目錄文件。
- 授權：MIT；README 含 License 段落。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:53:08Z
- 優點：流程輕量、brownfield 友善；規格文件結構清楚。
- 限制/風險：README 說明 telemetry 預設開啟（未設定即 on），可由 config 或環境變數關閉；規格維護成本需團隊紀律。
- 通用適用場景：想以規格文件約束 AI coding 產出的個人與團隊。

## garrytan/gstack
- 連結：https://github.com/garrytan/gstack
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：給 coding agent 的指令集（skills）：建置前質疑想法、審查變更、開出附證據的 PR。
- 主要功能：`/office-hours` 建置前逐題釐清並寫 design doc（不寫程式）；`/review` 讀分支全部變更（含未 commit）並修可修的 bug；QA、破壞性指令 guard、附證據的 PR；支援 Claude Code、Codex CLI 等多種 host。
- 架構/技術：TypeScript；介面型態為 agent skills 套件；安裝方式為在 agent 內下指令或手動安裝。
- 授權：MIT；README 一致。
- 維護狀態：stars 145980、pushed 2026-12-27T09:05:11Z
- 優點：流程覆蓋想、審、送三階段；社群熱度高；Privacy 段落說明 telemetry（匿名使用計數、歐洲先詢問、可關閉）。
- 限制/風險：telemetry 預設行為需留意並可關閉；skill 內容為作者方法論，適用性依團隊習慣；agent 自動修 bug 仍需人工複核。
- 通用適用場景：使用 Claude Code／Codex 等 agent、想導入結構化審查流程的開發者。

## Gathin23/cleanyourtv
- 連結：https://github.com/Gathin23/cleanyourtv
- 來源：ychu-star｜深度：README 已讀
- 定位：透過 Wi-Fi／ADB 精簡 Android TV／Google TV，停用廠商遙測與廣告、換上簡潔主畫面。
- 主要功能：先備份已安裝套件與設定清單；以 `pm disable-user` 停用遙測、廣告服務、內容列與預載軟體（不解除安裝）；restore script 可還原每一步；提供 launcher 主畫面；非 Android 電視（Samsung、LG、Roku 等）有手動關追蹤指南。
- 架構/技術：Python（TSV）；介面型態為腳本／指南，Quick start 設計為由 coding assistant 代為執行約十五分鐘；需開啟電視開發者選項 USB／網路偵錯並授權電腦。
- 授權：NOASSERTION；README 未見明確授權補充。
- 維護狀態：stars 66941、pushed 2026-12-26T17:24:51Z
- 優點：只停用不刪除、可完整還原；先備份；官方連結與仿冒站警告清楚（不發布任何 app store app）。
- 限制/風險：需開啟偵錯並以 ADB 操作電視，誤停系統元件可能影響功能；韌體更新後可能需重做；授權未明確標示；由 AI assistant 代執行時需監督每一步。
- 通用適用場景：受 Android TV 廣告與預載軟體困擾、願意動手調整的電視使用者。

## getpaseo/paseo
- 連結：https://github.com/getpaseo/paseo
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：agentic 開發環境，在桌面與手機上同時編排多個 coding agent。
- 主要功能：以使用者既有安裝與訂閱運行 Claude Code、Codex、Copilot、OpenCode、Cursor 等 agent；每任務獨立 workspace 與 git worktree 防互相覆寫；agent 可建立 worktree、啟動其他 agent 並互傳訊息；diff 審查、終端機、內建瀏覽器、merge PR；iOS／Android 原生 app。
- 架構/技術：TypeScript；介面型態為桌面 app＋server daemon＋CLI＋TypeScript SDK＋skills；可 Docker 自架 web UI（localhost:6767），憑證以環境變數或 persistent volume 提供。
- 授權：NOASSERTION；README 含 License 段落（未在摘要段落明示種類）。
- 維護狀態：stars 29003、pushed 2026-12-27T08:31:43Z
- 優點：多 agent 並行與 worktree 隔離；手機可監控與 merge；README 主打無 telemetry、無強制登入、程式留在本機。
- 限制/風險：授權種類需查 LICENSE 確認；多 agent 並行消耗訂閱額度與本機資源；Docker 部署需妥善保管憑證 volume。
- 通用適用場景：同時跑多個 coding agent 任務、需要統一監控與審查的開發者。

## github/copilot-cli
- 連結：https://github.com/github/copilot-cli（fork：https://github.com/ychu-git/copilot-cli）
- 來源：ychu-fork｜深度：README 已讀
- 定位：GitHub 官方 Copilot CLI，把 Copilot coding agent 帶進終端機。
- 主要功能：自然語言建置、編輯、除錯、重構；以既有 GitHub 帳號存取 repo、issue、PR；MCP 擴充（預設含 GitHub MCP server、可加自訂）；動作執行前預覽核准；LSP server 設定；實驗模式與 container image。
- 架構/技術：Shell（TSV 語言標示）；介面型態為 CLI，支援 Linux、macOS、Windows（PowerShell v6+）；與 Copilot coding agent 共用 agentic harness。
- 授權：NOASSERTION；README 未給開源授權，屬 GitHub 產品，使用受 Copilot 條款約束。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T08:11:44Z
- 優點：官方維護、GitHub 工作流整合深；核准機制明確。
- 限制/風險：需有效 Copilot 訂閱；程式碼與對話送往 GitHub／模型服務處理；組織／企業帳號可能受管理員政策限制。
- 通用適用場景：已訂閱 Copilot、想在終端機使用 coding agent 的開發者。

## github/copilot-cli-for-beginners
- 連結：https://github.com/github/copilot-cli-for-beginners（fork：https://github.com/ychu-git/copilot-cli-for-beginners）
- 來源：ychu-fork｜深度：README 已讀
- 定位：GitHub 官方 Copilot CLI 新手入門課程。
- 主要功能：以 Python 書籍收藏應用為例逐步練習提問、產生應用、審查、測試、除錯、自動化；指令參考；Copilot 家族介紹；GitHub 直接學習、Codespaces 或網頁版體驗。
- 架構/技術：Tape（TSV 語言標示，課程內容）；介面型態為教學課程 repo。
- 授權：MIT；README 一致。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:19:17Z
- 優點：官方課程、實作導向、不需 AI 經驗。
- 限制/風險：練習需 Copilot 訂閱；內容隨產品更新需對照官方文件。
- 通用適用場景：初學 Copilot CLI 的開發者、學生與團隊培訓。

## github/gh-stack
- 連結：https://github.com/github/gh-stack
- 來源：ychu-star｜深度：README 已讀
- 定位：GitHub CLI 擴充功能，管理 stacked branches 與 stacked PR。
- 主要功能：建立分支鏈、保持 rebase、設定正確 PR base 分支、在層與層間導覽；一鍵 push 全部並開出整疊 PR；本機追蹤 stack 狀態；AI agent 整合說明。
- 架構/技術：Go；介面型態為 gh extension（`gh extension install github/gh-stack`）；需 gh v2.0+ 與 Git 2.36+。
- 授權：MIT；README 一致。
- 維護狀態：stars 1838、pushed 2026-12-25T19:53:06Z
- 優點：把大變更拆成小而可審的 PR 鏈並自動化繁瑣步驟；官方出品。
- 限制/風險：README 說明正式安裝會背景檢查新版（24 小時快取、stderr 升級提示，含非互動使用）；stacked PR 工作流需團隊配合審查習慣；rebase 衝突仍需人工處理。
- 通用適用場景：大型變更需拆分審查的開發團隊。

## github/github-mcp-server
- 連結：https://github.com/github/github-mcp-server
- 來源：qwzx-star｜深度：README 已讀
- 定位：GitHub 官方 MCP Server，讓 AI 工具以自然語言操作 GitHub 平台。
- 主要功能：repo 與程式碼瀏覽搜尋、commit 分析；issue／PR 建立與管理；Actions workflow 監控與失敗分析、release 管理；security findings 與 Dependabot alerts；discussions 與通知。
- 架構/技術：Go；介面型態為 MCP server，分遠端（remote）與本機（local）兩種部署；toolset 可設定啟用範圍，支援 Enterprise Cloud（含資料駐留）與 Enterprise Server；另可作 Go module 使用。
- 授權：MIT；README 一致。
- 維護狀態：stars 35585、pushed 2026-12-24T16:24:22Z
- 優點：官方維護、功能覆蓋廣；toolset 可縮小暴露面；遠端／本機雙部署。
- 限制/風險：需 GitHub token 並授予相應權限，AI 可執行寫入操作（建 issue、PR 等）需核准治理；遠端模式資料經 GitHub 服務。
- 通用適用場景：想讓 AI agent 直接操作 GitHub repo、issue、PR 與 CI 的開發者。

## github/spec-kit
- 連結：https://github.com/github/spec-kit（fork：https://github.com/ychu-git/spec-kit）
- 來源：ychu-fork｜深度：README 已讀
- 定位：GitHub 開源工具包，給 AI coding agent 結構化流程、重用範本與文件化產出。
- 主要功能：三種現成流程：Spec-Driven Development（規格→計畫→實作→收斂）、bug fixing（評估原因、範圍修正、記錄驗證）、idea assessment（證據支持的 go／clarify／stop 決策）；可客製或自帶流程，由重用 primitives 組裝。
- 架構/技術：Python；介面型態為 CLI 工具包＋範本，SDD 為核心、其餘為可安裝 extensions；多語言 README。
- 授權：MIT；README 未見額外補充。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T08:09:36Z
- 優點：流程與產出文件化、可稽核；入口多元、不強制單一流程；官方出品。
- 限制/風險：流程文件維護成本；效果依賴所用 coding agent；README 未見明顯風險訊號。
- 通用適用場景：想以規格驅動方式使用 AI coding agent 的個人與團隊。

## google-antigravity/antigravity-cli
- 連結：https://github.com/google-antigravity/antigravity-cli（fork：https://github.com/ychu-git/antigravity-cli）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Google Antigravity 的終端機版 agent，理解 codebase、經核准編輯並執行指令。
- 主要功能：多步推理、多檔編輯、tool calling、持久歷史；鍵盤導向 TUI、低資源占用、適合 SSH 遠端工作；與 Antigravity 2.0 GUI 共用核心 agent engine。
- 架構/技術：TSV 語言未標示；介面型態為 CLI／TUI，macOS／Linux／Windows 安裝；需 Google 帳號認證。
- 授權：TSV 未標示；README 未給開源授權，含 Terms of Service & Data Use 段落：使用即同意 Google 收集與使用 Interactions 資料以改進產品，可選擇退出（opt out），受 Google 條款與隱私政策約束。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T08:11:37Z
- 優點：官方出品、遠端 SSH 情境最佳化；與 GUI 版共用引擎。
- 限制/風險：非開源授權；互動資料收集預設開啟、需主動退出；需 Google 帳號，程式碼送往雲端。
- 通用適用場景：偏好終端機與遠端開發、使用 Google 生態的開發者。

## google-gemini/gemini-api-cli
- 連結：https://github.com/google-gemini/gemini-api-cli
- 來源：qwzx-star｜深度：README 已讀
- 定位：實驗性 Gemini API CLI，單一無狀態 binary 把 Gemini 模型與 managed agents 帶給既有 agent、腳本與 CI。
- 主要功能：文字生成、圖片／影片／音樂／語音合成、檔案分析、背景 agent；校準機率的是非判斷；可加 skill 到 coding agent；產出檔案路徑回傳供後續流程使用。
- 架構/技術：Go；介面型態為 CLI（stateless API client，非互動 coding agent，與已 deprecated 的 `@google/gemini-cli` 不同）；API key 存 OS keychain 或設定檔。
- 授權：Apache-2.0；README 徽章一致。
- 維護狀態：stars 5908、pushed 2026-12-23T20:38:21Z
- 優點：免加 SDK 即可在腳本與 agent 中呼叫 Gemini 多模態能力；無狀態、CI 友善。
- 限制/風險：README 標示 experimental；預設模型需付費 API key（免費路徑見文件）；資料送往 Google API；金鑰保管責任在使用者。
- 通用適用場景：需要在自動化流程中生成媒體或分析檔案的開發者。

## google/magika
- 連結：https://github.com/google/magika
- 來源：qwzx-star｜深度：README 已讀
- 定位：Google 的 AI 檔案類型偵測工具，以深度學習模型依內容辨識檔案型別。
- 主要功能：約數 MB 的最佳化模型、單 CPU 毫秒級辨識；訓練資料約 1 億樣本、200+ 內容型別（README 自述平均準確率約 99%）；CLI、Python、JavaScript、Go 等多語言介面。
- 架構/技術：Rust（TSV）；介面型態為 CLI＋多語言套件（PyPI、npm、Go module）；本機推論、不需雲端。
- 授權：Apache-2.0；README 一致，另含 Disclaimer 段落。
- 維護狀態：stars 19113、pushed 2026-12-15T14:47:11Z
- 優點：速度快、模型小、可離線；多語言介面齊全。
- 限制/風險：README 註明 2.0 為 release candidate 階段（PyPI rc 版）；偵測結果為機率判斷、安全情境仍需多重驗證。
- 通用適用場景：檔案上傳驗證、資料管線分類、安全掃描前置辨識。

## hamanpaul/paulsha-hippo
- 連結：https://github.com/hamanpaul/paulsha-hippo
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：跨 LLM vendor 的經驗筆記基座，session 自動蒸餾成原子筆記、睡眠期整理、喚醒時回灌 context。
- 主要功能：session 蒸餾、dream 整理、wakeup 回灌；經驗的 provenance、recall、applied attribution、reinforce、contradict、retire 生命週期管理；v1.0.0 已發布，可單獨安裝運轉。
- 架構/技術：Python；介面型態為 CLI（pipx 安裝、`hippo` 指令）；已驗環境 WSL2＋systemd＋外部 headless CLI，無 systemd 用 supervise 模式；不管理 API key、OAuth 或 credential store。
- 授權：TSV 未標示；README 未見授權補充。
- 維護狀態：stars 11、pushed 2026-12-24T07:29:20Z
- 優點：跨 vendor 經驗管理概念完整、含矛盾與退場機制；不經手憑證、邊界清楚。
- 限制/風險：無授權標示；已驗環境限 WSL2＋systemd 等特定組合；社群規模小；經驗筆記含工作內容、本機保存需注意。
- 通用適用場景：長期使用多家 LLM、想累積可重用工程經驗的個人開發者。

## HarnessMD/munder-difflin
- 連結：https://github.com/HarnessMD/munder-difflin（fork：https://github.com/ychu-git/munder-difflin）
- 來源：ychu-fork｜深度：README 已讀
- 定位：本機多 agent harness 桌面 app，以「辦公室」形式運行一隊 AI agent，使用者既有訂閱。
- 主要功能：雇用 agent 並給角色、面孔、模型，以白話交辦研究、寫作、分析、程式等工作；orchestrator 分派任務；十二種 engines（Claude、ChatGPT、Grok、Gemini 等 CLI 或 API／本機模型）；自主程度與預算控制、失控 circuit breaker。
- 架構/技術：TypeScript；介面型態為桌面 app，Classic 版以原始碼發布、需自行 build；agent、記憶、任務為使用者選定資料夾中的純檔案；API key 加密保存。
- 授權：MIT（原始碼）；README 補充：內建 pixel art 為第三方素材（Modern Interiors RPG Tileset），授權與程式碼不同；另有 Pro 版與 Telemetry 說明文件。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T07:50:26Z
- 優點：用既有訂閱、不另售模型存取；資料為本機純檔案可備份刪除；預算與自主控制設計。
- 限制/風險：需自行 build；telemetry 內容需查 TELEMETRY.md；多 agent 自主運行消耗訂閱額度；素材授權與程式碼授權不同、再散布需留意。
- 通用適用場景：想在本機以團隊形式編排多個 AI agent 的個人使用者。

## herdrdev/herdr
- 連結：https://github.com/herdrdev/herdr（fork：https://github.com/ychu-git/herdr）
- 來源：ychu-fork｜深度：README 已讀
- 定位：coding agent 的終端機 runtime，讓多個 agent session 持續運行與監控。
- 主要功能：detach 不中斷工作（背景 server 保持終端機，SSH 斷線可重連，server／機器重啟後還原版面並可 resume 支援的 agent session）；多台機器（本機＋SSH）同一視窗；每個 pane 標示 working／blocked／idle；agent 可經 CLI 與 socket API 驅動 herdr、互派任務。
- 架構/技術：Rust；介面型態為終端機多工器＋背景 server＋CLI／socket API＋agent skill。
- 授權：Apache-2.0；README 一致。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07T08:11:22Z
- 優點：專為 agent 工作流設計的狀態標示與 API；遠端與本機統一管理。
- 限制/風險：重啟後原始 process 不存活、僅還原版面與可 resume 的 session；README 未見明顯風險訊號。
- 通用適用場景：同時運行多個 coding agent、常以 SSH 遠端工作的開發者。

## hesamsheikh/awesome-openclaw-usecases
- 連結：https://github.com/hesamsheikh/awesome-openclaw-usecases（fork：https://github.com/ychu-git/awesome-openclaw-usecases）
- 來源：ychu-fork｜深度：README 已讀
- 定位：社群整理的 OpenClaw 真實使用案例清單（awesome list）。
- 主要功能：依類別整理案例：社群媒體（Reddit／YouTube digest）、創意建置、基礎設施與 DevOps、生產力、研究學習、財務交易等；每案例連結說明文件。
- 架構/技術：TSV 語言未標示；介面型態為文件清單／資料集。
- 授權：MIT；README 未見額外補充。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-03-24T14:54:56Z
- 優點：案例具體、分類清楚；README 明確警告所連社群 skill 未經維護者稽核、可能有嚴重安全漏洞，提醒查核權限與勿硬編金鑰。
- 限制/風險：所連第三方 skill 與相依未稽核，安全責任在使用者；清單內容可能過時；pushed 時間較早。
- 通用適用場景：想了解 OpenClaw 實際應用方式、尋找靈感的使用者。

## HKUDS/CLI-Anything
- 連結：https://github.com/HKUDS/CLI-Anything
- 來源：qwzx-star｜深度：README 已讀
- 定位：把各種軟體轉成 agent 可用的 CLI 的方法與工具，目標讓所有軟體 agent-native。
- 主要功能：CLI-Hub 瀏覽、安裝、管理社群建置的 CLI（`pip install cli-anything-hub`）；以 HARNESS.md 漸進揭露方法論（Phase 1–7）為目標軟體產生 CLI harness；示範涵蓋 CAD、3D 場景、圖表、遊戲、字幕等產出；社群貢獻與 wishlist 機制。
- 架構/技術：Python；介面型態為方法論＋產生器＋CLI hub；產生的 CLI 供 agent 以指令操作原本 GUI 軟體。
- 授權：Apache-2.0；README 徽章一致。
- 維護狀態：stars 76009、pushed 2026-11-20T10:05:15Z
- 優點：方法論文件化、社群 CLI 數量成長快；讓無 API 軟體也能被 agent 操作。
- 限制/風險：社群產生的 CLI 品質與安全不一，安裝前需審查；操作桌面軟體的自動化可能有誤操作風險；部分整合含使用追蹤 header（README 更新紀錄提及）。
- 通用適用場景：想讓 agent 操作既有桌面或專業軟體的開發者與研究者。

## humblemuzzu/dumbtv
- 連結：https://github.com/humblemuzzu/dumbtv
- 來源：ychu-star｜深度：README 已讀
- 定位：透過 ADB 移除 Fire TV 的廣告、追蹤與雜亂介面，無需 root，每步可還原，附開源主畫面。
- 主要功能：停用約 50 個 Amazon 套件（廣告、贊助內容、ACR 螢幕指紋、遙測、當機與用量上傳、實驗、更新催促），只停用不刪除；電視上以 personalDNSfilter 封鎖約 400 個 Amazon 遙測／廣告／更新主機；自選清理程度；保留使用者 app 與 HDMI 輸入。
- 架構/技術：Java（TSV）；介面型態為腳本／工具＋自有 home screen app；經 ADB 連接 Fire TV stick、Cube 或 Fire TV Edition 電視。
- 授權：NOASSERTION（TSV）；README 徽章標示 MIT。
- 維護狀態：stars 2435、pushed 2026-12-20T10:07:16Z
- 優點：可還原、無需 root；清理範圍與保留項目說明清楚；多台裝置實測回報。
- 限制/風險：需開啟 ADB 偵錯操作電視，停用系統套件與封鎖更新主機可能影響更新與部分服務；Amazon 韌體更新可能使設定失效或需重做；僅適用 Fire TV 系列。
- 通用適用場景：受 Fire TV 廣告與效能問題困擾的使用者。

## iv-org/invidious
- 連結：https://github.com/iv-org/invidious
- 來源：qwzx-star｜深度：README 已讀
- 定位：YouTube 的開源替代前端，可自架或使用公開 instance。
- 主要功能：無廣告、無追蹤、不需 JavaScript；訂閱獨立於 Google 帳號、新影片通知；音訊模式（含行動背景播放）；留言支援；訂閱與觀看歷史可與 YouTube、NewPipe、FreeTube 匯入匯出；多語言介面。
- 架構/技術：Crystal；介面型態為自架 web 服務（另有公開 instances 清單）；擴充功能與文件齊全。
- 授權：AGPL-3.0；README 連結 LICENSE，未見額外補充；無 CLA。
- 維護狀態：stars 26464、pushed 2026-12-25T20:43:28Z
- 優點：隱私導向、輕量；資料可攜（匯入匯出）；社群與翻譯活躍。
- 限制/風險：依賴 YouTube 後端介面，平台變更或封鎖可能使 instance 失效；自架需維運並面對平台條款與法律責任（README 含 Liability 段落）；公開 instance 信任程度不一。
- 通用適用場景：想以無追蹤方式觀看 YouTube、或自架影音前端的使用者。

## 相關筆記

- [[notes/ai-tools/repo-analysis-2026-12-27-overview|273 領 REPO 通用詳細解析總覽（2026-12-27 快照）]]
