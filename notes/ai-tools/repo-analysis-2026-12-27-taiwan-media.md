---
title: REPO 詳細解析：台語文／台灣／媒體／設計（44 領）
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

# 台灣語文、媒體與設計相關 Repo 通用詳細解析（批次 6）

- 主題：台灣語文（台語辭典、字型、輸入法、教學）、媒體／影音／語音、設計與圖表，以及同批收錄的 AI agent 工具、安全掃描與瀏覽器等通用工具。
- 領數：44 領（assignments/6.tsv）。
- 快照日期：2026-12-27（stars、pushed_at 為該日快照值）。
- 深度標示說明：「README 已讀」表示已實際讀取上游 repo 的 README 定位、功能、安裝／介面與授權相關段落；「無 README／讀取失敗，僅 metadata」表示讀不到 README，內容僅依 TSV 欄位撰寫。sources 含 ychu-fork 且 stars=0 者，stars 為 fork 快照值、不代表上游熱度，文中逐領註明。
- 本文件為客觀通用解析，不含採用與否、排名或分級判斷。

## airbnb/lottie-web
- 連結：https://github.com/airbnb/lottie-web
- 來源：qwzx-star｜深度：README 已讀
- 定位：把 Adobe After Effects 動畫（經 Bodymovin 外掛匯出 JSON）原生渲染到 Web 與行動平台的動畫函式庫。
- 主要功能：
  - 解析 Bodymovin 匯出的 JSON 動畫並在瀏覽器／行動裝置原生播放，設計師可直接交付動畫、不需工程師逐格重建。
  - 提供 play、stop、pause、setSpeed、goToAndPlay／goToAndStop、setDirection、destroy 等播放控制 API，可依動畫名稱個別控制。
  - 附 After Effects 端 Bodymovin 外掛的多種安裝方式（aescripts、Adobe Exchange、手動 ZXP 等）。
- 架構/技術：JavaScript；函式庫（npm／bower／HTML player 形式載入）；運作方式為前端解析 JSON 並以 SVG／Canvas／HTML 渲染，文件站為 airbnb.io/lottie。
- 授權：MIT（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 33439、pushed 2025-09-01（2026-12-27 快照）。
- 優點：跨 Web、Android、iOS、React Native、Windows 的成熟方案；動畫以 JSON 交付，檔案通常小於影片或 GIF；播放控制 API 完整。
- 限制/風險：製作端依賴 Adobe After Effects 與 Bodymovin 外掛（CC 2014 以上）；複雜 After Effects 效果支援程度需逐項對照文件；pushed 時間距快照約 15 個月。
- 通用適用場景：需要把設計師製作的向量動畫嵌入網站或 App 的產品、行銷頁與互動介面。

## Alishahryar1/free-claude-code
- 連結：https://github.com/Alishahryar1/free-claude-code
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：把多種 AI coding agent harness 路由到免費、付費、訂閱或本機模型供應商的代理閘道（FCC）。
- 主要功能：
  - 支援 12 種 harness（Claude Code、Codex、Pi、OpenCode、Cline、Hermes、Aider、Antigravity CLI、VS Code Chat 等），保留原生串流、tool use 與 interleaved thinking。
  - 支援 61 家供應商，並提供 Anthropic Messages、OpenAI Chat Completions、OpenAI Responses、Gemini 四種 API 介面。
  - 可從終端機、桌面 App、IDE 擴充、手機（Discord／Telegram）或瀏覽器 session 使用，含語音支援。
  - 可靠性機制：自動重試、可設定 rate limit 與併發、模型／供應商自動 fallback、多 API key fallback。
- 架構/技術：Python；本機代理服務＋CLI（以 uv 安裝）；需設定供應商憑證（如 NVIDIA NIM），也可接 LM Studio、llama.cpp、Ollama 等本機模型。
- 授權：TSV 為 NOASSERTION（GitHub 未判定）；README License 節明示 GNU Affero General Public License v3 only（AGPL-3.0-only）。
- 維護狀態：stars 82268、pushed 2026-12-26（2026-12-27 快照）。
- 優點：harness 與供應商覆蓋面廣；同一閘道統一四種 API 格式；README 明示遵循供應商 TOS、整合不再被允許時移除。
- 限制/風險：需自行持有各供應商帳號／API key，免費額度由各供應商控制且可能變動；請求經本機代理轉送第三方供應商，資料外送範圍取決於所選供應商；README 明示為獨立專案、與 Anthropic 無關聯或背書；AGPL-3.0-only 對散布與網路服務使用有 copyleft 義務。
- 通用適用場景：想在既有 coding agent 介面下切換不同模型供應商、或以免費／本機模型驅動 agent 的開發者。

## anchore/grype
- 連結：https://github.com/anchore/grype（fork 連結：https://github.com/ychu-git/grype）
- 來源：ychu-fork｜深度：README 已讀
- 定位：掃描容器映像與檔案系統已知漏洞的漏洞掃描器。
- 主要功能：
  - 掃描容器映像、檔案系統與 SBOM 的已知漏洞，支援 Docker、OCI、Singularity 映像格式。
  - 支援主要 OS 套件生態（Alpine、Debian、Ubuntu、RHEL、Oracle Linux、Amazon Linux 等）與語言套件（Ruby、Java、JavaScript、Python、.NET、Go、PHP、Rust 等）。
  - 以 EPSS、KEV 與 risk scoring 做威脅與風險排序，並支援 OpenVEX 過濾／增補掃描結果。
- 架構/技術：Go；CLI 工具（Homebrew、Docker、Chocolatey、MacPorts 等安裝方式）；可直接掃描 Syft 產生的 SBOM。
- 授權：Apache-2.0（TSV）；README 補充 Grype logo 為 CC BY 4.0。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：掃描目標與套件生態覆蓋廣；風險排序結合 EPSS／KEV 而非只看 CVSS；與 Syft SBOM 流程銜接。
- 限制/風險：漏洞判定依賴漏洞資料庫的更新與正確性；掃描結果需人工判讀誤報與實際可利用性。README 未見明顯風險訊號（除上述一般性質）。
- 通用適用場景：容器映像與專案目錄的漏洞盤點、CI 安全檢查、供應鏈風險評估。

## anchore/syft
- 連結：https://github.com/anchore/syft（fork 連結：https://github.com/ychu-git/syft）
- 來源：ychu-fork｜深度：README 已讀
- 定位：從容器映像與檔案系統產生軟體物料清單（SBOM）的 CLI 工具與 Go 函式庫。
- 主要功能：
  - 為容器映像、檔案系統、封存檔產生 SBOM，支援 OCI、Docker、Singularity 等映像格式。
  - 支援數十種套件生態（Alpine apk、Debian dpkg、RPM、Go、Python、Java、JavaScript、Ruby、Rust、PHP、.NET 等）。
  - 多種輸出格式（CycloneDX、SPDX、Syft JSON 等）並可互相轉換；可用 in-toto 規格建立簽署的 SBOM attestation。
- 架構/技術：Go；CLI＋函式庫（Homebrew、Docker、Scoop、Chocolatey、Nix 等安裝方式）；與 Grype 搭配做漏洞掃描。
- 授權：Apache-2.0（TSV）；README 補充 Syft logo 為 CC BY 4.0。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：輸出格式符合 CycloneDX／SPDX 標準；同時提供 CLI 與函式庫；支援簽署 attestation。
- 限制/風險：SBOM 完整度取決於各生態的套件辨識覆蓋；產生 SBOM 本身不判定漏洞，需搭配掃描器。README 未見明顯風險訊號（除上述一般性質）。
- 通用適用場景：供應鏈盤點、軟體資產清冊、合規 SBOM 交付與漏洞掃描前置作業。

## ButTaiwan/gensen-font
- 連結：https://github.com/ButTaiwan/gensen-font
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：以思源黑體為底、經程式化圓角處理的開放原始碼泛 CJK 圓體字型「源泉圓體」（GenSen Rounded）。
- 主要功能：
  - 中文分 TW（月版，台灣現代通俗寫法）與 TC（丹版，傳統鉛字印刷風格）兩種字形版本，日文另有等寬 JP 與比例寬 PJP。
  - 字集擴充：底本升級思源黑體 V2.0，台客語漢字支援至 CJK Extension H，收錄 HKSCS 2021 與 jf7000 當務字集 v0.9。
  - 本土語言支援：台羅、客語、原住民族語拼音，並新增白話字（POJ）大寫 ᴺ。
  - 標點全形化與引號比例寬等排版優化。
- 架構/技術：字型資料集（TSV language 空）；以程式化圓角處理源起黑體衍生，含 ttc 版；文件提供繁體中文／日文／英文三語說明。
- 授權：TSV 未標示；README 明示採 SIL Open Font License 1.1，可免費商用、可依授權再散布或改造，細節見 repo 內 SIL_Open_Font_License_1.1.txt。
- 維護狀態：stars 901、pushed 2026-03-26（2026-12-27 快照）。
- 優點：繁體中文圓體選擇中少見同時涵蓋台客語漢字、台羅與 POJ 的字集；TW／TC 雙字形取向可依用途選用；OFL 授權允許商用與改造。
- 限制/風險：OFL 對改造後再散布與保留字型名稱有條件，商用散布前需讀授權全文；字型檔體積與網頁載入需自行子集化處理。README 未見明顯風險訊號（除上述授權條件）。
- 通用適用場景：繁體中文文件、簡報、書籍排版、台語／客語教材與本土語言出版的圓體字型需求。

