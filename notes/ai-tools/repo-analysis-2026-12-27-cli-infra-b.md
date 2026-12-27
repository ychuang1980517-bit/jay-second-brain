---
title: REPO 詳細解析：CLI／Agent 編排／基礎設施（後半 52 領）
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

# 通用詳細解析 05：CLI／Agent 基礎設施（B 批）

- 主題：CLI 工具、agent 框架與編排、瀏覽器／桌面自動化、翻譯與語音工具、免費 LLM API 清單、awesome 清單等 repo 的客觀解析。
- 領數：52 領（assignments/5.tsv）。
- 快照日期：2026-12-27。stars、pushed_at、language、license、sources 均為該日 TSV 快照值；sources 含 ychu-fork 且 stars=0 者，該數字為 fork 快照值、不代表上游熱度，逐領註明。
- 深度標示說明：「README 已讀」表示已實際讀取上游 repo 的 README（定位、功能、安裝／介面、授權相關段落）；「深度：無 README/讀取失敗，僅 metadata」表示讀取失敗，內容僅依 TSV 欄位撰寫，不推測未記載的功能。README 內容為資料來源，其中宣稱的效能、節省比例、基準分數等均屬專案自述，未經本解析獨立驗證。
- 本檔為通用客觀解析，僅陳述各專案的定位、功能、架構、授權與風險事實。

## jgm/pandoc
- 連結：https://github.com/jgm/pandoc（fork：https://github.com/ychu-git/pandoc）
- 來源：ychu-fork｜深度：README 已讀
- 定位：通用標記語言轉換器，在數十種文件格式之間互轉。
- 主要功能：支援 Markdown、HTML、LaTeX、docx、odt、epub、pptx、Jupyter notebook、BibTeX／CSL JSON 等大量輸入格式；輸出格式同樣廣泛，含 PDF（經 LaTeX 等引擎）、docx、epub、HTML、投影片等；支援引用處理（citeproc）、範本、Lua filter 擴充轉換流程。
- 架構/技術：Haskell 函式庫兼 CLI 工具；以中介 AST（抽象語法樹）為核心，reader 解析、writer 輸出；各平台提供安裝包，文件在 pandoc.org。
- 授權：GPL-2.0；README 授權節說明程式碼為 GPL，文件與範本等另有條款（以 repo 內 COPYING 為準）。
- 維護狀態：stars 0、pushed 2026-10-07T07:45:10Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：格式覆蓋面極廣；函式庫與 CLI 雙介面；長期維護、文件完整。
- 限制/風險：GPL-2.0 copyleft，散布衍生程式需遵守授權；複雜版面（精確排版、追蹤修訂）轉換會有損耗；PDF 輸出需另裝 LaTeX 等引擎。
- 通用適用場景：文件格式互轉、出版流程、筆記與論文寫作工具鏈、批次文件處理。

## jimmysu0309/shinkansen
- 連結：https://github.com/jimmysu0309/shinkansen（fork：https://github.com/ychu-git/shinkansen）
- 來源：ychu-fork｜深度：README 已讀
- 定位：快速、私密的網頁、文件與影片字幕翻譯瀏覽器擴充功能，原地替換文字保留排版。
- 主要功能：網頁翻譯（單語覆蓋／雙語對照、懸停段落翻譯、三組快速鍵預設）；文件翻譯（PDF／EPUB／Word／TXT／Markdown／HTML／字幕檔）；YouTube／X／Google Drive 影片字幕翻譯與雙語對照；固定術語表、禁用詞、翻譯快取與費用計算、跨裝置用量（自架伺服器）。
- 架構/技術：JavaScript 瀏覽器擴充功能（Chrome／Firefox，另有 macOS／iOS App）；三翻譯引擎——Google Gemini（自備 API Key）、Google Translate 非官方免費端點、OpenAI 相容自訂模型（含 Anthropic 端點）；簡繁互轉用內建 OpenCC 本地字典；設定與快取留本機，請求由瀏覽器直送所選翻譯服務。
- 授權：TSV 為 NOASSERTION；README 明載 Elastic License 2.0（ELv2）——可查看、學習、修改、自用，但不得把本專案或改寫版包成服務販售；第三方元件（PDF.js、pdf-lib 等）各有授權，見 THIRD-PARTY-NOTICES。
- 維護狀態：stars 0、pushed 2026-10-07T08:09:46Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：隱私設計明確（不經第三方伺服器）；功能面完整（網頁／文件／字幕）；繁體中文與台灣用詞處理細緻。
- 限制/風險：ELv2 非 OSI 開源授權，商業服務化受限；Gemini／自訂模型需自備 API Key 並付費；Google Translate 走非官方端點，穩定性與條款風險自負；翻譯內容會送往所選外部服務。
- 通用適用場景：需要保留排版的網頁閱讀翻譯、文件與字幕翻譯、重視資料不經中介伺服器的使用者。

## jtig37/free-llm-api-resources
- 連結：https://github.com/jtig37/free-llm-api-resources（fork：https://github.com/ychu-git/free-llm-api-resources）
- 來源：ychu-fork｜深度：README 已讀
- 定位：免費 LLM API 資源清單，整理各供應商的免費額度與試用 credits。
- 主要功能：以表格列出免費供應商（Groq、OpenRouter、Google AI Studio 等）的模型與速率／每日上限；另列提供試用 credits 的供應商；明言排除逆向工程聊天機器人等非正當服務。
- 架構/技術：Python（TSV 語言欄）；本體為 README 清單文件，無程式介面。
- 授權：未標示；README 未見授權補充。
- 維護狀態：stars 0、pushed 2026-06-01T00:56:46Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：額度數字具體（請求／token 上限）；明確排除非正當逆向服務。
- 限制/風險：無授權標示，再利用權利不明；免費額度與模型清單變動快，表內多為舊世代模型，引用前需向供應商核對現況；pushed 日期距快照約半年。
- 通用適用場景：尋找免費 LLM 推論額度、比較供應商免費層的開發者。

## Kaggle/kaggle-cli
- 連結：https://github.com/Kaggle/kaggle-cli
- 來源：ychu-star｜深度：README 已讀
- 定位：Kaggle 官方 CLI，在終端機操作競賽、資料集、模型與 notebook。
- 主要功能：列出競賽、下載競賽資料、提交參賽結果；資料集與模型的列出／建立／更新／下載／刪除；kernels（notebooks）的列出／執行／下載程式與輸出；瀏覽討論區；另有主辦競賽的端到端指令（init／create／pages／launch 等）。
- 架構/技術：Python，pip 安裝（`pip install kaggle`）；底層依賴 kagglesdk 函式庫；開發用 hatch 管理。
- 授權：Apache-2.0，README 授權節一致。
- 維護狀態：stars 7783、pushed 2026-12-25T21:32:51Z（2026-12-27 快照）
- 優點：官方維護；競賽、資料、模型、notebook 一站式操作；適合腳本化與自動化。
- 限制/風險：需 Kaggle 帳號與 API 憑證；功能綁定 Kaggle 平台；整合測試直接呼叫 kaggle.com 伺服器。
- 通用適用場景：Kaggle 參賽者、資料科學工作流程自動化、批次下載資料集。

## koala73/worldmonitor
- 連結：https://github.com/koala73/worldmonitor（fork：https://github.com/ychu-git/worldmonitor）
- 來源：ychu-fork｜深度：README 已讀
- 定位：即時全球情勢儀表板，整合 AI 新聞彙整、地緣政治監測與基礎設施追蹤於單一地圖介面。
- 主要功能：衝突、海事、航空、市場、網路、氣候等即時圖層；多版本儀表板（全球／科技／金融／大宗商品／能源等）；免費託管版與 Pro 版（AI 分析師、排程摘要與警報、較高 MCP 上限）；程式化存取（CLI、Python／Ruby／Go SDK、MCP）；可自架。
- 架構/技術：TypeScript（Vanilla TS＋Vite、globe.gl／Three.js、deck.gl／MapLibre GL）；桌面版 Tauri 2（Rust）＋Node sidecar；AI 用 Ollama／OpenRouter 與瀏覽器端 Transformers.js；Protocol Buffers API 合約；Vercel Edge Functions、Railway relay、Redis 快取部署。
- 授權：AGPL-3.0；README 明載 AGPL-3.0-only，商業使用須遵守 copyleft 與原始碼提供義務，私有原始碼專有使用或官方品牌權需另行商業／商標許可。
- 維護狀態：stars 0、pushed 2026-10-07T07:51:22Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：資料圖層與存取介面（Web／桌面／CLI／SDK／MCP）齊全；可自架、免註冊試用託管版。
- 限制/風險：AGPL copyleft 義務較強；即時資料品質取決於外部 OSINT 與新聞來源；自架需自備多個資料來源與 AI 服務的金鑰與成本；README 記載曾有 IPC 與憑證注入相關安全揭露，桌面版信任邊界需留意。
- 通用適用場景：地緣政治與全球情勢監測、新聞彙整儀表板、OSINT 資料整合研究。

## langchain-ai/langchain
- 連結：https://github.com/langchain-ai/langchain（fork：https://github.com/ychu-git/langchain）
- 來源：ychu-fork｜深度：README 已讀
- 定位：建構 agent 與 LLM 應用的 Python 框架（agent engineering platform）。
- 主要功能：以可互通元件串接模型、工具與第三方整合；標準介面切換 chat／embedding 模型供應商；生態系含 LangGraph（agent 編排）、Deep Agents（高階 agent 套件）、LangSmith（評估、可觀測性、除錯與部署）。
- 架構/技術：Python 函式庫，`uv add langchain` 安裝；另有 LangChain.js 對應 JS/TS 版；模組化元件架構，可由高階 chain 到低階元件分層使用。
- 授權：MIT；README 未見額外授權限制（LangSmith 等雲端服務另有條款）。
- 維護狀態：stars 0、pushed 2026-10-07T08:08:20Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：整合生態龐大；供應商切換成本低；文件、課程與社群資源多。
- 限制/風險：抽象層多、API 演進快，升級需注意相容性；實際推論需自備模型供應商金鑰與費用；進階可觀測與部署功能導向自家雲端服務。
- 通用適用場景：LLM 應用與 agent 開發、快速原型到生產部署、需要多供應商整合的團隊。