## can1357/oh-my-pi
- 連結：https://github.com/can1357/oh-my-pi（fork 連結：https://github.com/ychu-git/oh-my-pi）
- 來源：ychu-fork｜深度：README 已讀
- 定位：內建 IDE 整合能力的終端機 coding agent（Pi 的 fork，由 Stencil Labs 開發，代號 omp）。
- 主要功能：
  - README 宣稱支援 60+ 模型供應商、31 個內建工具、14 項 LSP 操作、28 項 DAP（除錯）操作。
  - 內建程式碼執行與 tool-calling、子代理平行 code review（/review 依 P0–P3 分級並附信心評分）等功能。
  - 提供 shell completions 與多種安裝方式（安裝腳本、Homebrew、Bun、Nix）。
- 架構/技術：TypeScript（TSV），另含約 80k 行 Rust 核心（README 自述）；CLI／TUI agent；安裝腳本自 build.stencil.so 下載預編譯 binary 並驗證 SHA-256，Alpine／musl 需另裝 libstdc++／libgcc。
- 授權：MIT（TSV）；README 補充第三方與 vendored 程式碼（包括 crates/builtins/LICENSE 所列部分）維持其各自上游授權。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：LSP 與 DAP 整合深度高於一般純文字 agent；安裝管道多元且 binary 附雜湊驗證；MIT 授權。
- 限制/風險：需各模型供應商憑證，程式碼內容會送往所選供應商；agent 具本機執行工具能力，權限範圍需使用者自行控管；README 註明 PR 貢獻政策（vouch 制）為暫行試驗、可能恢復。
- 通用適用場景：希望在終端機內以 agent 搭配 LSP／除錯器進行開發與 code review 的工程師。

## cathrynlavery/diagram-design
- 連結：https://github.com/cathrynlavery/diagram-design
- 來源：ychu-star｜深度：README 已讀
- 定位：供 AI agent 使用的圖表設計 skill，以單一自包含 HTML＋SVG 檔案產出編輯風格圖表。
- 主要功能：
  - 54 種圖表類型（架構圖、四象限、時序圖等），產出一個可雙擊開啟的 .html 檔。
  - Onboarding 流程可從使用者網站擷取品牌色票與字型，使後續圖表符合品牌；含自動對比檢查與無障礙預設。
  - 支援離線字型、手動覆寫品牌設定、多客戶切換；明示不使用陰影、不用 Mermaid。
- 架構/技術：HTML（TSV）；agent skill 型態，支援 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder、Pi 等宿主，以 npx skills 或 symlink 安裝。
- 授權：MIT（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 84257、pushed 2026-12-26（2026-12-27 快照）。
- 優點：產出為自包含單檔、易於分享與封存；品牌擷取與對比檢查自動化；跨多種 agent 宿主。
- 限制/風險：產出品質取決於宿主 agent 的執行；品牌擷取需讀取使用者提供的網站內容。README 未見明顯風險訊號。
- 通用適用場景：需要快速產出品牌一致的架構圖、流程圖、簡報圖表的團隊與個人。

## cheaper-inference/OmniRoute
- 連結：https://github.com/cheaper-inference/OmniRoute（fork 連結：https://github.com/ychu-git/OmniRoute）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把數百家 AI 供應商的免費與付費額度整合到單一 `/v1` API 端點的 AI 閘道。
- 主要功能：
  - README 宣稱整合 541 家供應商（78 家有免費存取）、311 個免費模型，合計約每月 11.8B 免費 token（第三方免費額度加總）。
  - 依請求自動選路由，供應商達上限時切換下一家，並追蹤各額度剩餘量；含 22 種路由策略與零設定 `auto` 模式。
  - prompt 壓縮以延長額度可用量；支援 MCP／A2A、Desktop／PWA，並可接 Claude Code、Codex、Cursor、OpenCode、Cline、Copilot 等工具。
  - 內建 Dashboard 管理供應商連接與 OmniRoute API key。
- 架構/技術：TypeScript；閘道服務（npm 套件 omniroute、Docker 映像、桌面／PWA）；使用者自備各供應商帳號與憑證（bring your own provider accounts），也可接自訂 OpenAI 相容或 Anthropic 端點。
- 授權：MIT（TSV）；README 未另述與此不同的程式授權；各第三方供應商的免費額度受其各自條款約束。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：單一端點統一多供應商額度與 fallback；額度追蹤可視化；MIT 授權可自架。
- 限制/風險：免費額度為第三方供應商提供、非本專案授予，各家限制、可用性與條款可能變動，需逐家註冊取得憑證；請求內容會送往實際路由到的供應商；README 數字（供應商數、免費 token 量）為專案自述且隨時間變動，TSV 描述與 README 現行數字已有差異。
- 通用適用場景：想把多家免費／付費模型額度彙整成單一 OpenAI 相容端點供 coding 工具或應用程式使用的開發者。

## ChhoeTaigi/ChhoeTaigiDatabase
- 連結：https://github.com/ChhoeTaigi/ChhoeTaigiDatabase（fork 連結：https://github.com/ychu-git/ChhoeTaigiDatabase）
- 來源：ychu-fork｜深度：README 已讀
- 定位：「台文雞絲麵」計畫的台語字詞資料庫，整合 9 部台語辭典資料為標準化 CSV。
- 主要功能：
  - 收錄 9 個資料集、總計 353,511 條字詞（README 統計）：台華線頂對照典、台日大辭典（台譯版）、Maryknoll 台英辭典、Embree 台英辭典、教育部台語辭典、甘字典、iTaigi 華台對照典、台灣白話基礎語句、台灣植物名彙。
  - 羅馬字標準化為兩套：白話字（POJ）與教育部臺灣閩南語羅馬字拼音，各含萬國碼式與數字調號輸入式。
  - 目標包括紙本文獻數位化、格式標準化、整合為大型台語字詞資料庫，並作為 PhahTaigi 輸入法與 ChhoeTaigi 辭典網站的資料來源。
- 架構/技術：資料集（TSV language 空）；公開檔案皆為 CSV，可用試算表軟體開啟；文字盡量保留原書用字。
- 授權：TSV 未標示，repo 無單一授權；README 明示各資料集授權不同、使用前須逐一確認。逐資料集授權如下：台華線頂對照典 CC BY-SA 4.0；台日大辭典（台譯版）CC BY-NC-SA 3.0 TW；Maryknoll 台英辭典 CC BY-NC-SA 3.0 TW；Embree 台英辭典 CC BY-NC-SA 3.0 TW；教育部台語辭典 CC BY-ND 3.0 TW；甘字典 CC BY-NC-SA 3.0 TW； iTaigi 華台對照典 CC0；台灣白話基礎語句 CC BY-SA 4.0；台灣植物名彙 CC BY-SA 4.0。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2021-08-08（2026-12-27 快照）。
- 優點：多部歷史辭典一次整合且格式標準化（雙羅馬字、雙調號形式）；CSV 易於再利用；逐資料集授權標示清楚。
- 限制/風險：授權混雜，含 NC（非商業）與 ND（禁止改作）資料集，整庫不可一體適用同一授權，商業或改作使用須逐資料集排除或另行授權；pushed 時間為 2021 年，資料更新頻率低（README 自述不定期更新）。
- 通用適用場景：台語辭典網站、輸入法、教材編纂、語言研究與台語文應用程式的詞彙資料來源（依各資料集授權使用）。

## citrolabs/ego-lite
- 連結：https://github.com/citrolabs/ego-lite
- 來源：qwzx-star｜深度：README 已讀
- 定位：為 AI agent 設計的瀏覽器，讓 agent 在隔離的 Spaces 中執行瀏覽器自動化、同時共享使用者的登入狀態。
- 主要功能：
  - agent 在同一瀏覽器內的獨立 Space 工作，不占用或干擾使用者自己的瀏覽分頁。
  - agent 可透過 `ego-browser` 存取使用者真實的登入狀態與分頁，無需另行設定 cookie 或登入。
  - 安裝瀏覽器 App 時會把 `ego-browser` skill 加入本機各 agent 的 skills 目錄；也可只以 npx 安裝 skill。
- 架構/技術：JavaScript（TSV）；桌面瀏覽器 App（macOS、Windows，Linux 在 roadmap）＋ agent skill；README 附與 browser-use、agent-browser 等工具的比較與 benchmark。
- 授權：MIT（TSV）；README 補充 repo 內容為 MIT，ego lite 瀏覽器本體為另行免費下載的軟體。
- 維護狀態：stars 29957、pushed 2026-12-27（2026-12-27 快照）。
- 優點：使用者與 agent 並行使用同一瀏覽器互不干擾；直接使用既有登入狀態、零設定；skill 形式可接多種 agent。
- 限制/風險：agent 能存取使用者真實登入狀態與分頁，權限邊界需使用者自行控管，誤操作可能影響已登入帳號；瀏覽器本體非 repo 內開源程式碼，授權與更新方式與 repo 不同；Linux 尚未支援。
- 通用適用場景：需要 agent 操作已登入網站（後台、文件、內部工具）且不想被占用瀏覽器的開發者與知識工作者。