## lettucebo/SayIt
- 連結：https://github.com/lettucebo/SayIt
- 來源：ychu-star｜深度：README 已讀
- 定位：桌面語音輸入工具，按住熱鍵說話、放開即轉錄潤飾並貼上游標處。
- 主要功能：Groq Whisper 轉錄後由 Groq LLM 潤飾成繁體中文書面語（去贅詞、重組句子、補標點）；全域熱鍵（Hold／Toggle 兩模式）；自訂詞彙表；歷史紀錄與用量統計 Dashboard。
- 架構/技術：TypeScript；Tauri v2（Rust 後端：全域熱鍵、剪貼簿、錄音）＋Vue 3 前端；macOS（Apple Silicon／Intel）與 Windows 安裝檔；可選 Azure OpenAI／Microsoft Foundry，支援 API Key、Entra ID secret 與 Entra ID 登入三種驗證。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 1、pushed 2026-12-15T11:55:22Z（2026-12-27 快照）
- 優點：流程極簡（設定金鑰即可用）；輸出直接是潤飾後文字；支援企業 Entra ID 登入免長效 secret。
- 限制/風險：需 Groq API Key（或 Azure 資源），語音內容送往外部 API 處理；Windows 安裝檔未簽章，SmartScreen 會警告（README 附 sha256 可驗證）；stars 極少，社群驗證有限。
- 通用適用場景：繁體中文語音輸入、寫作與訊息回覆的口述輸入。

## localsend/localsend
- 連結：https://github.com/localsend/localsend
- 來源：ychu-star｜深度：README 已讀
- 定位：開源跨平台 AirDrop 替代品，經區域網路安全分享檔案與訊息，不需網際網路。
- 主要功能：裝置間檔案與訊息傳送；REST API＋HTTPS 加密通訊；不依賴第三方伺服器；另提供 CLI；多平台下載（Windows／macOS／Linux／Android／iOS／Fire OS）與各套件管理員安裝。
- 架構/技術：Dart（Flutter）；區域網路裝置發現與 HTTPS 傳輸；無自動更新機制，README 建議經應用商店或套件管理員安裝以取得更新。
- 授權：Apache-2.0；README 未見授權補充限制。
- 維護狀態：stars 106612、pushed 2026-12-25T20:56:49Z（2026-12-27 快照）
- 優點：跨平台覆蓋完整；不經雲端、離線可用；社群規模大、翻譯貢獻活躍。
- 限制/風險：限同一區域網路（VPN 可能阻擋裝置發現）；無自動更新，版本需自行留意；裝置不可見時需手動輸入 IP 等疑難排解。
- 通用適用場景：跨裝置近距離傳檔、無網路環境分享、不想經雲端中轉的檔案交換。

## lucasmarkes/hairline
- 連結：https://github.com/lucasmarkes/hairline
- 來源：qwzx-star｜深度：README 已讀
- 定位：33 個會回應指標位置的等角線條圖形元件，供 React 與任何 DOM 環境使用。
- 主要功能：多種互動圖形（卡片托盤、地形柱體、爆炸視圖、點陣、鍵盤、電梯等），指標移動即時變形；intensity 參數控制反應強度；主題（theme）支援；可自製圖形。
- 架構/技術：TypeScript，npm 套件 `@lucasmarkes/hairline`；零依賴、ESM only；React 18+ 為 optional peer（僅 React 入口需要）；亦可經 shadcn registry 安裝；圖形填滿父元素寬度、5:4 比例。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 5429、pushed 2026-11-13T20:50:40Z（2026-12-27 快照）
- 優點：零依賴、介面小（update／destroy）；React 與 vanilla DOM 雙入口；有線上 demo 可調參數預覽。
- 限制/風險：ESM only，舊工具鏈需調整；屬裝飾性視覺元件，需自行評估效能與無障礙（動態圖形）影響。
- 通用適用場景：網站 hero 區塊、產品頁互動視覺、設計系統的裝飾元件。

## mengxi-ream/read-frog
- 連結：https://github.com/mengxi-ream/read-frog（fork：https://github.com/ychu-git/read-frog）
- 來源：ychu-fork｜深度：README 已讀
- 定位：AI 語言學習瀏覽器擴充功能，沉浸式翻譯的開源替代方案，結合生字卡與間隔重複。
- 主要功能：網頁雙語／僅譯文翻譯、選取翻譯、詞彙標註、上下文感知翻譯；YouTube／X／Netflix 字幕翻譯；PDF／EPUB 翻譯；自訂 AI Actions；生字儲存為 flashcards 以 FSRS 排程複習；TTS 朗讀；支援 20+ AI 供應商。
- 架構/技術：TypeScript 瀏覽器擴充功能（Chrome／Edge／Firefox 商店上架）；翻譯與 AI 功能經使用者選定的供應商 API。
- 授權：GPL-3.0；README 明載雙授權——GPLv3 與商業授權並行，貢獻者授權條款見 CONTRIBUTING。
- 維護狀態：stars 0、pushed 2026-10-07T07:46:32Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：翻譯與語言學習（生字卡、FSRS）整合；供應商選擇多；多語 README 與文件站完整。
- 限制/風險：GPLv3 copyleft，閉源商業使用需商業授權；AI 功能需自備供應商金鑰，頁面內容送往外部 API；字幕翻譯依賴各平台頁面結構。
- 通用適用場景：外語閱讀學習、沉浸式翻譯、生字累積與複習流程。

## microsoft/copilot-sdk
- 連結：https://github.com/microsoft/copilot-sdk（fork：https://github.com/ychu-git/copilot-sdk）
- 來源：ychu-fork｜深度：README 已讀
- 定位：將 Copilot agent 引擎嵌入應用程式的多語言 SDK（GitHub Copilot SDK 轉型為 Microsoft Copilot SDK 中）。
- 主要功能：在 Python、TypeScript、Go、.NET、Java、Rust 中以程式呼叫 Copilot 的 agent runtime（規劃、工具呼叫、檔案編輯）；支援自訂 agent、skills 與工具；可攜式 elicitation schemas；Agent Finder Skill 安裝 API。
- 架構/技術：TypeScript（TSV 語言欄）為主的多語言 SDK monorepo；底層為 Copilot CLI 同一引擎的原生 runtime，各語言套件以 npm／PyPI／NuGet／Go modules／crates.io／Maven 發布；驗證方式含 GitHub 登入 OAuth、OAuth GitHub App token、環境變數 token，或 BYOK 自備供應商金鑰。
- 授權：MIT；README 未見額外授權限制，但服務使用受 Copilot 訂閱與計費條款約束。
- 維護狀態：stars 0、pushed 2026-10-07T07:24:08Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：官方 agent runtime 直接嵌入、免自建編排；語言覆蓋廣；BYOK 可免 GitHub 驗證使用自有金鑰。
- 限制/風險：非 BYOK 時需 GitHub Copilot 訂閱，prompt 計入用量額度計費；BYOK 僅支援金鑰驗證，不支援 Entra ID／managed identity；專案正值組織與命名遷移期，套件名與文件可能變動；社群非官方 SDK 不受支援。
- 通用適用場景：把 coding agent 能力嵌入自家產品、內部工具與服務的開發團隊。

## microsoft/coreutils
- 連結：https://github.com/microsoft/coreutils（fork：https://github.com/ychu-git/coreutils）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Windows 版 UNIX core utilities，微軟維護的 uutils 打包，讓 Linux／macOS／WSL 的指令與管線在 Windows 原生運作。
- 主要功能：coreutils＋findutils＋grep 打包為單一 multi-call binary；指令、旗標與管線行為與 UNIX 一致；`coreutils-manager` 可停用個別工具；支援自訂 alias。
- 架構/技術：Rust（uutils 上游）；WinGet 安裝（`winget install Microsoft.Coreutils`）或 GitHub Release；需 PowerShell 7.4+（建議 7.6+）；專案狀態為 preview。
- 授權：MIT；README 未見授權補充。
- 維護狀態：stars 0、pushed 2026-10-07T07:47:24Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：跨平台腳本免翻譯；微軟維護打包；單一 binary 部署簡單。
- 限制/風險：preview 階段；部分指令與 CMD／PowerShell 內建同名衝突，實際執行者取決於 PATH 與 alias；少數工具因 Windows 無訊號機制等原因未提供（如 kill、dir、expand）；PowerShell alias 有二進位串流相容性警告。
- 通用適用場景：Windows 開發環境、跨平台腳本維護、從 Linux／WSL 遷移工作流程者。

## microsoft/CUAWright
- 連結：https://github.com/microsoft/CUAWright
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：把 coding 模型變成瀏覽器與桌面 agent 的框架（原 Webwright），以終端機為介面自動化瀏覽器與桌面應用。
- 主要功能：瀏覽器任務自動化並產出可重用 Playwright 腳本；Ubuntu VM 中執行桌面任務與 OSWorld-V2 基準重現；Skill Factory——每次解題留下參數化、已驗證、可獨立重跑（免模型）的程式技能；Task2UI 把結果渲染成 HTML 應用；Claude Code／Codex plugin 與 Hermes skill 整合。
- 架構/技術：Python；Playwright 瀏覽器環境；支援 OpenAI／Anthropic／OpenRouter 後端；CLI（`cuawright web`／`cuawright desktop`），舊 `webwright` 指令與 import 保持相容；附論文（arXiv）與專案頁。
- 授權：MIT；README 未見授權補充限制。
- 維護狀態：stars 6136、pushed 2026-10-27T03:03:47Z（2026-12-27 快照）
- 優點：解題產出可重用腳本而非一次性操作；瀏覽器與桌面雙場景；基準成績有公開數據（專案自述）。
- 限制/風險：需模型 API 金鑰與費用；桌面模式需 Ubuntu VM 環境；自動化真實網站受目標站條款與反自動化機制約束；專案更名不久，文件與指令處於過渡期。
- 通用適用場景：網頁自動化研究、computer-use agent 評測、把重複瀏覽器流程沉澱為腳本。

## microsoft/mxc
- 連結：https://github.com/microsoft/mxc（fork：https://github.com/ychu-git/mxc）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Microsoft eXecution Container，跨平台沙箱程式碼執行系統，在 Windows／Linux／macOS 隔離執行不受信任程式碼（模型輸出、plugin、工具）。
- 主要功能：多種 containment 後端（ProcessContainer、Windows Sandbox、LXC、Bubblewrap、Seatbelt、MicroVM、Hyperlight、IsolationSession、WSLC）；政策驅動沙箱——檔案系統（唯讀／讀寫／拒絕路徑）、網路（proxy、外連控制、主機過濾）、UI（剪貼簿、顯示、GUI）政策；容器生命週期操作（provision／start／execute／stop／deprovision）；存取拒絕診斷工具（debug／audit 模式）。
- 架構/技術：Rust 核心；Rust／.NET／Node 型別 SDK，JSON 版控設定；以 SDK 形式嵌入應用程式（in-process），非獨立服務；各平台預設後端不同，部分後端標示 experimental。
- 授權：MIT（TSV）；README 授權節指向 LICENSE.md，未見額外限制。
- 維護狀態：stars 0、pushed 2026-10-10T00:17:30Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：單一政策模型跨三平台多後端；專為 agent／plugin 不受信任程式碼設計；型別化 SDK 與診斷工具齊全。
- 限制/風險：合格 Windows build 會送 Required 診斷遙測至 Microsoft（四類執行事件，無需使用者同意、管理政策不阻擋；本機 debug build 不路由，README 有揭露）；部分後端為 experimental 且有平台／架構限制（如 MicroVM 僅 Windows x64）；沙箱相容性問題需逐應用除錯。
- 通用適用場景：agent 工具執行隔離、plugin 系統、執行模型產出程式碼的產品。

## microsoft/playwright
- 連結：https://github.com/microsoft/playwright
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：網頁測試與自動化框架，單一 API 驅動 Chromium、Firefox 與 WebKit。
- 主要功能：Playwright Test 端到端測試執行器（自動等待、web-first 斷言、平行執行、瀏覽器 context 隔離、登入狀態重用）；Playwright CLI 供 coding agent 使用；Playwright MCP 供 LLM agent 自動化；Playwright Library 腳本自動化；VS Code 擴充功能。
- 架構/技術：TypeScript 為主，另有多語言綁定；npm 安裝，需下載瀏覽器 binary；locator 以使用者可見語意定位元素（role／label／text）。
- 授權：Apache-2.0；README 未見授權補充限制。
- 維護狀態：stars 103562、pushed 2026-12-26T21:11:25Z（2026-12-27 快照）
- 優點：三引擎單一 API；測試、CLI、MCP、函式庫多入口；文件與生態成熟。
- 限制/風險：瀏覽器 binary 體積與下載成本；自動化登入狀態檔（storageState）含憑證性質，需妥善保管；用於爬取或自動化第三方網站時受其條款約束。
- 通用適用場景：E2E 測試、瀏覽器自動化、agent 的瀏覽器工具層。

## microsoft/TokenEconomizer
- 連結：https://github.com/microsoft/TokenEconomizer
- 來源：ychu-star｜深度：README 已讀
- 定位：以經驗驅動的黑箱成本控制工具，降低 coding agent 在常用 repo 中的執行成本，不改 agent 本身。
- 主要功能：Micro-skills——從歷史 session 學習 repo 事實（建置步驟、正確指令拼寫、環境變數等），經多次確認後於 session 開頭提示、被推翻時移除；Tool pruning——長期未用工具不再載入其定義，減少每請求 token；Failure-loop intervention——turn 卡在重複失敗時由 judge 模型判定並給予轉向提示；附實驗重現說明與論文。
- 架構/技術：Python；透過 agent 自身設定運作（工具修剪、session 提示注入）；README 報告 SWE-Bench 測量：五種 agent–model 組合平均成本降 18.4–30.9%（專案自述數據）。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 9728、pushed 2026-12-18T23:52:36Z（2026-12-27 快照）
- 優點：不需改 agent 即可降本；機制可解釋（事實確認／移除規則明確）；有論文與重現材料。
- 限制/風險：需累積多個 session 經驗才生效；judge 與事實萃取本身消耗模型呼叫；效果數據來自特定基準與組合，遷移到其他 repo／agent 未必相同；會修改 agent 設定（工具載入），需留意副作用。
- 通用適用場景：長期在同一 repo 使用 coding agent、關注 token 成本的團隊與研究者。

## microsoft/WindowsDeveloperConfig
- 連結：https://github.com/microsoft/WindowsDeveloperConfig
- 來源：ychu-star｜深度：README 已讀
- 定位：Windows 開發機的一鍵 opinionated 設定，冪等且經 CI 測試。
- 主要功能：Windows Dev Config（Standard／Full 兩級：開發工具、Windows 設定、WSL＋Ubuntu，含重啟後自動續跑）；WSL Comfort（zsh／bash、Starship、現代 CLI 工具、終端主題）；Workloads（單一語言／工具鏈安裝）；AI tooling（依 GPU 的 PyTorch、Ollama／llama.cpp／Foundry Local）。
- 架構/技術：PowerShell；以遠端腳本一指令執行（irm … | iex 形式），免先 clone 或安裝；安裝內容含 Windows Terminal、PowerShell 7、Git、GitHub CLI、VS Code、.NET SDK、Python＋uv、Node＋nvm、Coreutils for Windows、PowerToys 等。
- 授權：MIT（TSV）；README 未見授權補充。
- 維護狀態：stars 3663、pushed 2026-12-19T01:05:39Z（2026-12-27 快照）
- 優點：新機設定時間大幅縮短；冪等可重跑；各設定附還原與疑難排解文件。
- 限制/風險：遠端腳本直接執行（pipe to iex）需信任來源；會改大量系統設定，Full 版啟用 Developer Mode、Sudo、遠端桌面與防火牆設定，安全影響需評估；WSL 安裝可能重啟電腦；opinionated 選擇未必符合所有人習慣。
- 通用適用場景：新 Windows 開發機建置、團隊開發環境標準化、WSL 環境美化。

## milind-soni/OpenMausBot
- 連結：https://github.com/milind-soni/OpenMausBot
- 來源：ychu-star｜深度：README 已讀
- 定位：開源的 Grok Bot 替代品，在聊天 App 中管理一支自有 AI bot 團隊，每隻 bot 是真實 agent。
- 主要功能：每隻 bot 自選模型（Claude／Codex 本地執行）、自有雲端電腦（VM）、自有連接應用；bot 行動前請求批准；以聊天聯絡人方式管理 bot 與頻道；一鍵匯入 Markdown 定義的完整團隊；分享 bot 或部門；語音對話；排程與 webhook 觸發；MCP 編排、終端機聊天、腳本／CI 執行與嵌入自家 App。
- 架構/技術：TypeScript；桌面 App（macOS 簽章公證 .dmg、Windows 安裝檔、Ubuntu .deb／AppImage beta、Fedora .rpm），亦可終端機／伺服器部署；local-first、自帶模型與金鑰；可選 Hindsight 長期記憶整合。
- 授權：Apache-2.0；README 補充：`enterprise/` 目錄為 source-available 自有授權，移除該目錄即為開源版；打包的 Cua Driver 元件保留其上游授權（MIT、SIL OFL 1.1、MPL-2.0 等），附 notices 與 SBOM。
- 維護狀態：stars 33394、pushed 2026-12-26T23:30:07Z（2026-12-27 快照）
- 優點：bot 團隊管理介面完整（批准、頻道、分享）；跨平台桌面與伺服器雙部署；隱私開關文件化（Off the grid、遙測可關）。
- 限制/風險：匿名使用資料與每日 check-in 預設開啟（可關，README 有揭露）；enterprise 目錄非開源授權；需自備模型訂閱／金鑰與雲端電腦成本；與 xAI／Meta／OpenAI／Manus 無隸屬關係（README 聲明）。
- 通用適用場景：個人或小團隊的多 agent 協作、需要 bot 各自有電腦與連接應用的工作流。

## mnfst/awesome-free-llm-apis
- 連結：https://github.com/mnfst/awesome-free-llm-apis（fork：https://github.com/ychu-git/awesome-free-llm-apis）
- 來源：ychu-fork｜深度：README 已讀
- 定位：具永久免費層的 LLM API 清單，聚焦文字推論。
- 主要功能：分 Provider APIs 與 Inference providers 兩類，逐家列免費額度、模型與 API Key 申請連結（多為 OpenAI 相容端點，註明原生與相容 base URL 可能不同）；附名詞表（Glossary）；附 agent skill 供 agent 查用清單。
- 架構/技術：JavaScript（TSV 語言欄）；本體為 README 清單文件，連結經 go.manifest.build 轉址；與 manifest.build 服務（可靠 agent 平台）相關聯，README 有贊助商區塊。
- 授權：CC0-1.0；README 未見授權補充。
- 維護狀態：stars 0、pushed 2026-10-07T07:44:55Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：只收「永久免費」而非短期試用，篩選標準明確；直達各家金鑰申請頁；CC0 可自由再利用。
- 限制/風險：免費層政策變動快，需向供應商核對；含贊助與自家服務推廣，列入標準與排序可能受商業關係影響；連結經第三方轉址。
- 通用適用場景：尋找長期免費 LLM API、agent 免費推論後端選型、額度比較。