## CyberTimon/RapidRAW
- 連結：https://github.com/CyberTimon/RapidRAW（fork 連結：https://github.com/ychu-git/RapidRAW）
- 來源：ychu-fork｜深度：README 已讀
- 定位：非破壞性、GPU 加速的 RAW 相片編輯器，定位為 Adobe Lightroom 的現代化替代方案。
- 主要功能：
  - 非破壞性 RAW 編輯與圖庫管理，含離線硬碟相片保留縮圖等功能。
  - 提供自 Lightroom 等軟體遷移的說明與共存使用方式。
  - AI 策略分四路：內建本機免費 AI 工具、自架 ComfyUI 整合、選配雲端訂閱服務、完全無 AI 模式。
- 架構/技術：TypeScript（TSV）前端（React）＋ Rust 核心、wgpu GPU 運算、Tauri 打包；桌面／行動 App（Windows、macOS、Linux、Android），提供預編譯下載。
- 授權：AGPL-3.0（TSV）；README 未另述與此不同的授權；選配雲端服務為訂閱制、與開源本體分開。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：GPU 加速與輕量打包；跨桌面與 Android；AI 功能可選本機、自架或完全關閉。
- 限制/風險：AGPL-3.0 對散布與網路服務使用有 copyleft 義務；RAW 格式、鏡頭校正與語言支援範圍需對照 README 清單確認；雲端 AI 為付費訂閱、影像可能外送雲端（選用時）。
- 通用適用場景：希望以開源工具進行 RAW 修圖與圖庫管理、或從 Lightroom 遷移的攝影者。

## data-privacy-stack/presidio
- 連結：https://github.com/data-privacy-stack/presidio
- 來源：qwzx-star｜深度：README 已讀
- 定位：偵測、遮蔽與匿名化文字、影像與結構化資料中個人敏感資訊（PII）的開源 SDK。
- 主要功能：
  - 識別文字中的信用卡號、姓名、地點、社會安全號碼等私人實體，並提供匿名化處理。
  - 模組化元件：Presidio Analyzer（分析）、Anonymizer（匿名化）、Image-Redactor（影像遮蔽）、Structured（結構化資料）。
  - 情境感知、可插拔、可自訂的管線，結合 NLP 與 pattern matching。
- 架構/技術：Python；函式庫／SDK（PyPI 套件）亦可作為服務運行；README 註明專案已遷移至新家（data-privacy-stack 組織）。
- 授權：MIT（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 12829、pushed 2026-12-27（2026-12-27 快照）。
- 優點：文字、影像、結構化資料三種型態都有對應模組；可自訂 recognizer 與匿名化策略；MIT 授權。
- 限制/風險：PII 偵測為機率性方法，存在漏檢與誤判，不能保證完全去識別化；偵測品質依語言與實體類型而異，需以自身資料驗證。README 未見明顯風險訊號（除上述方法性質）。
- 通用適用場景：文件／日誌／客服紀錄的去識別化、資料外送前預掃、隱私合規管線。

## debpalash/VoiceStudio
- 連結：https://github.com/debpalash/VoiceStudio
- 來源：ychu-star｜深度：README 已讀
- 定位：完全本機運行的開源 AI 語音工作室，定位為 ElevenLabs 的本機替代方案。
- 主要功能：
  - 語音複製（以參考錄音生成熟悉聲音）、語音設計（以文字描述生成聲音）、影片配音翻譯並對齊原時長。
  - 聽寫與轉錄（浮動聽寫 widget、本機轉錄）、有聲書與批次旁白佇列。
  - 本機 API、MCP、可重用 recipes 與 watch folders 等自動化介面；README 宣稱支援 646 種語言，另含本機音樂生成（ACE Music）。
  - 模型採可下載的 model packs，只需下載所需引擎。
- 架構/技術：Python；桌面／本機 App，可運行於筆電、桌機、伺服器與行動裝置；本機模型推論為主，另有 Pro（商業授權、跨機派工）與 Cloud 版本。
- 授權：AGPL-3.0（TSV）；README 補充：AGPL-3.0 App 本身免費且可依其條款商用，Pro 為閉源商業授權版本（需帳號）；授權不涵蓋模型權重，預設 OmniVoice 權重為非商業授權（CC-BY-NC），各模型授權須在使用前逐一確認。
- 維護狀態：stars 136244、pushed 2026-12-27（2026-12-27 快照）。
- 優點：語音複製、配音、轉錄、有聲書整合於單一本機工具；資料不需外送雲端；提供 API 與 MCP 自動化介面。
- 限制/風險：程式授權與模型權重授權不同，預設權重為 CC-BY-NC 非商業，商用前須逐模型查核；語音複製涉及他人聲音權利與濫用風險，README 設有 responsible use 說明；本機推論需相應 GPU／硬體資源；Pro／Cloud 為付費與帳號制。
- 通用適用場景：影片配音、有聲書製作、聽寫轉錄與語音內容生產，且偏好本機處理的創作者與團隊。

## earendil-works/pi
- 連結：https://github.com/earendil-works/pi（fork 連結：https://github.com/ychu-git/pi）
- 來源：ychu-fork｜深度：README 已讀
- 定位：極簡、可擴充的 AI agent harness，含統一 LLM API、agent loop、TUI 與 coding agent CLI。
- 主要功能：
  - 以 extensions、skills、prompt templates、themes 自訂行為，並可打包為 Pi packages 經 npm 或 git 分享。
  - 互動式使用、print／JSON 模式自動化、RPC 控制，或以 TypeScript SDK 建構應用程式。
  - 內建供應商以 `/login` 連接訂閱或 API key。
- 架構/技術：TypeScript；CLI／TUI＋SDK 的 monorepo（多個 packages）；需 Node.js 22.19 以上，安裝腳本釘選依賴版本，npm 安裝則不釘 transitive dependencies；README 含權限與容器化、供應鏈安全相關章節。
- 授權：MIT（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：核心極簡、擴充點明確；同一 harness 涵蓋互動、自動化與 SDK 三種用法；依賴釘選與供應鏈措施有文件說明。
- 限制/風險：刻意不內建 sub-agents、plan mode 等功能，需自行以套件補齊；agent 具本機工具執行能力，README 建議以容器化等方式控管權限；需各供應商訂閱或 API key，內容送往所選供應商；新貢獻者的 issue／PR 預設自動關閉、由維護者每日檢視。
- 通用適用場景：想自行組裝 coding agent 行為、或以 SDK 把 agent 嵌入自有工具的開發者。

## etimmyqq-lab/herdr-zh
- 連結：https://github.com/etimmyqq-lab/herdr-zh
- 來源：ychu-star｜深度：README 已讀
- 定位：herdr（AI 程式開發代理用終端機工作區管理工具）的非官方繁體中文（台灣）版。
- 主要功能：
  - 把 herdr 互動介面翻譯為繁體中文，其餘功能與官方版相同。
  - 提供安裝、更新、換回官方英文版的指令與版號對照說明。
  - README 列出翻譯範圍與已知限制，並說明翻譯問題回報管道。
- 架構/技術：Rust（TSV，與上游相同）；CLI／TUI 工具的在地化 fork build。
- 授權：Apache-2.0（TSV）；README 含授權章節，並明示本專案與 herdr 官方團隊無關、未經背書。
- 維護狀態：stars 41、pushed 2026-10-06（2026-12-27 快照）。
- 優點：繁體中文介面降低使用門檻；可隨時換回官方版；翻譯範圍與限制有文件說明。
- 限制/風險：非官方 build，更新節奏與上游官方版本可能有落差；問題須回報至本 repo 而非官方。README 未見明顯風險訊號（除上述非官方性質）。
- 通用適用場景：使用 herdr 管理 AI coding agent 終端機工作區、且偏好繁體中文介面的使用者。

## fhl-net/Kam-Ui-lim_1913_Kam-Ji-tian
- 連結：https://github.com/fhl-net/Kam-Ui-lim_1913_Kam-Ji-tian（fork 連結：https://github.com/ychu-git/Kam-Ui-lim_1913_Kam-Ji-tian）
- 來源：ychu-fork｜深度：README 已讀
- 定位：《甘字典》（1913 年廈門音新字典）的資料庫鏡像檔。
- 主要功能：
  - 提供甘字典的數位化字典資料，並連結線上查詢網站（台語信望愛字典站）。
  - 附 sql2csv 轉換腳本，可把資料庫匯出檔轉為 CSV。
  - 說明資料來源：中央研究院語言學研究所「閩客語典藏」計畫與台語信望愛合作，資訊技術由台語信望愛站提供，圖形調號 Unicode 字型來自拋荒台語文工作室並經允許使用。
- 架構/技術：Shell（TSV）；資料集＋轉換腳本，資料以資料庫匯出檔形式存放、可轉 CSV 再利用。
- 授權：TSV 為 MIT（repo 層級標示）；README 資料授權明示字典資料採創用 CC 姓名標示-非商業性-相同方式分享 3.0 台灣（CC BY-NC-SA 3.0 TW），程式與資料授權不同，使用資料須依 CC BY-NC-SA 條件。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2018-06-07（2026-12-27 快照）。
- 優點：歷史辭典數位化資料可直接取得並轉 CSV；資料授權與出處標示明確。
- 限制/風險：資料為 CC BY-NC-SA，商業使用受限且衍生作品須相同方式分享；pushed 時間為 2018 年，屬靜態鏡像、無持續更新跡象；README 篇幅短，欄位格式說明有限。
- 通用適用場景：台語歷史詞彙研究、辭典整合、台語文獻數位人文應用（非商業用途）。