## monid-ai/monid
- 連結：https://github.com/monid-ai/monid
- 來源：qwzx-star｜深度：README 已讀
- 定位：「agent 工具的 OpenRouter」——單一 base URL 與金鑰，讓 agent 存取跨供應商的工具目錄；本 repo 是其 connector 層框架。
- 主要功能：宣稱 2,000+ 工具、72+ 供應商（網頁搜尋與擷取、人員／公司資料豐富化、社群平台、評論與市場資料、影音圖像生成）；discover 依任務即時排序候選端點，附價格、健康狀態與 p50／p95 延遲；逐次呼叫計量計費（固定費／依結果數／依單位），供應商錯誤等情形結算為零；connector 以宣告式定義，新增供應商走 PR。
- 架構/技術：TypeScript；connector 框架定義呼叫方式、輸入 schema、回傳與用量模型；引擎在原始回應上結算計費；平台服務在 monid.ai，文件與工具目錄另有網站。
- 授權：MIT，README 授權節一致；平台服務使用另受其條款與計費約束。
- 維護狀態：stars 5518、pushed 2026-12-25T01:50:18Z（2026-12-27 快照）
- 優點：工具選型與計費模型宣告化、可稽核；即時依價格／延遲選端點；新增供應商流程開放。
- 限制/風險：實際工具存取需平台帳號與付費計量，資料經第三方平台轉送；工具品質與合法性取決於各上游供應商（如社群資料擷取類）；README 含引導 agent 自行抓取外部 skill 檔的文字，使用者應自行審閱該外部內容再決定是否使用。
- 通用適用場景：agent 需要多種外部工具 API、想統一金鑰與計費的開發者；API 供應商上架工具目錄。

## nick1ee/ZeroType
- 連結：https://github.com/nick1ee/ZeroType
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：繁體中文語音輸入工具，自備 API Key、處理邏輯開源透明，針對台灣中英混用語境優化。
- 主要功能：全域快捷鍵錄音（預設 Option+Space）與浮動音波 overlay；OpenAI（gpt-4o-transcribe）與 Google Gemini 雙轉錄後端，支援 OpenAI 相容自訂 endpoint；結果自動貼至游標處；繁中提示詞優化（晶晶體保留英文、去填充詞、口誤修正偵測、智慧標點、自動條列、格式口語還原、空白錄音保護）；自訂字典；歷史紀錄與花費統計；最長錄音時間設定。
- 架構/技術：Dart（Flutter 3.x）；README 系統需求為 macOS 11.0+（TSV 描述另提 Windows，以 README 為準）；需麥克風與輔助使用（Accessibility）權限以模擬貼上。
- 授權：TSV 未標示；README 授權節明載 MIT。
- 維護狀態：stars 52、pushed 2026-03-02T11:15:03Z（2026-12-27 快照）
- 優點：繁中／台灣語境處理細節多；後端可換、自備金鑰；提示詞公開可自訂。
- 限制/風險：語音送往 OpenAI／Gemini 等外部 API；需輔助使用權限（可模擬鍵盤輸入的敏感權限）；pushed 距快照逾九個月，維護節奏較慢；README 下載連結仍為範本佔位路徑（your-username），文件未完全更新。
- 通用適用場景：台灣繁體中文語音輸入、中英混雜口述寫作。

## NirDiamant/GenAI_Agents
- 連結：https://github.com/NirDiamant/GenAI_Agents
- 來源：ychu-star｜深度：README 已讀
- 定位：生成式 AI agent 教學與實作的綜合 repo，從基礎對話 bot 到複雜多 agent 系統。
- 主要功能：宣稱 64 篇教學（持續增加），涵蓋 2026 核心模式、初學者 agent、框架教學、教育研究、商業專業等分類；每篇含 Overview 與 Implementation；另有配套書籍《AI Agents Made Simple》推廣。
- 架構/技術：Jupyter Notebook 為主；各教學獨立實作，使用不同框架與模型 API。
- 授權：TSV 為 NOASSERTION；README 明載自訂非商業授權（custom non-commercial license），詳見 LICENSE 檔。
- 維護狀態：stars 25406、pushed 2026-11-24T09:20:28Z（2026-12-27 快照）
- 優點：主題覆蓋廣、由淺入深分類清楚；每篇有可執行實作。
- 限制/風險：非商業授權，商業再利用受限；教學程式碼品質與相依版本參差，執行需自備各模型 API 金鑰；含書籍與贊助推廣連結（部分經追蹤轉址）。
- 通用適用場景：學習 agent 設計模式、教學材料、快速查閱某種 agent 架構的範例實作。

## NVIDIA/NemoClaw
- 連結：https://github.com/NVIDIA/NemoClaw（fork：https://github.com/ychu-git/NemoClaw）
- 來源：ychu-fork｜深度：README 已讀
- 定位：在 NVIDIA OpenShell 沙箱中更安全地執行 OpenClaw 等 agent，附受管理推論；以 YAML 描述 agent 部署（Agent Configs）。
- 主要功能：YAML 設定 agent、模型、工具與網路存取，經 CLI 預覽並套用部署變更；沙箱中部署 OpenClaw 或 Hermes；連接託管端點或自管 vLLM／Ollama／llama.cpp 推論；載入 skill 資料夾與 MCP server；網路政策與 API 憑證經 OpenShell 路由；掛載儲存持久化檔案。
- 架構/技術：TypeScript（TSV 語言欄），另有 Rust SDK；CLI 安裝器支援 Linux 與 Apple silicon macOS，Windows 需 WSL2 Ubuntu（原生 Windows 安裝器無法完成本機 Docker 首次回覆，README 明載）；社群 recipes 與遷移文件（v0 → Agent Configs）。
- 授權：Apache-2.0；README 補充 vendored crates（tf-provider、openshell-sdk）同為 Apache-2.0 並附來源聲明與第三方授權。
- 維護狀態：stars 0、pushed 2026-10-07T07:22:12Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：沙箱、網路政策與憑證路由一體化；宣告式部署可預覽差異；推論後端選擇多。
- 限制/風險：平台限制明確（Windows 需 WSL2）；綁定 OpenShell 生態與 NVIDIA 文件體系；版本遷移期（v0 與 Agent Configs 並存）需留意相容性；託管推論涉及外部服務與費用。
- 通用適用場景：需要沙箱隔離的 agent 部署、企業內 agent 運行環境、OpenClaw／Hermes 的受控執行。

## open-gsd/gsd-core
- 連結：https://github.com/open-gsd/gsd-core（fork：https://github.com/ychu-git/gsd-core）
- 來源：ychu-fork｜深度：README 已讀
- 定位：輕量 meta-prompting、context engineering 與規格驅動開發系統，供多種 AI coding agent 使用。
- 主要功能：五步階段迴圈——Discuss（先定實作決策）、Plan（研究、拆解、驗證計畫能塞進新 context）、Execute（平行波次執行，每個 executor 全新 200k context）、Verify（診斷修復）、Ship（開 PR、封存階段）；對抗 context rot（context 填滿後品質衰退）。
- 架構/技術：JavaScript；npm 安裝器（`npx @opengsd/gsd-core@latest`）依 runtime（Claude Code、OpenCode、Antigravity CLI、Kimi CLI、Kilo、Codex、Copilot、Cursor、Windsurf 等）與全域／本地安裝；README 強調須用安裝器、勿直接複製 agents／commands 檔案。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 0、pushed 2026-10-08T14:37:28Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：跨多種 coding agent runtime；流程紀律明確（先討論後計畫、驗證才交付）；文件分教學／操作指南／解釋層次。
- 限制/風險：流程較重，小任務成本可能高於直接提示；效果取決於底層 agent 與模型額度；安裝器會寫入各 runtime 設定目錄。
- 通用適用場景：以 AI coding agent 推進中大型專案、需要階段化規劃與驗證紀律的團隊。

## openai/codex
- 連結：https://github.com/openai/codex（fork：https://github.com/ychu-git/codex）
- 來源：ychu-fork｜深度：README 已讀
- 定位：OpenAI 的本地 coding agent，在終端機執行（Codex CLI）。
- 主要功能：終端機中以自然語言交辦程式任務；另有 IDE 擴充（VS Code／Cursor／Windsurf）、桌面 App 與雲端 Codex Web 等同家族入口；可用 ChatGPT 方案登入或 API Key 使用。
- 架構/技術：Rust；安裝管道含官方安裝腳本、npm（`@openai/codex`）、Homebrew cask 與 GitHub Release binary（macOS／Linux 各架構）。
- 授權：Apache-2.0，README 授權節一致；模型服務使用受 OpenAI 條款與方案約束。
- 維護狀態：stars 0、pushed 2026-10-07T08:11:52Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：官方維護、安裝管道多；與 ChatGPT 方案整合；本地執行、專案檔案不需先上傳雲端工作區。
- 限制/風險：需 ChatGPT 付費方案或 API Key 費用；agent 具本地檔案與指令執行能力，權限模式需謹慎設定；安裝腳本為遠端下載執行形式。
- 通用適用場景：終端機導向的 AI 輔助開發、程式碼修改與除錯。

## openai/codex-security
- 連結：https://github.com/openai/codex-security（fork：https://github.com/ychu-git/codex-security）
- 來源：ychu-fork｜深度：README 已讀
- 定位：開源應用程式安全 harness，用於尋找、驗證與修復程式碼漏洞。
- 主要功能：CLI 掃描 repo（指定路徑、排除路徑、diff 範圍、deep 模式）；產出 Markdown 報告與掃描範圍 manifest；TypeScript SDK 嵌入 CI 或自家工具；GitHub Actions 每週掃描 workflow；Codex 內 security workflow 與 plugin；可產生／更新 SECURITY.md；支援多種推論供應商。
- 架構/技術：TypeScript；npm 套件 `@openai/codex-security`；需 Node.js 22.13+／24／26 與 Python 3.10+；CLI 指令為 `cs`（login／scan）。
- 授權：Apache-2.0（TSV）；README 未見授權補充限制，推論服務費用另計。
- 維護狀態：stars 0、pushed 2026-10-07T07:39:47Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：掃描、驗證、修復一體；CLI／SDK／CI／Codex 多入口；報告附證據與覆蓋限制。
- 限制/風險：需登入或 OpenAI API Key 並付推論費用；報告與 log 可能含原始碼、憑證與漏洞細節，分享前須審閱（README 明載）；AI 掃描結果需人工複核，不能取代完整安全審查。
- 通用適用場景：repo 安全掃描、CI 安全檢查、漏洞修復工作流。