## fhl-net/Lim-Chun-iok_2008_Tai-jip-Tua-su-tian
- 連結：https://github.com/fhl-net/Lim-Chun-iok_2008_Tai-jip-Tua-su-tian（fork 連結：https://github.com/ychu-git/Lim-Chun-iok_2008_Tai-jip-Tua-su-tian）
- 來源：ychu-fork｜深度：README 已讀
- 定位：《台日大辭典》台語譯本（林俊育譯編）的資料庫鏡像檔。
- 主要功能：
  - 提供台日大辭典台語譯本的數位化字典資料，並連結線上查詢網站。
  - 附 sql2csv 轉換腳本，可把資料庫匯出檔轉為 CSV。
  - 說明資料來源：中央研究院語言學研究所「閩客語典藏」計畫的一部分，資訊技術由台語信望愛站提供，圖形調號字型經允許使用。
- 架構/技術：Shell（TSV）；資料集＋轉換腳本，形式與同組織甘字典鏡像相同。
- 授權：TSV 為 MIT（repo 層級標示）；README 資料授權明示字典資料採創用 CC 姓名標示-非商業性-相同方式分享 3.0 台灣（CC BY-NC-SA 3.0 TW），程式與資料授權不同。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2018-10-04（2026-12-27 快照）。
- 優點：大型台語辭典譯本的數位資料可直接取得並轉 CSV；授權與出處標示明確。
- 限制/風險：資料為 CC BY-NC-SA，商業使用受限；pushed 時間為 2018 年，屬靜態鏡像；README 篇幅短，欄位格式說明有限。
- 通用適用場景：台語詞彙研究、歷史辭典對照、台語教材與數位人文應用（非商業用途）。

## g0v/itaigi
- 連結：https://github.com/g0v/itaigi（fork 連結：https://github.com/ychu-git/itaigi）
- 來源：ychu-fork｜深度：README 已讀
- 定位：iTaigi 愛台語網站（華台對照辭典／新台語運動）的舊版程式碼 repo。
- 主要功能：
  - 華語查詢台語說法的辭典網站前端與相關部署流程（README 含 run、deploy、測試機部署說明）。
  - 附 API 介面、正規化工作表等專案連結。
- 架構/技術：JavaScript（TSV）；Node.js 網站專案（README 記載 Node 4 以上、範例使用 Node 6），遵循 Airbnb coding style。
- 授權：TSV 未標示；README 末尾標示 MIT License（程式授權）；辭典資料本身授權在其他資料集另行標示（如 ChhoeTaigiDatabase 中 iTaigi 資料為 CC0）。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2022-12-06（2026-12-27 快照）。
- 優點：g0v 社群台語辭典專案的完整網站程式碼；MIT 授權。
- 限制/風險：README 開頭明示此為舊專案、已遷移至新專案 i3thuan5/itaigi 並由該工程團隊維護，本 repo 不再是現行版本；技術棧年代較久（Node 6 範例），直接部署需處理相容性。
- 通用適用場景：研究台語辭典網站的早期實作、或作為華台對照查詢服務的歷史參考；現行開發應以遷移後的新專案為準。

## g0v/moedict-data-twblg
- 連結：https://github.com/g0v/moedict-data-twblg（fork 連結：https://github.com/ychu-git/moedict-data-twblg）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把教育部《臺灣閩南語常用詞辭典》Excel 資料轉為機器可再利用的 CSV 與 JSON 格式的資料檔與轉換工具。
- 主要功能：
  - 產出 CSV、JSON（含 dict-twblg.json、dict-twblg-ext.json、index.json）與資料庫匯入流程，供萌典等應用使用。
  - 提供資料錯誤回報與更新流程：向教育部申請新資料、處理控制字元、以 csv2uni.pl 轉出 PUA 與 Unicode 版本。
  - 可用 Docker 建置並輸出 JSON，不需在本機安裝完整工具鏈。
- 架構/技術：Perl（TSV，csv2uni.pl）＋ Node／Makefile 匯入流程；資料集＋轉換腳本。
- 授權：TSV 未標示；README 分三層說明：辭典本文著作權為教育部所有，依創用 CC 姓名標示-禁止改作 3.0 臺灣（CC BY-ND 3.0 TW）釋出；「華語對照表」不屬於教育部授權範圍，係自網頁版取得、依著作權法第 50 條非營利教育目的使用；格式轉換與重新編排的編輯著作權（若有）由唐鳳以 CC0 釋出。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2023-05-02（2026-12-27 快照）。
- 優點：官方辭典資料的機器可讀格式，CSV／JSON 雙輸出；授權分層說明詳細；Docker 流程降低重現門檻。
- 限制/風險：辭典本文為 CC BY-ND，禁止改作，衍生編輯或改寫內容不在授權範圍；華語對照表授權基礎較弱（合理使用主張），再散布前需自行評估；資料更新依賴向教育部申請新版資料，非自動同步。
- 通用適用場景：台語辭典 App／網站、注音與羅馬字查詢工具、語言教學應用的官方詞彙資料來源（依 ND 條件原樣使用）。

## ghostty-org/ghostty
- 連結：https://github.com/ghostty-org/ghostty（fork 連結：https://github.com/ychu-git/ghostty）
- 來源：ychu-fork｜深度：README 已讀
- 定位：快速、功能豐富、跨平台的終端機模擬器，使用平台原生 UI 與 GPU 加速。
- 主要功能：
  - 標準相容的終端機模擬，兼顧效能、豐富視窗功能與各平台原生體驗。
  - 提供 libghostty：跨平台、零依賴的 C 與 Zig 函式庫，可嵌入其他應用程式或用於自建終端機。
  - 自有終端機控制序列擴充；crash report 以 Sentry envelope 格式（.ghosttycrash）保存，可上傳至使用者自己的 Sentry 帳號檢視。
- 架構/技術：Zig（TSV）；桌面 GUI App＋可嵌入函式庫（libghostty，C／Zig 介面）。
- 授權：MIT（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：效能、功能與原生 UI 三者兼顧的設計目標；libghostty 可重用於其他專案；MIT 授權。
- 限制/風險：自有控制序列需對應支援的程式才能發揮；crash report 內容涉及本機資訊，上傳前應檢視。README 未見明顯風險訊號（除上述一般性質）。
- 通用適用場景：日常開發終端機、需要 GPU 加速與原生介面的命令列工作環境，或嵌入終端機功能的桌面應用。

## GoogleChrome/modern-web-guidance-src
- 連結：https://github.com/GoogleChrome/modern-web-guidance-src
- 來源：ychu-star｜深度：README 已讀
- 定位：把現代 Web 平台最佳實務與瀏覽器相容性資料嵌入 coding agent 的 skill 集合（Modern Web Guidance）的原始碼 repo。
- 主要功能：
  - 以 skill 形式引導 agent 避開過時寫法、改用現代 Web 平台能力，涵蓋 CSS 與 Layout（150 項功能）、HTML 與 DOM（39 項）、JavaScript 與 APIs（95 項）等領域。
  - 可搜尋相關指南、依 ID 取回指南、掃描程式碼庫找出可現代化的舊模式（legacy-scan）。
  - 附 eval 結果與儀表板，用以驗證指南對 agent 行為的實際效果；有多種 skill packs。
- 架構/技術：TypeScript（TSV）；agent skill 集合＋CLI（npx 安裝精靈，需 Node.js 22 以上）；由 Google Chrome、Microsoft Edge、Mozilla Firefox 與 MDN 團隊共同維護（README 自述）；含 telemetry 與隱私說明章節。
- 授權：Apache-2.0（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 13119、pushed 2026-12-25（2026-12-27 快照）。
- 優點：內容來源為瀏覽器廠商與 MDN 團隊；附 eval 驗證而非僅文件宣稱；可先以搜尋／取回方式試用而不安裝。
- 限制/風險：本 repo 為原始碼與撰寫／校準／評估內容之處，發行版在 GoogleChrome/modern-web-guidance；含 telemetry，使用前應讀其隱私說明；指南內容隨 Web 平台演進需持續更新。
- 通用適用場景：使用 coding agent 開發網站、希望產出符合現代 Web 標準與相容性實務的前端團隊。

## gsd-build/get-shit-done
- 連結：https://github.com/gsd-build/get-shit-done（fork 連結：https://github.com/ychu-git/get-shit-done）
- 來源：ychu-fork｜深度：README 已讀（現行 README 僅為遷移公告）
- 定位：原為 Claude Code 用的 meta-prompting、context engineering 與 spec-driven development 系統（GSD，由 TÂCHES 開發，依 TSV 描述）。
- 主要功能：
  - 現行 README 不再記載功能，僅公告專案已遷移：GSD 以「GSD Core」之名在 Open GSD 儲存庫（open-gsd/gsd-core）繼續開發。
  - 原功能（依 TSV 描述）：輕量 meta-prompting、脈絡工程與規格驅動開發流程。
- 架構/技術：JavaScript（TSV）；agent 工作流程／提示系統；現行程式碼、issue 與 release 皆在遷移後的新 repo。
- 授權：MIT（TSV）；現行 README 未再述授權。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-07-30（2026-12-27 快照）。
- 優點：遷移公告明確指向新家，避免使用者停留在舊 repo。
- 限制/風險：本 repo 已非活躍開發地點，功能與文件須至 open-gsd/gsd-core 查證；僅憑本 repo 無法評估現行功能。
- 通用適用場景：尋找 GSD 現行版本的入口指引；實際使用應前往遷移後的新儲存庫。

## Hao0321/Editkin
- 連結：https://github.com/Hao0321/Editkin
- 來源：qwzx-star+ychu-star｜深度：README 已讀
- 定位：本機優先的影片編輯器，具可編輯時間軸、共享 EditGraph 與供 AI 工具使用的結構化指令；本 repo 為社群原始碼版。
- 主要功能：
  - 可編輯時間軸與結構化 AI 指令，agent 可經本機 MCP 工具準備、稽核、套用並渲染可編輯的剪輯計畫。
  - 搭配 Video Autopilot Kit 提供 agent 端剪輯規則與設計參考，Editkin 提供剪輯引擎、agent 做編輯決策。
  - 社群版含中性預設與合成示範素材；另有瀏覽器版建置說明。
- 架構/技術：TypeScript（TSV）；桌面編輯器＋本機 MCP 介面；部分進階渲染、字型、色彩轉換、字幕與原生模型功能需另行取得依賴。
- 授權：GPL-3.0（TSV）；README 公告（2026-11-05）：本 repo 原始碼停在 0.15.0-preview.20261029、維持 GPL 且不再更新；Editkin 0.16.0 起改為免費專有軟體（可商用），安裝檔經 Releases 下載。社群版不含維護者的私人創作包、音樂、個人 Skills、模型權重與簽署憑證。
- 維護狀態：stars 1490、pushed 2026-12-22（2026-12-27 快照）。
- 優點：剪輯計畫可編輯而非一次性輸出；本機優先、素材不需外送；舊版原始碼以 GPL 保留供社群續行開發。
- 限制/風險：開源版已凍結不再更新，現行版本為專有軟體，兩者授權與功能不同；進階功能依賴需另行取得；桌面 release 建置有額外條件（README 指向 BUILDING.md）。
- 通用適用場景：希望由 AI agent 依結構化計畫剪輯影片、且保留人工可修改時間軸的創作者。

## Hao0321/video-autopilot-kit
- 連結：https://github.com/Hao0321/video-autopilot-kit（fork 連結：https://github.com/ychu-git/video-autopilot-kit）
- 來源：ychu-fork｜深度：README 已讀
- 定位：原為 YouTube／短影音自動化框架（CapCut JSON＋ffmpeg 工具＋onboarding 問卷），現已退休。
- 主要功能：
  - 現行 README 為退休公告：Video Autopilot 已於 2026-11-19 退休、不再更新，剪輯改用 Editkin。
  - v0.29.0（退休版）僅剩說明文件、CHANGELOG 與退休公告 skill，無可執行程式；舊版 releases 仍保留可下載但不再維護。
  - 說明舊專案銜接方式（經 Editkin 剪輯的專案可在 Editkin 開啟續改）與移除舊 skill 的方法。
- 架構/技術：Python（TSV，為退休前實作）；現行 repo 為文件與公告 skill。
- 授權：MIT（TSV）；README 授權節明示 MIT。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：退休與遷移路徑說明完整，含舊專案與素材不受移除影響的保證；舊版仍可取得供參考。
- 限制/風險：專案已退休、不修問題，README 明示不建議再用；舊 skill 若未移除，agent 可能仍誤呼叫。
- 通用適用場景：查證此工具現況與遷移至 Editkin 的指引；新專案應直接使用 Editkin。

## iOfficeAI/AionUi
- 連結：https://github.com/iOfficeAI/AionUi（fork 連結：https://github.com/ychu-git/AionUi）
- 來源：ychu-fork｜深度：README 已讀
- 定位：開源的 AI Cowork 桌面應用，整合內建 agent 與多種 CLI agent，強調全天候自動化與遠端存取。
- 主要功能：
  - 內建 agent 零設定可用，含 PPT、Word、Excel 辦公助理；也可帶入既有 CLI agent（OpenClaw、Hermes、Claude Code、Codex、OpenCode 等 20+ 種）組成多 agent 團隊模式協作。
  - agent 可操作本機檔案、寫程式、瀏覽網頁與執行多步驟任務，使用者可檢視過程並核准。
  - 排程任務、生成成果即時預覽面板、手機遠端存取；支援自備任意 API key。
  - 可自訂助理與 skills 擴充。
- 架構/技術：TypeScript（TSV）；跨平台桌面 App；辦公文件能力由同組織 OfficeCLI 提供底層支援。
- 授權：Apache-2.0（TSV）；README 未另述與此不同的授權；部分模型方案（如合作推廣的 Kimi 方案）為第三方付費服務。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-09-09（2026-12-27 快照）。
- 優點：內建 agent 與外部 CLI agent 兩種模式並存；多 agent 團隊協作與排程自動化整合於單一 App；介面多語言（含繁體中文）。
- 限制/風險：agent 具完整檔案存取與任務執行能力，權限控管需使用者留意核准流程；遠端存取擴大暴露面，需評估網路與帳號安全；模型使用需自備 API key 或訂閱，內容送往所選供應商。
- 通用適用場景：希望在桌面環境統一調度多種 AI agent 處理辦公文件與自動化任務的使用者。

## iOfficeAI/OfficeCLI
- 連結：https://github.com/iOfficeAI/OfficeCLI（fork 連結：https://github.com/ychu-git/OfficeCLI）
- 來源：ychu-fork｜深度：README 已讀
- 定位：為 AI agent 設計的 Office 文件工具，以單一 binary 讀寫與自動化 Word、Excel、PowerPoint 檔案。
- 主要功能：
  - 建立與編輯 .docx／.xlsx／.pptx，不需安裝 Microsoft Office、無額外依賴。
  - 內建 HTML 渲染引擎，可把文件渲染為 HTML 或 PNG，讓 agent 以「渲染→檢視→修正」迴圈檢查版面。
  - 即時預覽：本機瀏覽器預覽隨文件修改即時更新。
  - 提供供 agent 讀取的 skill 檔，教 agent 安裝與使用全部指令；亦可經 AionUi 圖形介面以自然語言操作。
- 架構/技術：C#（TSV）；CLI 單一 binary（macOS／Linux／Windows，含 ARM64 版本），經 Homebrew、npm 或 Releases 下載安裝。
- 授權：Apache-2.0（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：單一 binary、免安裝 Office；渲染檢視迴圈讓 agent 能自我檢查文件外觀；跨平台含 ARM。
- 限制/風險：文件格式相容性與渲染保真度需以實際文件驗證，複雜版面可能與 Microsoft Office 有差異；agent 直接改寫文件時應保留備份。README 未見明顯風險訊號（除上述一般性質）。
- 通用適用場景：由 AI agent 或腳本批次產生、修改簡報／文件／試算表的自動化流程。

## juinwei7/Pixel-Crew
- 連結：https://github.com/juinwei7/Pixel-Crew
- 來源：ychu-star｜深度：README 已讀
- 定位：本機多 agent 控制台，把多個 Claude Code 與 Codex session 以像素風 NPC 呈現在同一個虛擬辦公室中管理。
- 主要功能：
  - 三種工作模式：Pixel Office（像素辦公室）、Professional Workbench（專業工作台，最多四窗格）、Black Window（真實 daemon-backed 終端機，版面與身分可持久保存）。
  - 即時觀看各 session 的輸出、思考與 tool call，並核准或拒絕權限請求。
  - 每終端機可個別設定帳號、模型、權限與字型；含可編輯的本機語音輸入、共享全域 Markdown 記憶、Boss Desk 任務日誌持久化。
  - Studio 工作區切換與唯讀 git 狀態摘要（分支、commit、dirty 檔案、ahead／behind）。
- 架構/技術：TypeScript（TSV）；本機 server＋web UI（WebSocket），驅動本機已安裝的官方 Claude Code／Codex CLI；README 含本機資料與安全性、目前限制等章節。
- 授權：MIT（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 41、pushed 2026-10-07（2026-12-27 快照）。
- 優點：不要求貼上 API key，認證與用量留在底層官方 CLI；多 session 狀態與核准集中管理；任務與報告可持久保存跨重啟。
- 限制/風險：依賴本機已安裝且已登入的官方 CLI，平台與 CLI 版本相容性需留意；多 agent 並行執行同樣涉及本機檔案與指令權限；專案規模較小（stars 41），維護持續性待觀察。
- 通用適用場景：同時運行多個 coding agent session、需要集中監看與核准的開發者。

## lightpanda-io/browser
- 連結：https://github.com/lightpanda-io/browser
- 來源：qwzx-star｜深度：README 已讀
- 定位：為 AI 與自動化從零打造的 headless 瀏覽器（非 Chromium／WebKit 分支，以 Zig 撰寫）。
- 主要功能：
  - 執行 JavaScript 的 headless 瀏覽，README benchmark 宣稱較 headless Chrome 記憶體約少 16 倍、速度約快 9 倍（933 個真實網頁、AWS EC2 m5.large 測試條件）。
  - 多種介面：dump URL、CDP server、WebDriver BiDi server、agent mode、原生 MCP 與 skill。
  - agent session 可匯出為 PandaScript（原生瀏覽器原語的 JavaScript），可重播且不耗 token。