## openchamber/openchamber
- 連結：https://github.com/openchamber/openchamber（fork：https://github.com/ychu-git/openchamber）
- 來源：ychu-fork｜深度：README 已讀
- 定位：coding agent 的工作環境（Agentic Development Environment），以 OpenCode 為 agent 引擎，可協調單一或數十個 agent。
- 主要功能：Lead agent 指揮其他 agent 並檢查成果；Session Goals 持續推進至完成／受阻／上限，關閉 App 後仍可繼續；Multi-run 同任務跑至多五個模型（各自 session／worktree）並可 Fusion 合併；Changes Walkthrough 以 AI 導覽大型 diff；內建瀏覽器檢視執行中 App；GitHub issue 到 PR 的上下文整合；跨裝置接續、私有遠端存取、排程重複工作。
- 架構/技術：TypeScript；桌面 App（macOS／Windows／Linux，內含 OpenCode）、Web／PWA（CLI 啟動）、VS Code 擴充、iOS／Android；可連接本地 Claude Code CLI；Docker 部署；自架 reverse proxy 文件。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 0、pushed 2026-10-13T00:22:22Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：多 agent 協調與多模型比較整合度高；跨裝置接續；自有機器運行、模型自選。
- 限制/風險：需自備模型供應商帳號與費用；遠端存取與多 agent 自主執行擴大攻擊面，需自行做好存取控制；功能面廣，學習與設定成本較高。
- 通用適用場景：重度 AI 輔助開發、多模型並行比較、跨裝置接續 agent 工作。

## paperclipai/paperclip
- 連結：https://github.com/paperclipai/paperclip（fork：https://github.com/ychu-git/paperclip）
- 來源：ychu-fork｜深度：README 已讀
- 定位：管理 AI agent 團隊工作的開源應用——以「公司」為喻的 agent 編排層（組織圖、預算、治理、目標對齊）。
- 主要功能：定義目標、組建 agent 團隊（CEO／CTO／工程／設計／行銷等角色，任意供應商）、審批策略與預算後執行；儀表板追蹤工作與成本；每 agent 自選模型與 harness；任務、技能、權限與歷史集中管理；私人任務／專案權限、結構化資料庫紀錄、agent 聊天與 Slack／Discord／email 連接器（實驗性）；plugin 生態。
- 架構/技術：TypeScript；Node.js server＋React UI；自架部署，另有 Paperclip Cloud waitlist；支援 OpenClaw、Claude Code、Codex、Cursor 等 adapter。
- 授權：MIT（© 2026 Paperclip Labs, Inc）；README 未見授權補充限制。
- 維護狀態：stars 0、pushed 2026-10-11T01:35:09Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：治理面（預算、權限、審批）完整；agent／供應商中立；目標導向而非 PR 導向的管理抽象。
- 限制/風險：匿名使用遙測預設開啟（可經環境變數／設定關閉，README 有揭露）；多 agent 自主運作的成本與權限治理需自行把關；部分功能標示 experimental；自架需維運 server 與資料。
- 通用適用場景：以 agent 團隊推進業務目標的組織、需要預算與權限治理的多 agent 部署。

## pardnchiu/Agenvoy
- 連結：https://github.com/pardnchiu/Agenvoy（fork：https://github.com/ychu-git/Agenvoy）
- 來源：ychu-fork｜深度：README 已讀
- 定位：台灣開發的本地 AI agent harness，單一 Go binary 常駐運行，會自建工具與自我修復。
- 主要功能：描述任務後自行建立工具、在沙箱測試，再經 MCP server 提供給 Claude Code／Codex 等其他 agent 使用；記憶、排程、工具與憑證存於本機；WebUI 與 TUI；多通道與 agent 對話；附 Terminal-Bench 基準數據（專案自述）。
- 架構/技術：Go 單一 binary；MCP server 介面；本地優先、金鑰與資料留本機；README 揭露 WebUI／TUI 及 v1.7.0 後整體開發有 AI 協作參與。
- 授權：AGPL-3.0；README 明載雙授權——AGPL-3.0 開源版（衍生與網路服務須同授權釋出原始碼）與商業授權並行。
- 維護狀態：stars 1、pushed 2026-10-07T07:50:10Z（2026-12-27 快照）
- 優點：單一 binary 部署簡單；工具自建＋沙箱測試＋MCP 分享的迴圈完整；本地保存憑證與資料。
- 限制/風險：AGPL copyleft，閉源／SaaS 使用需商業授權；agent 自建並執行工具的權限面大，沙箱邊界需自行驗證；stars 極少，社群驗證有限；基準數據為自述、樣本小。
- 通用適用場景：個人常駐 agent、工作流自動化、為其他 agent 提供工具生成能力的 MCP 服務。

## rtk-ai/rtk
- 連結：https://github.com/rtk-ai/rtk
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：AI coding agent 的成本降低引擎，壓縮指令輸出以減少 token 消耗。
- 主要功能：bash 指令輸出壓縮（宣稱 100+ 指令、每指令 25ms 內、最高省 90% 輸出，`rtk gain` 量測節省）；pipelines——把重讀取交給便宜模型、壓縮 API 流量且不破壞 prompt cache，pipeline 檔可自寫與分享；RTK Proxy（可選 daemon）；RTK Pro 企業控制層（gateway、成本、secrets 與個資政策、稽核）。
- 架構/技術：Rust 單一 binary、零依賴（TSV 描述）；以 hook 形式接入各 agent；Homebrew／winget／安裝腳本發布。
- 授權：Apache-2.0（TSV）；README 補充分版授權——`rtk` 版為 Apache-2.0＋BUSL-1.1（含 pipeline engine）、`rtk-oss` 版為純 Apache-2.0（無 engine）、`rtk-proxy` 為 BUSL-1.1；生產使用免費，但不得把 RTK 或衍生品作為商業產品／服務提供第三方。
- 維護狀態：stars 91298、pushed 2026-12-26T12:18:29Z（2026-12-27 快照）
- 優點：安裝後免設定、節省可量測；壓縮在本地完成；pipeline 可分享生態。
- 限制/風險：完整版含 BUSL-1.1 元件，非純開源，商業轉售受限；兩種 `rtk` 版本同名 binary 不能並存；遙測文件另載（README 稱不收集指令與檔案內容、匿名遙測預設關）；壓縮可能遺漏 agent 需要的輸出細節。
- 通用適用場景：重度使用 coding agent 的開發者與團隊、控制 token 成本、企業 agent 治理。

## ryantsai/LineBridge
- 連結：https://github.com/ryantsai/LineBridge
- 來源：ychu-star｜深度：README 已讀
- 定位：headless LINE MCP 與 HTTP bridge，讓本地／雲端 AI agent 在授權範圍內讀取與傳送 LINE 訊息，附加密 SQLite 與繁中儀表板。
- 主要功能：本機接收 LINE 訊息；指定聊天室讀取、封存搜尋；經明確授權的傳送（含冪等 key、未知結果不重送規則）；圖片讀取與 Flex 訊息；使用者配對與授權、profile 與 grant 管理；CLI（status／discover／accounts／chats 等）與 skill 文件。
- 架構/技術：JavaScript（Node 24+）；需在使用者持續開機連網的 Windows／Mac 上執行（雲端 localhost 非該電腦）；加密 SQLite 保存資料與傳送冪等紀錄；README 以「AI Agent 指南」形式撰寫，含升級備份、接收健康檢查與故障處理細節。
- 授權：MIT（TSV）；README 未見授權補充。
- 維護狀態：stars 92、pushed 2026-12-10T14:37:24Z（2026-12-27 快照）
- 優點：授權與傳送安全規則設計細緻（明確授權、冪等、不重送）；繁中文件完整；資料加密存本機。
- 限制/風險：涉及個人 LINE 帳號與聊天內容，配對憑證與 profile 保護至關重要；非 LINE 官方 API，平台條款與封鎖風險需自行評估；部分能力有已知限制（如群組 NOT_FOUND 未解、Flex 曾遭拒，README 有記載）；需常駐本機服務。
- 通用適用場景：讓 AI agent 在授權下整理 LINE 聊天、個人訊息搜尋與摘要、受控的訊息傳送自動化。

## scasella/claude-dynamic-workflows-codex
- 連結：https://github.com/scasella/claude-dynamic-workflows-codex（fork：https://github.com/ychu-git/claude-dynamic-workflows-codex）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Claude Code skill，在本地 Codex（GPT）後端執行 Claude 式 dynamic workflows，附互動式執行檢視器。
- 主要功能：`/codex-workflows` 指令由 Claude 撰寫 workflow 腳本（agent／parallel／pipeline／phase／budget），在本地 `codex app-server` 上以多個 GPT agent 扇出執行；長壽 worker 多輪對話、競速取消落敗者、human gate 人工決策點；即時 execution map 檢視器（DAG、worker 時間線、cockpit）；附稽核、研究、腦力激盪、審查、分類、遷移等範例 workflow；亦可獨立 CLI runner 使用（免 Claude Code）。
- 架構/技術：JavaScript；Claude Code plugin／skill＋Node runner 與離線自含檢視器；非官方社群專案，與 OpenAI／Anthropic 無隸屬。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 0、pushed 2026-07-11T14:51:11Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：把 dynamic workflow 模式移植到 Codex 後端；執行過程可視化與可介入（gate／steer／kill／fork）；附完整 demo 免安裝預覽。
- 限制/風險：需 Claude Code 與本地 Codex 雙訂閱／額度，扇出多 agent 成本高；非官方整合，兩邊 API 變動可能破壞相容；pushed 距快照約五個半月。
- 通用適用場景：多 agent 並行稽核／研究／審查工作流、需要人工決策點的長任務編排。