- 架構/技術：Zig（TSV）；headless 瀏覽器 binary（Linux、macOS，Windows 經 WSL2），安裝管道含 Homebrew、APT、AUR、Nix、npm、pip、Docker 與原始碼建置；含 telemetry 章節。
- 授權：AGPL-3.0（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 43894、pushed 2026-12-27（2026-12-27 快照）。
- 優點：資源占用與速度以自動化場景最佳化；CDP／BiDi／MCP 介面齊全；腳本可由 agent 原型後固化重播。
- 限制/風險：非 Chromium 系，Web 平台相容性（WPT 覆蓋）與真實網站行為可能有差異，README 設有 Status 章節說明完成度；AGPL-3.0 對散布與網路服務使用有 copyleft 義務；含 telemetry，使用前應讀其說明。
- 通用適用場景：大量網頁擷取、agent 瀏覽自動化、CI 中的 headless 瀏覽需求。

## liyupi/github-claw
- 連結：https://github.com/liyupi/github-claw（fork 連結：https://github.com/ychu-git/github-claw）
- 來源：ychu-fork｜深度：README 已讀
- 定位：以 GitHub repo 為載體的 AI agent 工作空間模板，整合檔案式長期記憶、技能包與 GitHub Actions 自動化。
- 主要功能：
  - 檔案即記憶：MEMORY.md（長期記憶）、memory/ 每日日誌與任務追蹤，跨對話保留 agent 上下文。
  - 內建技能包：ui-ux-pro-max（設計系統）、ai-image-generation（多模型生圖）、seo-audit（SEO 審計），存放於 .agents/skills/。
  - GitHub Actions 自動化：每日 AI 技術摘要、Issue 智能分配、Copilot 編程 agent 自動接單等工作流。
  - 附兩個以此方式孵化的子專案範例（AI Guide 導航網站、多媒體處理平台）。
- 架構/技術：Python（TSV）；repo 模板＋skills＋GitHub Actions，搭配 Copilot 編程 agent 使用；子專案含 Flask／Vue 3／SQLite／FFmpeg 等技術棧。
- 授權：TSV 未標示；README License 節標示 MIT。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-04-21（2026-12-27 快照）。
- 優點：記憶、技能、自動化三件套以純 repo 檔案實現、易於複製；附實際孵化子專案可對照。
- 限制/風險：深度綁定 GitHub 與 Copilot 生態，自動化依賴 GitHub Actions 額度與 Copilot 訂閱；agent 自動接單與自動執行工作流涉及 repo 寫入權限，權限範圍需控管；技能包內容來自第三方彙整，使用前宜審閱。
- 通用適用場景：想以 GitHub 為中心建立具長期記憶與自動化流程的個人 AI agent 工作空間者。

## ManimCommunity/manim
- 連結：https://github.com/ManimCommunity/manim
- 來源：qwzx-star｜深度：README 已讀
- 定位：以程式精確製作數學解說動畫的 Python 框架（Manim 社群版，ManimCE）。
- 主要功能：
  - 以程式定義場景與動畫，產生數學概念的精確動畫影片，3Blue1Brown 影片即為此類工具的代表作。
  - 提供 CLI 參數、完整文件、Docker 映像與線上 Jupyter 試用環境。
- 架構/技術：Python；函式庫＋CLI；本機安裝需先安裝數項系統依賴（依文件指示），或使用 Docker／線上環境。
- 授權：MIT（TSV）；README 補充為雙重授權標示：MIT 授權，著作權分屬 3blue1brown LLC（LICENSE）與 Manim Community Developers（LICENSE.community）。
- 維護狀態：stars 45007、pushed 2026-12-26（2026-12-27 快照）。
- 優點：社群版持續開發、文件與功能較原版完整；動畫以程式定義、可版本控制與重現；MIT 授權。
- 限制/風險：與原作者 Grant Sanderson 維護的 3b1b/manim 為不同版本，安裝說明不可混用（README 特別警告）；本機安裝依賴較多；學習曲線以程式寫動畫為主。
- 通用適用場景：數學／科學解說影片、教學動畫與需要精確幾何動畫的內容製作。

## Mapika/decider
- 連結：https://github.com/Mapika/decider
- 來源：ychu-star｜深度：README 已讀
- 定位：不生成文字、專做「單次前向傳播型別化決策」的模型家族（由 Qwen3.5 微調），輸出校準過的機率分布。
- 主要功能：
  - 輸入 state 與一組型別化問題，一次前向傳播回傳每個問題的機率分布，無解碼、無解析、輸出不超出定義選項。
  - 三種決策型別：Choice（2–255 個選項）、Score（2–10 個描述等級）、Noul（yes 的機率）。
  - 支援文字與影像決策，模型權重經 Hugging Face 下載（首次使用自動下載，依 CUDA／MPS／CPU 選擇裝置）。
  - README 含校準方法、限制明述、自行訓練說明與 demo 紀錄。
- 架構/技術：Python（pip 套件 decider-ai，import 名 decider）；本機推論模型＋API（/v1/systemone 接受影像 assets）。
- 授權：Apache-2.0（TSV）；README License 節明示 Apache 2.0；基礎模型 Qwen3.5 的權重授權需另行確認其條款。
- 維護狀態：stars 1046、pushed 2026-10-20（2026-12-27 快照）。
- 優點：輸出為結構化機率、無自由生成的不確定性；單次前向傳播、延遲與成本可預測；限制有專節明述。
- 限制/風險：僅適用於答案集合可事先定義的決策，不生成文字；機率校準品質依領域而異，需以自身資料驗證；權重下載與推論需相應硬體；基礎模型授權需另查。
- 通用適用場景：客服分流、內容分類、評分與是／否判定等需要機率輸出的自動化決策環節。

## mathruffian-dot/taigi-teaching-agent
- 連結：https://github.com/mathruffian-dot/taigi-teaching-agent
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：依台灣 108 課綱與教育部規範、為本土語教師自動生成臺語教材的 AI Agent。
- 主要功能：
  - 教師輸入年級、主題、學習目標後，自動生成講義、測驗、離線互動網站／遊戲、教學影片與語音教材，含圖片生成。
  - 核心功能（臺羅標音、台語 TTS、內容檢核、教材生成）皆經統一指令入口 `python -m taigi` 操作，附環境健檢（doctor）與範例課黃金路徑。
  - 語音串接意傳「媠聲」TTS 整句合成與教育部辭典官方單詞音檔，並做臺羅標音檢核；離線或服務連不上時語音自動降級、文字教材不受影響。
  - 資料建置目標為蒐集、分類、分析中小學本土語官方教材，作為生成教材的知識基礎；repo 不含官方教材下載檔與生成成品。
- 架構/技術：Python 3.10+（需 ffmpeg；選配本機 Ollama＋SARC-Taigi-LLM-12b 做大綱生成，缺模型自動降級或用 Mock）；CLI／agent 操作介面，設定檔 config.json 不進 git；README 快速上手以 Windows PowerShell 為例。
- 授權：TSV 為 NOASSERTION（GitHub 未判定）；README 明示程式碼採 MIT License，串接的外部資源各依原條款：意傳「媠聲」為免費展示服務（限流 1 IP 每分鐘 3 句，量產或商用須洽意傳科技並標示語音來源）；教育部辭典音檔依教育部使用條款供教育用途、勿重新散布；本地備援 TTS facebook/mms-tts-nan 為 CC-BY-NC 4.0 非商業；教育部官方教材僅本地保存、不隨 repo 散布；教學影片字體源石黑體為 SIL OFL、不隨 repo 散布。產出教材須含年級、學習目標與課綱依據，正式 TTS 音訊須經本土語教師審聽。
- 維護狀態：stars 14、pushed 2026-09-04（2026-12-27 快照）。
- 優點：教材生成、標音檢核、語音與互動網站整合於單一流程；第三方授權與發布規範說明詳細；離線降級設計使文字教材不依賴網路。
- 限制/風險：程式授權與外部資源授權不同，TTS 展示服務有限流且商用須另行洽談、備援模型為非商業授權、官方音檔與教材不可重新散布；生成內容品質需教師審聽與把關；專案規模較小（stars 14）。
- 通用適用場景：本土語教師製作臺語講義、測驗、互動教材與語音素材的備課流程。

## microsoft/ai-agents-for-beginners
- 連結：https://github.com/microsoft/ai-agents-for-beginners（fork 連結：https://github.com/ychu-git/ai-agents-for-beginners）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Microsoft 出品的 AI agent 入門課程，12 堂課從基礎到建構 agent。
- 主要功能：
  - 12 堂結構化課程，每堂含教材與範例程式（Jupyter Notebook）。
  - 50+ 語言翻譯（含繁體中文台灣版），以 Co-op Translator 維護；README 提醒完整 clone 含全部翻譯、體積較大。
  - 附學習社群、其他相關課程（LangChain、Azure／MCP、生成式 AI 系列等）連結。
- 架構/技術：Jupyter Notebook（TSV）；課程教材 repo，範例以 Python notebook 為主。
- 授權：MIT（TSV）；README 未另述與此不同的授權；貢獻需同意 CLA，商標有專節說明。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：官方課程、結構完整；多語言翻譯涵蓋繁體中文；MIT 授權可自由使用教材。
- 限制/風險：課程範例可能需 Azure 等雲端服務帳號與額度；翻譯由自動化工具維護，細節以英文原文為準。README 未見明顯風險訊號（除上述一般性質）。
- 通用適用場景：AI agent 初學者自學、團隊內部訓練教材。

## miuuyy/codex-chatgpt-web
- 連結：https://github.com/miuuyy/codex-chatgpt-web（fork 連結：https://github.com/ychu-git/codex-chatgpt-web）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把 ChatGPT Web（含 Pro）模型接進 Codex 原生模型選單的啟動器，經使用者已登入的 ChatGPT Web session 運行。
- 主要功能：
  - 在 Codex 介面內選用帳號可用的 ChatGPT Web 模型，保留任務、圖片與串流體驗，不使用 Codex 額度。
  - Full harness 模式經 MCP 把 ChatGPT 連接到目前任務的檔案、終端機、工具與核准流程，對話與 Codex 任務綁定。
  - 啟動器內含瀏覽器與 runtime，不需另裝 Chrome、Node 等；安裝流程含登入與瀏覽器 smoke test。
- 架構/技術：TypeScript（TSV）；桌面啟動器 App＋內嵌瀏覽器 session＋MCP 橋接。
- 授權：MIT（TSV）；README 未另述與此不同的授權。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：在熟悉的 Codex 介面使用 ChatGPT Web 訂閱模型；Full harness 保留工具與核准流程；安裝自包含。
- 限制/風險：運行經 ChatGPT Web 登入 session，受該帳號訊息上限與條款約束，模型可用性依帳號與 workspace 而異；以網頁 session 驅動 agent 屬非官方整合方式，服務條款與介面變動可能影響可用性；任務檔案與工具經 MCP 暴露給模型，權限需控管。
- 通用適用場景：已訂閱 ChatGPT 且使用 Codex、希望在同一介面切換 Web 模型的使用者。

## msitarzewski/agency-agents
- 連結：https://github.com/msitarzewski/agency-agents（fork 連結：https://github.com/ychu-git/agency-agents）
- 來源：ychu-fork｜深度：README 已讀
- 定位：大量專門化 AI agent 人格／角色定義集合（The Agency），涵蓋前端、社群、行銷等各領域專家角色。
- 主要功能：
  - 每個 agent 具專門領域、個性、工作流程與交付物定義，可安裝至 Claude Code 目錄後以自然語言啟用。
  - 提供原生 App（macOS、Linux、Windows）瀏覽名冊並一鍵安裝至 Claude Code、Cursor、Codex、Gemini 等工具，自動更新。
  - 也可僅作參考資料閱讀，或複製單一分類使用。
- 架構/技術：Shell（TSV）；Markdown 角色定義集合＋安裝腳本／桌面 App。
- 授權：MIT（TSV）；README 明示免費且 MIT 授權，由作者與社群貢獻者維護、接受贊助。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-13（2026-12-27 快照）。
- 優點：角色涵蓋面廣、定義結構一致；安裝管道多元（App、腳本、複製）；MIT 授權。
- 限制/風險：角色定義為提示層內容，實際效果依宿主模型而異；大量角色需自行挑選與治理，避免提示衝突。README 未見明顯風險訊號。
- 通用適用場景：想為 coding／內容工作快速套用專門角色提示的個人與團隊。

## ombharatiya/ai-system-design-guide
- 連結：https://github.com/ombharatiya/ai-system-design-guide（fork 連結：https://github.com/ychu-git/ai-system-design-guide）
- 來源：ychu-fork｜深度：README 已讀
- 定位：AI 系統設計的完整參考指南，面向生產環境 AI 系統與面試準備。
- 主要功能：
  - 涵蓋 AI 系統設計、RAG 架構、LLM 工程、agentic AI、MCP 與 A2A 協定、模型選擇、評估（evals）與真實案例研究。
  - 依 AI 系統生命週期分章，附 203 題面試題庫、答題框架與深度專題指南。
  - 提供依目標分流的閱讀路徑（面試、RAG、agent、成本、治理合規等）。
- 架構/技術：文件型 repo（TSV language 空）；Markdown 指南＋外部搜尋網站。
- 授權：MIT（TSV）；README 未另述與此不同的授權；另有付費 1:1 模擬面試與指導服務與內容分開。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：生產實務與面試準備雙取向；章節結構與閱讀路徑清楚；持續更新（README 自述）。
- 限制/風險：內容含模型價格等時效性資訊，引用前需查證現況；屬彙整型指南，具體技術決策仍應回原始文件確認。README 未見明顯風險訊號（除上述一般性質）。
- 通用適用場景：AI 工程師系統設計學習、面試準備與團隊知識參考。

## OpenWhispr/openwhispr
- 連結：https://github.com/OpenWhispr/openwhispr（fork 連結：https://github.com/ychu-git/openwhispr）
- 來源：ychu-fork｜深度：README 已讀
- 定位：隱私優先的語音轉文字聽寫 App，定位為 WisprFlow 與 Granola 的開源替代方案。
- 主要功能：
  - 熱鍵聽寫：語音即時轉文字出現在游標處；含會議轉錄、筆記與 AI agent 動作。
  - 本機離線轉錄模型（OpenWhispr Ribbon 1、Whisper、NVIDIA Parakeet、Cohere Transcribe、Orukeet 等），音訊不離開裝置；也可選雲端處理（BYOK）換取速度。
  - 跨平台（macOS、Windows、Linux），Apple Silicon 支援 Core ML 加速，本機 Whisper 與清理支援 Metal／CUDA／Vulkan GPU 加速。
  - 企業控制選項（組織政策、SSO／SCIM、集中管理模型供應商）與免費／付費功能分界說明。
- 架構/技術：JavaScript（TSV）；桌面 App＋本機／雲端語音模型。
- 授權：MIT（TSV）；README License 節明示 MIT、個人與商業使用皆免費；付費／企業功能與雲端模型費用另計。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：本機模型使音訊不外送；模型選擇多元且可自備雲端 key；README 明示無資料收集、無 telemetry。
- 限制/風險：選用雲端模型時音訊會送往該供應商；本機模型品質與速度依硬體而異；企業功能為付費方案。
- 通用適用場景：日常聽寫輸入、會議轉錄與語音筆記，且重視隱私的使用者與團隊。

## perplexityai/bumblebee
- 連結：https://github.com/perplexityai/bumblebee（fork 連結：https://github.com/ychu-git/bumblebee）
- 來源：ychu-fork｜深度：README 已讀
- 定位：唯讀的開發者端點掃描器，盤點本機套件、擴充功能與開發工具的 metadata，檢查已知供應鏈入侵事件的暴露情形。
- 主要功能：
  - 回答狹窄但關鍵的問題：當 advisory 指名某套件／擴充／版本時，哪些開發者機器在本機 metadata 中出現吻合。
  - 讀取 lockfile、套件管理器安裝 metadata、擴充功能 manifest 與支援的 MCP JSON 設定，輸出結構化 NDJSON 元件紀錄；給定 exposure catalog 時標記精確吻合。
  - 三種掃描 profile（baseline、project、deep）對應不同對象與頻率；含 self-test 與範例 exposure catalog。
- 架構/技術：Go（1.25+，TSV Go）；單一靜態 binary、零非標準函式庫依賴；不執行套件管理器指令、不讀原始碼檔案；解析 MCP 設定時不輸出其中 env 區塊的憑證值。
- 授權：Apache-2.0（TSV）；README 含 License 章節，未另述與此不同的授權。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-07（2026-12-27 快照）。
- 優點：唯讀且不執行套件管理器、攻擊面小；零外部依賴、單一 binary 易於分發至端點；刻意不輸出設定中的憑證值。
- 限制/風險：僅涵蓋 macOS 與 Linux 開發者端點；只看本機 metadata，不判定實際執行或網路行為（與 SBOM、EDR 互補而非取代）；覆蓋生態以文件清單為準。
- 通用適用場景：供應鏈事件應變時快速盤點開發者機器暴露面、定期端點軟體資產清查。

## spacering-net/codeg
- 連結：https://github.com/spacering-net/codeg（fork 連結：https://github.com/ychu-git/codeg）
- 來源：ychu-fork｜深度：README 已讀
- 定位：協作式多 agent AI coding 工作空間，把多種 coding agent 的 session 彙整到同一介面並讓它們協作。
- 主要功能：
  - 內建二十種 agent（Claude Code、Codex、OpenCode、Pi、Grok Build 等），任何 ACP agent 皆可加入，統一以結構化對話呈現而非終端機。
  - 匯入、搜尋、續接各 agent 保存在本機的歷史 session，並可交接給不同 agent。
  - 跨 agent 以 @ 委派工作，或排入在各自 worktree 無人值守執行的 to-dos；個人助理具人格與記憶，可分派工作、追蹤 PR、彙報晨間摘要。
  - 部署型態含桌面 App、自架伺服器、Docker、行動裝置與 Telegram／Lark／WeChat 等聊天介面；含辦公文件、瀏覽器與電腦操作、CLI 與 CI、擴充功能等章節。