## shanraisshan/claude-code-best-practice
- 連結：https://github.com/shanraisshan/claude-code-best-practice（fork：https://github.com/ychu-git/claude-code-best-practice）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Claude Code 最佳實踐彙編，從 vibe coding 到 agentic engineering 的概念、流程與技巧索引。
- 主要功能：概念對照表（Subagents／Commands／Skills／Workflows／Hooks／MCP／Plugins／Settings 等，附官方文件與本 repo 實作連結）；開發與跨模型 workflows；skill 與 agent 收藏索引；84 則 tips and tricks（含 CLI binary 挖掘）；影片／podcast、報告與相關 repo 連結。
- 架構/技術：HTML（TSV 語言欄）；本體為 Markdown 文件集與範例設定（.claude/ 目錄結構範例），無程式介面。
- 授權：MIT（TSV）；README 未見授權補充；所連結的第三方內容各有其授權。
- 維護狀態：stars 0、pushed 2026-10-07T07:24:57Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：Claude Code 功能面索引完整、附實作範例；更新頻繁的主題彙編。
- 限制/風險：內容量大且含贊助／推廣連結，品質參差需自行篩選；Claude Code 演進快，部分技巧可能過時；非官方文件，與官方文件衝突時以官方為準。
- 通用適用場景：學習 Claude Code 進階用法、團隊 agent 工作流參考、skill／hook 設計靈感。

## sindresorhus/awesome
- 連結：https://github.com/sindresorhus/awesome（fork：https://github.com/ychu-git/awesome）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Awesome lists 的總索引，彙整各主題的精選清單。
- 主要功能：依平台、程式語言、前後端、電腦科學、資料庫、媒體、學習、安全、硬體、商業、健康等分類索引數百份 awesome 清單；附 awesome list 定義、貢獻指南與自建清單教學；RSS 訂閱更新。
- 架構/技術：無語言（TSV 空白）；本體為 Markdown 清單文件。
- 授權：CC0-1.0；README 未見授權補充，各被連結清單有其自身授權。
- 維護狀態：stars 0、pushed 2026-10-07T07:47:33Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：主題覆蓋最廣的清單入口；CC0 可自由再利用；有明確的收錄與貢獻規範。
- 限制/風險：清單品質取決於各子清單維護者，連結可能失效或過時；「awesome」為社群精選而非品質保證。
- 通用適用場景：探索新領域資源、尋找某主題的精選工具／學習清單。

## slopus/happy
- 連結：https://github.com/slopus/happy（fork：https://github.com/ychu-git/happy）
- 來源：ychu-fork｜深度：README 已讀
- 定位：在一個 App 中編排 Claude、Codex、Grok 等多種 agent，沿用既有訂閱的開源工具。
- 主要功能：多模型／多 harness（Claude、Codex、Grok、Gemini 經 Antigravity、OpenCode 與 ACP agent）；以既有訂閱登入、免另付費；端到端加密行動 App，手機接續同一 session；原生多人協作（邀請他人共同觀看與操控同一 agent）；原始 Happy CLI 啟動 Claude Code／Codex。
- 架構/技術：TypeScript；本 repo 為行動 App（iOS／Android／web）、原始 CLI 與 relay server，桌面 App 與 agent runtime 在姊妹 repo（happy-desktop、happy-agent）；專案檔案維持普通資料夾、在自有硬體運行。
- 授權：MIT，README 明載。
- 維護狀態：stars 0、pushed 2026-10-11T08:13:04Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：訂閱沿用、多 agent 統一介面；行動端加密接續；多人同 session 協作。
- 限制/風險：依賴各 agent 訂閱登入態與其條款；relay server 參與裝置間傳輸（宣稱端到端加密）；生態分散多 repo，部署需理解各元件關係。
- 通用適用場景：多 agent 使用者的統一操控介面、行動裝置接續 coding session、結對 agent 協作。

## stablyai/orca
- 連結：https://github.com/stablyai/orca
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：Agentic Development Environment（ADE），以自有訂閱運行一支 bot 艦隊，桌面／行動／遠端 runtime 皆可。
- 主要功能：Orca Bots——在 Slack／Linear／GitHub 交辦 bot 修 bug 並回傳經測試的 PR；Chat UI 與原始 CLI 互換不失 context；agent 編排（拆工、worker 各自 workspace、彙整結果）；遠端執行（Remote Orca Server、SSH host、worktree 雲端 VM，筆電睡眠仍續跑）；行動 App；AI 輸出審查、Git 整合、平行 worktrees、Design Mode；GitHub／Linear／Jira 原生整合；Orca CLI 與 plugins。
- 架構/技術：TypeScript；桌面 App（macOS／Windows／Linux，Homebrew／AUR 等安裝）、iOS／Android App；自帶 agent（Claude Code／Codex／Grok／Agy 等）與機器；Windows 簽章建置。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 215897、pushed 2026-12-27T09:12:34Z（2026-12-27 快照）
- 優點：bot 交辦到 PR 的完整迴圈；遠端與行動接續；worktree 平行隔離。
- 限制/風險：匿名使用資料收集（README 連結隱私與遙測文件並提供 opt-out）；bot 在 Slack 等平台自主行動的權限與審查需自行治理；需自備 agent 訂閱與遠端機器成本。
- 通用適用場景：團隊以 bot 處理 issue 與 PR、多 agent 並行開發、遠端常駐 agent 環境。

## TED-H-com/multi-ai-chat
- 連結：https://github.com/TED-H-com/multi-ai-chat
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：Chrome 側邊面板，協調已登入的 ChatGPT／Claude／Gemini／Grok 分頁進行多 AI 討論，逐輪儲存進度。
- 主要功能：一次提問、四家 AI 依 workflow 角色作答與互評；逐輪保存討論進度與草稿、斷線重連不遺失；實驗性 Meta AI 備援供應商（預設關閉，可替換四家之一）；五種介面語言；HackMD 發布等整合。
- 架構/技術：TypeScript；Chrome 擴充功能（Manifest V3、Chrome 114+、Side Panel），Chrome Web Store 上架亦可手動安裝；無模型 API Key、無自有聊天後端，直接自動化各供應商已登入頁面。
- 授權：MIT，README 明載。
- 維護狀態：stars 31、pushed 2026-12-24T05:19:38Z（2026-12-27 快照）
- 優點：免 API Key 沿用網頁訂閱；多 AI 互評流程與進度保存完整；權限與隱私文件化。
- 限制/風險：自動化第三方網頁介面，供應商改版可能使 selector 失效；自動化使用受各供應商條款約束（README 明載）；需四家帳號登入態；stars 較少。
- 通用適用場景：多 AI 交叉查核與討論、沿用網頁版訂閱做顧問諮詢流程。

## TED-H-com/multi-ai-chat-desktop
- 連結：https://github.com/TED-H-com/multi-ai-chat-desktop
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：桌面版多 AI 協調 App，四家已登入 AI 服務互相作答、審查、挑戰與精修，支援比較草稿、互評與重播。
- 主要功能：六種 preset、五種 workflow 模式；快照與 replay 工具；實驗性 Meta AI 第五選項；無 API Key、無分析追蹤（README 自述）；功能集已凍結（feature-frozen）。
- 架構/技術：TypeScript；Tauri 2 桌面 App（Windows 安裝檔／可攜 ZIP、macOS Apple Silicon DMG、Linux AppImage）；架構分 Host API、automation bridge、workflow engine 三層；各供應商在 App 內 pane 登入，App 不索取密碼。
- 授權：MIT，README 明載。
- 維護狀態：stars 176、pushed 2026-12-24T06:24:33Z（2026-12-27 快照）
- 優點：桌面獨立運行、不佔瀏覽器分頁；workflow 與重播工具完整；隱私與資料儲存位置文件化。
- 限制/風險：Windows 檔未簽章（SmartScreen 警告）、macOS 僅 ad-hoc 簽章未公證、無 Intel 版，Linux 需較新 glibc；自動化供應商頁面，改版可能中斷且受其條款約束；功能凍結，後續以維護為主。
- 通用適用場景：桌面多 AI 討論與互評、保存與重播討論過程、沿用網頁訂閱的顧問流程。

## thedotmack/claude-mem
- 連結：https://github.com/thedotmack/claude-mem
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：跨 session 持久記憶層，記錄 agent 工作、AI 壓縮後在未來 session 注入相關 context。
- 主要功能：hooks 擷取 agent 每個工具呼叫（讀／改／執行），第二個 agent 整理為紀錄筆記並於 session 結束寫摘要；新 session 注入精簡索引、需要時再取細節；MCP 搜尋工具查詢記憶；支援 Claude Code、OpenClaw、Codex、Gemini、Hermes、Copilot、OpenCode 等多種 agent（部分僅搜尋）；My Work 檢視 agent 做過什麼與待處理事項；模式與語言設定。
- 架構/技術：TypeScript；本地 worker＋各 agent hook adapter＋`claude-mem` CLI（install／repair／doctor／start／search）；MCP client 可連接搜尋。
- 授權：Apache-2.0（TSV）；README 附授權節連結。
- 維護狀態：stars 124268、pushed 2026-12-27T09:09:18Z（2026-12-27 快照）
- 優點：跨 agent 通用記憶；漸進式揭露（索引先行、細節按需）省 context；安裝與修復工具齊全。
- 限制/風險：紀錄筆記由 AI 生成，可能記錄錯誤或敏感內容（程式碼、指令）並在未來 session 注入，記憶庫需視為敏感資料管理；壓縮與摘要消耗額外模型呼叫；hooks 深入各 agent 事件，版本相容需留意。
- 通用適用場景：長期專案的 agent 記憶、跨工具共享工作 context、減少重複探索 repo。

## Thysrael/Horizon
- 連結：https://github.com/Thysrael/Horizon
- 來源：qwzx-star｜深度：README 已讀
- 定位：自建 AI 新聞雷達，彙整多來源並產生中英文每日簡報。
- 主要功能：多來源收集（RSS／Atom、Hacker News、Reddit、Telegram、X、Bluesky、GitHub、財經新聞等）；Processing Profiles 以自訂 0–10 評分 rubric 篩選、門檻過濾、主題去重與配額平衡；為每則內容補上下文、摘要與社群討論；多通道交付（Markdown、GitHub Pages、email、飛書、微信、webhook）；MCP 介面供 AI 助理呼叫個別階段。
- 架構/技術：Python；CLI 管線（uv 管理），config.json 保存偏好、profiles 定義編輯處理；X 來源需 Apify 或 Playwright cookies，財經來源可選 OpenBB extra。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 20116、pushed 2026-12-27T02:41:33Z（2026-12-27 快照）
- 優點：評分與輸出結構可依內容類型客製；來源與交付通道廣；中英文簡報。
- 限制/風險：需自備 LLM API 金鑰；部分來源需第三方服務（Apify）或 cookies，涉及平台條款與帳號風險；新聞篩選品質取決於 rubric 與模型。
- 通用適用場景：個人每日新聞簡報、主題監測、團隊資訊彙整自動化。

## tony1223/better-agent-terminal
- 連結：https://github.com/tony1223/better-agent-terminal
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：多 workspace 終端機聚合器，內建 Claude Code 與 Codex agent 面板。
- 主要功能：多專案 workspace 管理（分組、profile、拖放排序、可分離視窗、per-workspace 環境變數）；分割版面多終端機（xterm.js、CJK 支援）；agent preset 與 git worktree 隔離；檔案瀏覽與 Git 檢視（commit log、diff、分支、GitHub 面板）；Claude Code 狀態列、cache 成本感知、帳號與用量顯示；語意程式碼導覽（cx）；遠端存取與行動 App 連接（QR code、BAT-to-BAT remote profile、headless bat-server）；自動續跑（auto-continue）等 slash commands。
- 架構/技術：Rust（TSV 語言欄）；Tauri 2 host＋React renderer＋小型 Node sidecar；macOS Homebrew、Windows／Linux release、Linux headless bundle／AppImage；內含 Claude Code binary（亦可使用系統全域版）。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 524、pushed 2026-12-17T11:27:39Z（2026-12-27 快照）
- 優點：終端機、agent、檔案、Git 一體化；遠端與行動接續；worktree 隔離降低誤改風險。
- 限制/風險：遠端存取擴大攻擊面，README 建議以 Tailscale 跨網連接並附安全通知；macOS 首次啟動可能被 Gatekeeper 阻擋需手動放行；需 Claude／Codex 訂閱或金鑰；功能面廣、設定複雜度高。
- 通用適用場景：同時管理多專案終端機與 agent、遠端接續開發工作。

## toon-format/toon
- 連結：https://github.com/toon-format/toon
- 來源：qwzx-star｜深度：README 已讀
- 定位：Token-Oriented Object Notation，JSON 資料模型的緊湊人類可讀編碼，減少 LLM prompt token 並保留結構。
- 主要功能：結合 YAML 縮排結構（巢狀物件）與 CSV 式表格形式（均勻物件陣列，欄位表頭宣告一次）；inline／tabular 等形式依資料形狀自動選擇；無損轉換 JSON；TypeScript SDK 與 CLI（encode／decode、stdin 管線、token 節省顯示）；附檢索準確率與 token 效率基準（專案自述）。
- 架構/技術：TypeScript；npm 套件 `@toon-format/toon`；格式規格在獨立 spec repo；定位為程式內用 JSON、送 LLM 前編碼為 TOON 的轉換層。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 25775、pushed 2026-12-26T11:44:26Z（2026-12-27 快照）
- 優點：均勻結構化資料 token 節省明顯且可讀；無損、與 JSON 互轉；規格與基準公開。
- 限制/風險：深巢狀或非均勻資料可能不如 JSON 省（README 明載何時不用）；格式仍在演進（stable but idea in progress）；模型對新格式的理解需逐模型驗證。
- 通用適用場景：把結構化資料餵給 LLM 的 prompt 工程、API 回應壓縮、資料密集型 agent context。

## travisliu/open-dynamic-workflow
- 連結：https://github.com/travisliu/open-dynamic-workflow（fork：https://github.com/ychu-git/open-dynamic-workflow）
- 來源：ychu-fork｜深度：README 已讀
- 定位：local-first workflow runner，編排外部 coding-agent CLI，把可重複 agent 任務變成可版控的 workflow 腳本。
- 主要功能：workflow 腳本定義 agent 分工、協調方式、預期輸出與失敗處理；單 agent、平行審查、pipeline、fan-out／fan-in、工具輔助、子 workflow 組合、目標導向迴圈等範例；附 skill 以自然語言產生 workflow 腳本；artifacts 保存 prompt、來源摘錄、供應商輸出與報告。
- 架構/技術：TypeScript；npm 套件 `@travisliu/open-dynamic-workflow`（npx 執行，別名 odw）；provider adapter 串接 Codex／Gemini／Copilot／OpenCode／Antigravity／Pi／Cursor CLI 與內建 mock；專案設定在 `.open-dynamic-workflow/config.yaml`；本身不實作 coding agent。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 0、pushed 2026-09-12T03:54:03Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：workflow 明確、可驗證、可重現，勝於臨時提示；供應商中立；mock provider 便於測試。
- 限制/風險：需自備各 agent CLI 與其訂閱／額度；artifacts 含 prompt 與原始碼摘錄，需視為敏感資料管理；pushed 距快照約三個半月。
- 通用適用場景：重複性工程任務的 agent 編排、多模型審查流程、團隊共享 workflow 腳本。

## trycua/cua
- 連結：https://github.com/trycua/cua
- 來源：qwzx-star｜深度：README 已讀
- 定位：computer-use 基礎設施，開源 driver、跨 OS 沙箱與基準，支援訓練、評測與資料生成。
- 主要功能：Cua Driver——以 CLI 與 MCP 為 agent 提供 GUI 與瀏覽器自動化；Cua Cloud——專用 Apple silicon 上的 Dedicated macOS 環境平行擴展，同一工具 schema；Cua Live——以語音／文字即時指揮 agent；Cua Spaces——在自有電腦跑的免費桌面 App；Lume——建立 macOS VM 並 SSH 連接；Cua SDK／CLI、CUA-S1 模型、Cua Bench 基準。
- 架構/技術：Rust（TSV 語言欄）；多套件 monorepo（含已棄用套件標示）；本地 driver 到雲端環境同一 MCP workflow。
- 授權：MIT（TSV）；README 授權節（Licensing）另述各元件條款與商標，引用資訊含 MIT 標示。
- 維護狀態：stars 37180、pushed 2026-12-27T09:09:27Z（2026-12-27 快照）
- 優點：本地到雲端同一介面擴展；driver、沙箱、基準、模型齊全；文件與 quickstart 完整。
- 限制/風險：雲端 macOS 環境為付費服務；GUI 自動化具完整桌面操控權，隔離與權限需謹慎；macOS 環境涉及 Apple 授權與硬體限制。
- 通用適用場景：computer-use agent 開發與評測、桌面自動化、平行 agent 執行環境。

## Waishnav/devspace
- 連結：https://github.com/Waishnav/devspace
- 來源：ychu-star｜深度：README 已讀
- 定位：agent 中立層，連接 MCP host 到本機，並讓 coding agent 互相委派工作。
- 主要功能：ChatGPT／Claude／Grok Bot／OpenClaw／Hermes 等 MCP host 經自有 tunnel 開啟 workspace、讀改檔案、跑測試並顯示 diff 審查卡；Codex／Claude Code／OpenCode／Pi／Cursor／Copilot／Grok Build 互為 subagent（沿用既有 CLI 與訂閱），平行寫入者各有 git worktree；附 skill 教 agent 委派流程。
- 架構/技術：TypeScript；npm 套件 `@waishnav/devspace`，需 Node >=22.19 <27（安裝器可自動下載 Node 24 LTS 專用）；macOS／Linux／WSL 與 Windows（需 Git Bash）；無 DevSpace 雲端服務，一切在本機以使用者憑證運行；本身不跑隱藏 agent loop。
- 授權：MIT（TSV）；README 未見授權補充。
- 維護狀態：stars 5616、pushed 2026-12-22T01:13:34Z（2026-12-27 快照）
- 優點：跨供應商委派與 MCP 本機存取合一；無中介服務、憑證留本機；worktree 隔離平行寫入。
- 限制/風險：把本機檔案與執行能力經 tunnel 暴露給雲端 MCP host，存取控制與 tunnel 安全至關重要；subagent 沿用訂閱的條款適用性需自行確認；安裝腳本為遠端下載執行形式。
- 通用適用場景：多 agent 協作開發、讓聊天型 AI 操作本機專案、跨供應商審查委派。

## yamadashy/repomix
- 連結：https://github.com/yamadashy/repomix
- 來源：qwzx-star｜深度：README 已讀
- 定位：把整個 repo 打包成單一 AI 友善檔案，供 LLM 或 AI 工具讀取。
- 主要功能：AI 最佳化格式輸出；逐檔與全 repo token 計數；遵守 .gitignore／.ignore／.repomixignore；Secretlint 偵測憑證格式檔案並排除；`--compress` 以 Tree-sitter 擷取關鍵程式元素降 token；支援遠端 repo（GitHub 簡寫、分支／tag／commit）；CLI、網站、瀏覽器擴充、VS Code 擴充與 Docker 多入口；可附 git log 與 diff。
- 架構/技術：TypeScript；npm 套件 `repomix`（npx 免安裝試用），亦有 Homebrew；輸出格式可設定包含／排除範圍。
- 授權：MIT，README 授權節一致；網站版另有隱私政策連結。
- 維護狀態：stars 30162、pushed 2026-12-27T08:58:08Z（2026-12-27 快照）
- 優點：單指令打包、token 計數實用；secret 偵測排除降低外洩風險；入口多元。
- 限制/風險：打包檔含完整原始碼，送往外部 LLM 前需確認內容與供應商政策；Secretlint 為格式偵測、非保證攔截所有敏感資訊；大型 repo 仍可能超出 context 上限。
- 通用適用場景：把 codebase 交給 LLM 分析／審查、專案交接文件、AI 輔助理解陌生 repo。