- 架構/技術：Rust（TSV）；桌面 App＋自架 server／Docker＋CLI；擴充可經擴充中心、npm 或 GitHub 安裝。
- 授權：Apache-2.0（TSV）；README License 節明示 Apache-2.0，並列出所用第三方專案（如 OfficeCLI、scientific-agent-skills 的 MIT 子集等）各依其授權。
- 維護狀態：stars 0（fork 快照值，不代表上游熱度）、pushed 2026-10-12（2026-12-27 快照）。
- 優點：多 agent 統一介面與 session 可攜性；委派與無人值守 to-dos 支援平行作業；部署型態多元。
- 限制/風險：自架 server 與聊天介面擴大暴露面，存取控制需自行設定；多 agent 無人值守執行涉及本機檔案與指令權限；各 agent 仍需其自身帳號／憑證，內容送往各供應商。
- 通用適用場景：同時使用多種 coding agent、需要跨 agent 協作與 session 管理的開發團隊與個人。

## sysprog21/zhtw-mcp
- 連結：https://github.com/sysprog21/zhtw-mcp
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：繁體中文（zh-TW）語言 linter，經 MCP 接入 AI coding 助理，攔截簡體／大陸用語的區域漂移。
- 主要功能：
  - 依三套台灣官方標準檢查：教育部《重訂標點符號手冊》修訂版（標點）、《國字標準字體》（字形）、兩岸詞彙正規化（詞彙選擇，依據 OpenCC 的 TWPhrases／TWVariants 資料集）。
  - 1100+ 條詞彙規則與 15 條大小寫規則編譯進 binary；歧義詞由 server 向所在 AI 助理請求協助判斷，不需額外 API key。
  - 提供預編譯 binary（macOS／Linux／Windows，附 SHA256SUMS）、Nix 與原始碼建置方式，註冊為 MCP client 使用。
- 架構/技術：Rust；MCP server 單一 binary；建置需 Python 3 產生 OpenCC 轉換表（非僅測試需求）。
- 授權：MIT（TSV）；README 明示 MIT-style 授權；詞彙規則依據 OpenCC 資料集，其授權條款需另行留意。
- 維護狀態：stars 521、pushed 2026-12-21（2026-12-27 快照）。
- 優點：規則依據教育部官方標準而非個人偏好；MCP 形式可直接嵌入 agent 工作流；單一 binary、無需額外 API key。
- 限制/風險：詞彙正規化屬規範性判斷，專有名詞與特殊語境可能需人工覆核；歧義判斷依賴宿主 AI 助理；Linux binary 需 glibc 2.39 以上。
- 通用適用場景：產出台灣繁體中文文件、介面文案與出版內容時的一致性檢查，尤其 AI 生成文字的把關。

## taigikeyboard/taigikeyboard
- 連結：https://github.com/taigikeyboard/taigikeyboard
- 來源：ychu-star｜深度：README 已讀
- 定位：跨平台台語輸入法「台語齒盤」（TaigiKeyboard），涵蓋行動、桌面、ChromeOS 與瀏覽器擴充。
- 主要功能：
  - 以白話字（POJ）、臺羅（TL）、台灣方音符號（TPS）輸入，輸出漢字或漢羅混寫。
  - 連續多音節輸入、調號／調號數字與變調處理。
  - 自動完成、iOS 與 Android 下一詞預測、自訂詞典與詞頻學習。
  - TL ↔ POJ ↔ TPS 無損轉換。
- 架構/技術：Rust（TSV）；輸入法（IME）：iOS／iPadOS App Store、Android Google Play／APK、macOS／Windows 官網下載、Linux（.deb／.rpm／Arch，Fcitx5 或 IBus）、ChromeOS 與 Chrome 擴充。
- 授權：Apache-2.0（TSV）；README 明示原始碼為 Apache License 2.0。
- 維護狀態：stars 72、pushed 2026-12-27（2026-12-27 快照）。
- 優點：平台覆蓋完整、同一輸入法跨裝置；三套拼音系統互轉無損；Apache-2.0 授權。
- 限制/風險：各平台安裝與啟用方式不同（尤其 Linux 輸入法框架設定）；詞頻學習與自訂詞典涉及本機輸入資料，隱私細節以專案文件為準。README 未見明顯風險訊號（除上述一般性質）。
- 通用適用場景：以 POJ、臺羅或方音符號書寫台語文的使用者，在手機與電腦上輸入漢字／漢羅文本。

## walidboulanouar/freefall
- 連結：https://github.com/walidboulanouar/freefall
- 來源：qwzx-star｜深度：README 已讀
- 定位：語音＋螢幕 agent，用說話指揮電腦點擊操作，定位為 OpenAI Skydive 的開源替代方案。
- 主要功能：
  - 串流螢幕與語音，邊說邊開始動作；快速判斷交給小型決策模型、大模型負責規劃。
  - 可接任意模型：OpenAI、Anthropic、Google Gemini、OpenRouter 或本機模型；本機語音處理選項使語音留在 Mac 上。
  - menu bar App 與 CLI 雙介面，可經 MCP 供其他 agent 呼叫；含 dry run（只印指令不注入事件）、doctor 診斷、Live mode（preview）等功能。
  - README 設有「什麼會離開你的電腦」與 Safety 專節，設定流程會說明傳送內容與對象並請求權限。
- 架構/技術：Python（TSV）；桌面 App（macOS 14 以上 Apple Silicon 為主，Windows／Linux 為 preview）＋CLI；需模型 API key 或本機模型（Ollama），另有免 key 的 Demo 模式。
- 授權：MIT（TSV）；README License 節明示 MIT。
- 維護狀態：stars 44871、pushed 2026-12-27（2026-12-27 快照）。
- 優點：模型供應商不限定；語音可本機處理；dry run 與權限說明等安全設計有文件。
- 限制/風險：螢幕與語音串流送往所選模型供應商（本機模型除外），敏感畫面需留意；agent 直接操作滑鼠鍵盤，誤動作影響真實系統；Intel Mac 不支援，Windows 安裝檔尚未簽署；README 警告有仿冒網站與 repo，下載來源須核對官方連結。
- 通用適用場景：以語音指揮桌面操作、無障礙輔助、或把電腦操作能力經 MCP 提供給其他 agent 的場景。

## WenyuChiou/awesome-agentic-ai-zh
- 連結：https://github.com/WenyuChiou/awesome-agentic-ai-zh
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：三語（繁中／英文／簡中）agentic AI 學習地圖，從 LLM 基礎到多 agent 系統，含 240+ 精選資源與實作範例。
- 主要功能：
  - 共用基礎 Stage 0–3（認識 agent、語言模型、提示詞設計、工具／連接／技能／記憶）後分三條路線：A 用 Personal Agent、B 用 Coding Agent、C 自己做 Agent，另有邊界／Harness／Loop 共用章與選修。
  - 每章含白話解說、第一個練習與下一步，並估計各路線學習週數（每週 5–8 小時）。
  - 附可執行範例（免費離線測試）、線上文件站與常用學習資源整理。
- 架構/技術：Python（TSV，範例程式）；文件型學習地圖＋範例 repo，三語 README 與文件站。
- 授權：MIT（TSV）；README 未另述與此不同的授權；收錄的外部資源各依其原授權，投稿流程會檢查授權、封存狀態與最近更新。
- 維護狀態：stars 9362、pushed 2026-12-27（2026-12-27 快照）。
- 優點：繁體中文原生學習路徑、依目標分流；練習導向而非純連結清單；三語版本齊全。
- 限制/風險：外部資源連結與工具現況隨時間變動，需定期維護（專案有回報機制）；學習週數為估計值。README 未見明顯風險訊號。
- 通用適用場景：中文使用者自學 AI agent、團隊新人訓練與課程設計參考。

## yt-dlp/yt-dlp
- 連結：https://github.com/yt-dlp/yt-dlp
- 來源：ychu-star｜深度：README 已讀
- 定位：功能豐富的命令列影音下載工具，支援數千個網站（youtube-dl 的 fork，基於已停止維護的 youtube-dlc）。
- 主要功能：
  - 下載影音並支援格式選擇、播放清單、字幕、縮圖、metadata 修改與後處理選項。
  - 網路與認證選項（含 netrc、cookie 相關認證、地理限制處理）、SponsorBlock 整合、extractor 參數與 plugin 機制。
  - 可作為 Python 函式庫嵌入其他程式（embedding 範例），亦提供獨立 binary 與 pip 安裝。
- 架構/技術：Python；CLI＋函式庫；強烈建議搭配 ffmpeg 等依賴做後處理與合併；release 含 PyInstaller 打包的獨立執行檔。
- 授權：Unlicense（TSV）；README Licensing 節補充：yt-dlp 本身為 Unlicense，但多數 release 檔案含其他專案程式碼、授權不同，其中 PyInstaller 打包執行檔含 GPLv3+ 程式碼，合併作品以 GPLv3+ 授權。
- 維護狀態：stars 218711、pushed 2026-12-26（2026-12-27 快照）。
- 優點：網站支援覆蓋廣、選項完整；CLI 與函式庫雙介面；社群維護活躍。
- 限制/風險：下載內容的著作權與各網站服務條款由使用者自行負責；認證功能涉及 cookie／帳號憑證，處理不當有帳號風險；release binary 與原始碼授權不同（GPLv3+ vs Unlicense），再散布時需留意；網站改版會使 extractor 失效，需持續更新。
- 通用適用場景：影音存檔、字幕與 metadata 擷取、媒體處理管線的前端下載環節（在合法授權範圍內使用）。

## 相關筆記

- [[notes/ai-tools/repo-analysis-2026-12-27-overview|273 領 REPO 通用詳細解析總覽（2026-12-27 快照）]]