## yc-software/qm
- 連結：https://github.com/yc-software/qm（fork：https://github.com/ychu-git/qm）
- 來源：ychu-fork｜深度：README 已讀
- 定位：多人 agent harness，供團隊在 Slack 與 web 上使用，自架常駐 agent 於自有雲端、自有模型金鑰。
- 主要功能：團隊成員在 Slack／web 交辦執行程式、查詢連接工具、發布內部 web App、排程與 webhook 自動化；每人／頻道／共享聊天／bot 各有隔離 scope（記憶、檔案、權限、cron、按需沙箱）；Postgres 保存對話與狀態；本機 Docker 部署與雲端部署、範本與託管選項。
- 架構/技術：TypeScript；npm 套件 `@yc-software/qm` scaffold；需 Node >=24.22.1、npm >=11.10.0、Docker 與模型供應商金鑰（Anthropic 預設，可選 OpenAI／OpenRouter）；core＋Postgres＋自架沙箱運行於自有基礎設施。
- 授權：MIT；README 補充「除另有標示外」適用 MIT，個別元件可能不同。
- 維護狀態：stars 0、pushed 2026-10-07T07:32:09Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：scope 隔離設計完整；自架、自有金鑰，資料不出自有雲；scaffold＋check 驗證流程清楚。
- 限制/風險：自架維運成本（Postgres、沙箱、secrets 管理）；agent 可執行程式與發布 App，權限治理需自行把關；需模型 API 費用。
- 通用適用場景：團隊共享 agent 服務、Slack 內自動化、需要資料主權的 agent 部署。

## ychu-git/free-llm-api-keys
- 連結：https://github.com/ychu-git/free-llm-api-keys
- 來源：ychu-repo-blocked｜深度：無 README/讀取失敗，僅 metadata
- 定位：TSV 無描述欄位，無法由 metadata 判定定位；名稱顯示與免費 LLM API 金鑰相關，內容未經驗證。
- 主要功能：metadata 未記載，不推測。
- 架構/技術：TSV 語言欄空白，未記載。
- 授權：未標示。
- 維護狀態：stars 未記載、pushed 未記載（2026-12-27 快照；repo 存取被封鎖，gh api 回傳 HTTP 403 Repository access blocked）
- 優點：metadata 不足以判定。
- 限制/風險：repo 被 GitHub 封鎖無法讀取，內容、授權與合法性均未驗證；名稱涉及 API 金鑰，任何金鑰分享類內容都涉及供應商條款與帳號安全風險，未查證前不應使用或散布其中內容。
- 通用適用場景：metadata 不足以判定；需先恢復存取並查證內容性質。

## Yeachan-Heo/oh-my-claudecode
- 連結：https://github.com/Yeachan-Heo/oh-my-claudecode（fork：https://github.com/ychu-git/oh-my-claudecode）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Claude Code 的多 agent 編排層（teams-first），主打零學習曲線。
- 主要功能：多種 orchestration 模式與 goal workflow 指引；Team Mode 平行工作，tmux CLI workers 可跑 Codex／Gemini／Antigravity；智慧編排（依 agent 配模型：premium／balanced／budget preset）；自訂 skills；provider advisor（`omc ask`）；autoresearch、rate limit wait、監控與通知（Telegram／Discord／Slack）；多 repo workspace 共享狀態。
- 架構/技術：TypeScript；Claude Code plugin marketplace 安裝或 npm（`oh-my-claude-sisyphus`）；需 Claude Code CLI、Claude Max/Pro 訂閱或 Anthropic API Key、Node 20–26、jq、git repo；team 與 rate-limit 偵測需 tmux。
- 授權：MIT，README 授權節一致。
- 維護狀態：stars 0、pushed 2026-05-16T07:18:04Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：編排模式與工具鏈完整；跨供應商 worker；文件與社群規模大。
- 限制/風險：功能龐大、狀態目錄（.omc/）與 git 互動需理解；多 agent 平行消耗訂閱額度快；pushed 距快照逾七個月（fork 快照值，上游現況需另查）；README 自承對部分使用者可能過重，並推薦較輕替代專案。
- 通用適用場景：Claude Code 重度使用者、多 agent 平行開發、跨供應商 worker 編排。

## yetone/magpie
- 連結：https://github.com/yetone/magpie
- 來源：ychu-star｜深度：README 已讀
- 定位：把所有已付費的 AI 方案匯成一池，供任何 agent 使用的本地 gateway。
- 主要功能：匯集訂閱方案（Claude／ChatGPT／Copilot／Gemini／Grok 登入態）、金鑰型 coding plan（GLM／Kimi Code 等）、按量付費金鑰與本地模型；任一 agent 任選模型（自動改 agent 設定中的關鍵欄位）；額度耗盡時自動切換下一個帳號或 routing group 的其他模型／供應商；隱私遮罩（預設關，開啟後 prompt 中的金鑰／密碼／email 在本機遮罩、回覆還原）；用量與成本檢視、分享、plugins。
- 架構/技術：Go（TSV 語言欄）；macOS／Windows／Linux（選單列 App、視窗、TUI、web UI、CLI）、Docker、Termux；本地 gateway 統一各 agent 的模型與金鑰設定。
- 授權：MIT，README 授權節一致，並聲明與 Apache Magpie 無關。
- 維護狀態：stars 52659、pushed 2026-12-27T09:11:42Z（2026-12-27 快照）
- 優點：方案與 agent 解耦、額度自動接力；隱私遮罩在本機完成；介面形態多元。
- 限制/風險：跨 agent 使用訂閱方案涉及各供應商條款適用性，需自行確認；gateway 集中保管多組憑證，成為高價值攻擊目標；自動切換可能改變回覆品質與計費歸屬；遮罩預設關閉。
- 通用適用場景：同時使用多 agent／多供應商／多帳號的開發者、額度調度與成本管理。

## yvgude/lean-ctx
- 連結：https://github.com/yvgude/lean-ctx（fork：https://github.com/ychu-git/lean-ctx）
- 來源：ychu-fork｜深度：README 已讀
- 定位：AI agent 的 context 智慧層／context gateway，本地 Rust binary 決定 agent 讀什麼、記什麼、能碰什麼，並證明省了多少。
- 主要功能：檔案以 outline／signatures 等精簡形式交付而非全文（宣稱省 60–90% token）；存取規則控制 agent 可讀寫範圍；記錄交付內容與節省量測（附量測範圍說明文件）；本地 dashboard（cockpit）；一鍵連接／解除各 AI 工具（Claude／Cursor／Codex／Windsurf／Cline／Copilot／Grok／Aider 等），TSV 描述稱 76 個 MCP 工具、支援 30+ agent。
- 架構/技術：Rust 本地 binary，免帳號；安裝管道含安裝腳本、Homebrew、npm、Cargo、AUR，Windows release binary 有簽章；MCP 與 wrap 兩種連接方式。
- 授權：Apache-2.0（TSV）；README 補充分路徑授權——引擎與開放介面（rust／packages／docs／scripts）為 Apache-2.0，`sdk/` 與 `ee/`（若存在於開發 checkout）為各自條款、非 Apache-2.0，詳見 LICENSE_MATRIX.toml。
- 維護狀態：stars 0、pushed 2026-10-07T07:35:32Z（2026-12-27 快照；fork 快照值，不代表上游熱度）
- 優點：本地處理、免帳號；節省量測附範圍揭露；連接／解除流程簡單（wrap／unwrap／doctor）。
- 限制/風險：遙測預設開啟，送安裝與彙總用量資料（可查閱內容並關閉，README 有揭露）；預設檔案邊界允許 agent 讀取 home 下其他專案，邊界設定需自行確認；精簡交付可能遺漏任務所需細節；ee／sdk 部分非開源授權。
- 通用適用場景：控制 agent context 成本與存取邊界、團隊或產品內嵌 context 層。

## zhenheco/life-chart-engine
- 連結：https://github.com/zhenheco/life-chart-engine
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：三合一排盤引擎——西洋星盤、 人類圖、紫微斗數——以原生天文／曆法計算離線 deterministic 產出。
- 主要功能：單一出生資料（日期、時間、時區、座標）一次計算三系統：西洋占星（上升／天頂、12 行星點、宮位、相位）、人類圖（類型、權威、人生角色、通道、中心等由圖連通性推導）、紫微斗數（五行局、命主／身主、十二宮星曜與四化、大限／流年／小限）；輸出人類可讀 Markdown 或 agent 用 JSON；HTTP 服務、本地 web UI、MCP server 模式。
- 架構/技術：Python（需 CPython 3.12，README 說明原因），uv 管理 venv 與 pinned 相依；PyPI 或原始碼安裝；天文計算用 astronomy-engine、紫微用 iztro；完全離線、不連網。
- 授權：MIT，README 授權節一致；第三方元件（astronomy-engine、iztro）同為 MIT，附 CREDITS。
- 維護狀態：stars 80、pushed 2026-11-01T14:58:21Z（2026-12-27 快照）
- 優點：計算可重現、可驗證，非黑箱網站；CLI＋JSON 雙介面適合 agent 串接；離線保護出生資料隱私。
- 限制/風險：輸出屬命理／自我探索性質，README 附 disclaimer，非醫療／財務等專業建議；出生時間與座標準確度直接影響結果；相依版本 pinned 且限定 Python 3.12，環境需配合；有已知限制與準確度等級文件需參閱。
- 通用適用場景：命理排盤工具開發、AI agent 的純計算步驟、自我探索應用。

## 相關筆記

- [[notes/ai-tools/repo-analysis-2026-12-27-overview|273 領 REPO 通用詳細解析總覽（2026-12-27 快照）]]
