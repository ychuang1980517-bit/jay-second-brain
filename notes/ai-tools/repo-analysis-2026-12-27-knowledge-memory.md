---
title: REPO 詳細解析：知識庫／記憶／檢索／攝入（51 領）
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

# 知識、記憶與文件攝入：通用詳細解析（批次 3）

本檔為收藏倉庫的通用詳細解析之一批，主題涵蓋知識庫／LLM Wiki、agent 記憶、文件解析與攝入、程式知識圖譜及相關 agent 基礎設施，共 51 領。stars、pushed_at、language、license 為 2026-12-27 快照（assignments/3.tsv）；每領均實際讀取上游 repo 的 README 後撰寫，深度標示「README 已讀」表示已讀定位、功能、安裝／介面與授權相關段落；若讀取失敗會標示「深度：無 README／讀取失敗，僅 metadata」。本批 51 領 README 全數讀取成功。sources 含 ychu-fork 且 stars=0 者，stars 為 fork 快照值、不代表上游熱度，文中逐領註明。內容為客觀功能與事實整理，不含採用建議、排名或分級。

## AgriciDaniel/claude-obsidian
- 連結：https://github.com/AgriciDaniel/claude-obsidian
- 來源：ychu-star｜深度：README 已讀
- 定位：以 Claude Code 外掛把來源文件攝入 Obsidian，依 Karpathy LLM Wiki 模式維護互連 Markdown 知識圖譜。
- 主要功能：inbox 原始來源保留不動，AI 寫入附來源的連結筆記、索引與內容地圖；以引用回答 vault 問題並可將答案存回筆記；wiki-lint 檢查死連結、孤兒頁與知識缺口；15 個 skills、3 個 agents，支援多種 coding agent。
- 架構/技術：Python（TSV）；Claude Code plugin／agent skills 介面，需 Python 3.11+、Claude Code，視覺瀏覽用 Obsidian；資料為本機純 Markdown
- 授權：MIT。README 明示 MIT、無訂閱與追蹤；AI 工具本身費用另計
- 維護狀態：stars 17350、pushed 2026-12-24T12:50:11Z（2026-12-27 快照）
- 優點：純 Markdown 無雲端資料庫鎖定；原始來源與衍生筆記分離可追溯；跨多家 agent 可用
- 限制/風險：攝入品質取決於所用模型；內容會送交使用者選用的 AI 工具處理
- 通用適用場景：個人或團隊以 Obsidian 維護長期知識庫、文獻筆記與研究 wiki 者

## aiming-lab/AutoResearchClaw
- 連結：https://github.com/aiming-lab/AutoResearchClaw（fork：https://github.com/ychu-git/AutoResearchClaw）
- 來源：ychu-fork｜深度：README 已讀
- 定位：從研究想法到論文草稿的全自動／人機協作研究管線，含實驗執行與自我演化迴圈。
- 主要功能：23 個 stages、8 個 phases 的管線涵蓋構想、文獻、實驗、寫作；多領域專家 agent（高能物理、生物、統計等）與 Docker 通用執行器；6 種 human-in-the-loop 介入模式、主張查核與成本預算護欄；ARC-Bench 55 題基準與 skills 載入。
- 架構/技術：Python；CLI／管線框架，整合 OpenClaw、MetaClaw；需 LLM 憑證與實驗運算資源，領域模式依賴外部工具鏈（如 MadGraph5、COBRApy）
- 授權：MIT。README 明示 MIT；arXiv 論文另有其發表授權
- 維護狀態：stars 0、pushed 2026-10-07T07:21:55Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：端到端涵蓋研究流程且可中途人工介入；附公開基準與測試指南；多語言文件
- 限制/風險：自主執行實驗與寫作，結果需人工查核；運算與 API 成本、領域工具鏈複雜度高
- 通用適用場景：研究者探索自動化文獻—實驗—寫作流程，或評估 autonomous research 系統者

## Anil-matcha/Uncensored-AI-API
- 連結：https://github.com/Anil-matcha/Uncensored-AI-API
- 來源：ychu-star｜深度：README 已讀
- 定位：Muapi 上 abliterated／derestricted LLM API 的開發者指南與範例集合，非模型本身。
- 主要功能：21 個模型專屬 REST 端點與 8 組模型目錄；cURL／Python／JavaScript 範例；非同步 polling 與 SSE streaming 說明；OpenAI 相容 chat 路由、定價快照與限制說明。
- 架構/技術：無主要語言（文件與範例）；REST API 介面，需 Muapi API key（x-api-key header），按 token 計費
- 授權：MIT。文件與範例 MIT；Muapi 與各模型名稱屬其所有者，服務與模型使用受其條款約束
- 維護狀態：stars 1546、pushed 2026-11-25T06:15:26Z（2026-12-27 快照）
- 優點：端點、串流與計費流程集中整理；範例可直接改用；明示價格為日期快照需再確認
- 限制/風險：依賴第三方付費 API，模型可用性與價格會變；abliterated 模型輸出不受一般安全對齊約束，使用者需自行承擔合規與內容風險
- 通用適用場景：需要呼叫此類模型 API 並先了解端點、串流與成本的開發者

## apify/apify-mcp-server
- 連結：https://github.com/apify/apify-mcp-server
- 來源：qwzx-star｜深度：README 已讀
- 定位：Apify 官方 MCP server，讓 agent 透過 Apify Store 上千個現成 Actor 做網頁擷取與自動化。
- 主要功能：agent 搜尋 Actor、檢查輸入與定價、執行並讀取結構化結果；涵蓋社群、搜尋引擎、地圖、電商等擷取；工具按需載入而非全數塞入 context；託管（OAuth）與本機 stdio 兩種部署。
- 架構/技術：TypeScript；MCP server（遠端 mcp.apify.com 或 npm 本機套件），需 Apify 帳號／API token，Actor 執行另計費
- 授權：MIT。README 明示 MIT；Actor 本身與擷取資料受各自條款與目標網站規範約束
- 維護狀態：stars 22677、pushed 2026-12-27T08:13:55Z（2026-12-27 快照）
- 優點：單一連接取得大量現成擷取工具；官方維護、文件完整；可選載入工具控制 context
- 限制/風險：需帳號憑證且執行產生費用；擷取行為須遵守目標網站條款與隱私規範；資料經第三方平台
- 通用適用場景：agent 需要多網站結構化擷取、且不想逐站自建爬蟲的團隊

## bojieli/ai-agent-book
- 連結：https://github.com/bojieli/ai-agent-book（fork：https://github.com/ychu-git/ai-agent-book）
- 來源：ychu-fork｜深度：README 已讀
- 定位：《深入理解 AI Agent》開源書籍倉庫：全書正文、PDF／EPUB 與按章配套實驗程式。
- 主要功能：10 章由 Agent = LLM + 上下文 + 工具展開至工程實戰；111 個配套實驗；15 種語言版本與線上閱讀站；姊妹篇 AI Infra 連結。
- 架構/技術：Python（實驗程式）；書籍／文件集＋範例程式，實驗多需 LLM API 密鑰
- 授權：Apache-2.0。Apache-2.0；README 註明部分子專案可能有各自授權，翻譯為社群貢獻可能落後原版
- 維護狀態：stars 0、pushed 2026-10-07T07:51:14Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：正文、電子書與可執行實驗一體；多語言且持續修訂；章節結構完整
- 限制/風險：實驗需自備 API 密鑰與費用；翻譯版可能與中文原版不同步
- 通用適用場景：學習 AI Agent 原理與工程實踐、需要教材與動手實驗的讀者與講師

## colbymchenry/codegraph
- 連結：https://github.com/colbymchenry/codegraph（fork：https://github.com/ychu-git/codegraph）
- 來源：ychu-fork｜深度：README 已讀
- 定位：為 coding agent 預先建立本機程式知識圖譜，以語意查詢取代逐檔閱讀。
- 主要功能：跨檔符號、呼叫與相依關係索引，框架感知路由與 iOS／React Native 橋接；檔案變更自動同步索引；CLI、MCP 工具與函式庫三種介面；支援多家 coding agent。
- 架構/技術：C（TSV；README 另述 Rust kernel）；本機 CLI＋MCP server，安裝腳本或 npm，無需 Node.js 的獨立建置；100% 本機運作
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-07T07:54:11Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：本機運作不送出程式碼；自動同步免手動重建；介面型態齊全
- 限制/風險：安裝以 curl／PowerShell 腳本執行遠端程式碼，需自行驗證來源；索引正確性依語言支援程度而異
- 通用適用場景：大型 codebase 中以 agent 進行跨檔理解、影響分析的開發者

## denizsafak/abogen
- 連結：https://github.com/denizsafak/abogen（fork：https://github.com/ychu-git/abogen）
- 來源：ychu-fork｜深度：README 已讀
- 定位：以 Kokoro-82M TTS 把 EPUB、PDF、文字轉成附同步字幕的有聲書。
- 主要功能：多格式輸入（EPUB、PDF、文字、Markdown、字幕）轉語音；同步字幕、章節標記與 metadata；桌面 GUI、Web UI、容器與 JSON endpoints；聲音混合、佇列模式、Audiobookshelf 整合與可選 LLM 文字正規化。
- 架構/技術：Python；桌面／Web 應用與 CLI，依賴 espeak-ng、PyTorch（CUDA／CPU 變體），模型本機執行
- 授權：MIT。MIT；底層 Kokoro 模型 Apache-2.0，README 註明可商用
- 維護狀態：stars 0、pushed 2026-09-07T14:30:10Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：本機生成、字幕同步；安裝路徑涵蓋 Windows 腳本、uv 與容器；整合有聲書伺服器
- 限制/風險：需下載模型與 espeak-ng，GPU 版本對驅動版本敏感；語音品質與語言覆蓋受 Kokoro 模型限制
- 通用適用場景：把電子書與文件轉有聲書、需要同步字幕的個人與內容製作者

## DeusData/codebase-memory-mcp
- 連結：https://github.com/DeusData/codebase-memory-mcp（fork：https://github.com/ychu-git/codebase-memory-mcp）
- 來源：ychu-fork｜深度：README 已讀
- 定位：本機程式情報 MCP server，將程式碼、文件與基礎設施索引成持久知識圖譜。
- 主要功能：17 個 MCP 工具查詢符號、呼叫鏈與變更影響；158 種語言（TSV 描述）與 Hybrid LSP 型別解析；團隊共享圖譜 artifact；CLI 模式與可選視覺介面 CBM Lens（open beta）。
- 架構/技術：C 原生後端、單一靜態二進位、零相依；MCP server＋CLI，安裝器可設定多種 agent 用戶端；索引與查詢全本機、免 API key
- 授權：MIT。README 明示 MIT；安裝器會寫入所選 agent 的設定檔
- 維護狀態：stars 0、pushed 2026-10-13T01:41:28Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：零相依單檔部署；本機處理不需託管服務；跨服務追蹤呼叫與部署來源
- 限制/風險：安裝器改寫多家 agent 設定需逐項確認；CBM Lens 仍為 beta；圖譜品質依語言文法覆蓋而異
- 通用適用場景：在大型或多服務 repo 中以 agent 做結構查詢與影響評估的團隊

## docling-project/docling
- 連結：https://github.com/docling-project/docling
- 來源：qwzx-star｜深度：README 已讀
- 定位：文件解析工具，將多種格式文件轉為供生成式 AI 使用的結構化表示。
- 主要功能：解析 PDF、Office、HTML、EPUB、郵件、圖片、音訊、影片等格式；進階 PDF 版面、閱讀順序、表格、公式理解；輸出 Markdown、HTML、JSON、DocTags 等；OCR、VLM、ASR 支援，含 MCP server 與 API 服務（docling-serve）。
- 架構/技術：Python；函式庫＋CLI＋服務三種介面，整合 LangChain、LlamaIndex、Haystack 等；可本機／離線執行
- 授權：MIT。README 明示 MIT（codebase）；所用模型各有其授權
- 維護狀態：stars 72478、pushed 2026-12-27T07:26:10Z（2026-12-27 快照）
- 優點：格式覆蓋廣且輸出結構統一（DoclingDocument）；可本機處理敏感文件；生態整合多
- 限制/風險：進階解析需下載模型、運算資源較高；複雜版面仍可能解析錯誤需抽查
- 通用適用場景：文件攝入 RAG／agent 管線、需保留表格與版面結構的開發者

## eugeniughelbur/obsidian-second-brain
- 連結：https://github.com/eugeniughelbur/obsidian-second-brain
- 來源：ychu-star｜深度：README 已讀
- 定位：以 Obsidian vault 為持久記憶層的 agent skills 套件，跨多家 agent 共享同一組 Markdown 筆記。
- 主要功能：53 個指令：儲存對話、攝入連結／PDF／語音、語意搜尋、挑戰計畫、晨間簡報；Crew 共享日誌讓多家 agent 知道彼此做了什麼；可選排程 agent 修矛盾、補連結；多種 preset vault 結構。
- 架構/技術：Python（TSV）；Claude Code plugin／skills 為主，支援 Codex、Cursor 等 8 家 agent；核心指令免 API key，筆記為本機 Markdown
- 授權：MIT。README 明示 MIT 免費；作者另有付費電子報，非使用條件
- 維護狀態：stars 5801、pushed 2026-12-26T23:43:58Z（2026-12-27 快照）
- 優點：記憶以可讀 Markdown 保存、跨 agent 共用；指令覆蓋攝入到排程維護；免額外 API key
- 限制/風險：排程 agent 會自動改寫筆記，需留意變更審查；功能面大、設定項多；品質取決於所用模型
- 通用適用場景：以 Obsidian 為中心、希望多家 AI 工具共享長期記憶的使用者

## firecrawl/firecrawl
- 連結：https://github.com/firecrawl/firecrawl（fork：https://github.com/ychu-git/firecrawl）
- 來源：ychu-fork｜深度：README 已讀
- 定位：網頁搜尋、擷取與互動 API，讓 agent 取得乾淨 Markdown 或結構化資料。
- 主要功能：擷取 JS 重的動態頁面並輸出 Markdown／結構化資料／截圖；雲端版含搜尋、Interact、Agent 與 Alexandria 資料提供者；本機單一二進位（Local）含 MCP server；可自架完整伺服器。
- 架構/技術：TypeScript；API／SDK／CLI／MCP，雲端需 API key（有免 key 限額模式），自架需部署 apps/api 服務
- 授權：AGPL-3.0。主體 AGPL-3.0，SDK 與部分 UI 元件 MIT，README 註明須尊重網站政策與 robots.txt
- 維護狀態：stars 0、pushed 2026-10-07T07:46:45Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：本機、雲端、自架三種部署；輸出為 LLM 友善格式；SDK 覆蓋多語言
- 限制/風險：雲端用量計費且資料經第三方；擷取須遵守目標網站條款；AGPL 對網路服務散布有源碼揭露義務
- 通用適用場景：agent 需要規模化網頁擷取與搜尋、或自架擷取服務的團隊

## garrytan/gbrain
- 連結：https://github.com/garrytan/gbrain
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：跨 agent 共享、附引用的 Markdown 記憶層，以 MCP／CLI 存取，強調更正追蹤與時間有效性。
- 主要功能：決策存入後可跨 Claude Code、Codex、Cursor、ChatGPT 檢索；過時紀錄標記與引用追蹤更正；本機 PGLite 關鍵字搜尋＋型別知識圖譜免 key；Postgres 部署與託管版選項。
- 架構/技術：TypeScript；MCP server＋CLI，儲存為 Markdown＋PGLite／Postgres，合成回答用所連 agent 或 chat API key
- 授權：MIT。README 明示 MIT、可自架，另有託管服務
- 維護狀態：stars 34829、pushed 2026-12-27T09:10:23Z（2026-12-27 快照）
- 優點：記憶格式開放可檢視；免 key 本機模式；README 公開基準方法與負面結果（時間截止洩漏檢查未通過等）
- 限制/風險：基準為作者自測且部分為研究原型而非釋出版；語意檢索品質依部署與付費 embedding 而異
- 通用適用場景：多家 agent 需要共享同一份可引用、可更正的專案記憶者

## getzep/graphiti
- 連結：https://github.com/getzep/graphiti
- 來源：qwzx-star｜深度：README 已讀
- 定位：建構即時、時間感知知識圖譜（context graph）的 Python 框架，為 Zep 的開源核心。
- 主要功能：事實帶有效期視窗，關係變更保留完整歷史；episodes 保存原始資料供溯源；混合檢索（語意＋關鍵字＋圖遍歷）；自訂實體／邊型別（Pydantic），附 MCP 與 REST 參考伺服器。
- 架構/技術：Python；函式庫框架，需圖資料庫（Neo4j、FalkorDB、Neptune 等）與 LLM 供應商，支援多家模型與本機 LLM
- 授權：Apache-2.0。Apache-2.0（TSV）；README 未另設授權章節，商業託管版為 Zep
- 維護狀態：stars 33956、pushed 2026-12-25T07:22:16Z（2026-12-27 快照）
- 優點：時間維度與溯源設計完整；增量更新免全圖重算；資料庫與模型可替換
- 限制/風險：需自備圖資料庫與 LLM 憑證並承擔抽取成本；低併發建議顯示供應商速率限制敏感；進階功能在商業版
- 通用適用場景：建構個人化 agent、客服或企業知識圖譜且事實隨時間變化的開發者

## google-research/harness2
- 連結：https://github.com/google-research/harness2
- 來源：qwzx-star｜深度：README 已讀
- 定位：Google Research 的遞迴 agent harness 最佳化框架，在固定模型權重下改進 harness 本身。
- 主要功能：任務層遞迴以 Propose–Probe–Compose 對比精煉執行 harness，免 ground-truth 回饋；harness 層遞迴累積經驗教訓；8 個可編輯元件（prompt、guardrails、memory、skills 等）；支援 OpenCode／Codex 執行器與三個專業基準。
- 架構/技術：Python；研究框架／基準執行工具，需模型 API 與網路存取設定
- 授權：Apache-2.0。README 明示 Apache-2.0，附 disclaimer
- 維護狀態：stars 33648、pushed 2026-11-02T02:17:27Z（2026-12-27 快照）
- 優點：方法與基準結果公開可重現；元件化拆解 harness；不需訓練模型
- 限制/風險：研究性質，基準增益不保證遷移到其他任務；執行需模型費用與較長運算
- 通用適用場景：研究 agent harness 設計與自我改進機制的研究者

## GoogleCloudPlatform/knowledge-compiler
- 連結：https://github.com/GoogleCloudPlatform/knowledge-compiler
- 來源：qwzx-star｜深度：README 已讀
- 定位：把簡報、PDF、Office 文件與工作階段編譯成本機 Markdown 知識庫（OKF v0.3）與 3D 圖譜檢視器。
- 主要功能：文件與長會話編譯成互連 Markdown 供跨 session 記憶；事實更新保留原始紀錄不改寫歷史；10 個可攜 agent skills 與 CLI；60 FPS WebGL 圖譜工作台與可選 MCP server。
- 架構/技術：Python；CLI＋skills＋WebGL 檢視器，輸出純 UTF-8 Markdown，支援多家 coding agent 與 Obsidian；本機優先、零雲端後端
- 授權：Apache-2.0。README 明示 Apache-2.0；OKF 為 Google Cloud 開放格式
- 維護狀態：stars 951、pushed 2026-12-24T19:08:37Z（2026-12-27 快照）
- 優點：格式開放無鎖定；歷史與現行事實分層；跨工具可攜
- 限制/風險：編譯品質取決於模型；3D 檢視器為輔助介面，大型庫效能需實測
- 通用適用場景：專案文件量大、希望 agent 跨 session 保留上下文的個人與團隊

## hardness1020/learn-agent-architecture
- 連結：https://github.com/hardness1020/learn-agent-architecture（fork：https://github.com/ychu-git/awesome-agent-architecture）
- 來源：ychu-fork｜深度：README 已讀
- 定位：逐節拆解現代 AI agent harness 架構的學習型倉庫，附可執行 demo。
- 主要功能：依 loop、tools、memory、permissions、context、tasks、interfaces 分節；每節以問題—機制—各系統實作—失效模式四段講解；對照 Claude Code 等真實系統；src 逐節 diff 呈現新增機制，附 demo.py。
- 架構/技術：Python；文件＋教學程式碼，無需服務部署
- 授權：MIT。README 徽章標示 MIT
- 維護狀態：stars 0、pushed 2026-10-07T07:27:12Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：結構化對照真實系統；程式碼可執行且 diff 教學法直觀；另有記憶、harness、eval 姊妹 repo
- 限制/風險：教學內容對特定系統版本的描述會隨上游改版過時；非可直接部署的產品
- 通用適用場景：想理解 agent 架構原理、而非直接採用框架的開發者

## headroomlabs-ai/headroom
- 連結：https://github.com/headroomlabs-ai/headroom
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：在工具輸出、log、檔案與 RAG chunk 送進 LLM 前先壓縮，減少 input token。
- 主要功能：函式庫 compress()（Python／TypeScript）、proxy、agent wrap、MCP server 四種介面；跨 agent 共享記憶與去重；headroom learn 從失敗 session 挖掘修正；實測數字公開（情境 21–57%、重複 JSON 90%+）。
- 架構/技術：Python 為主（npm SDK 需 proxy）；本機壓縮、不外送內容，可離線模式；支援多家 coding agent
- 授權：Apache-2.0。README 明示 Apache-2.0
- 維護狀態：stars 82649、pushed 2026-12-26T22:08:24Z（2026-12-27 快照）
- 優點：介面型態齊全、零改碼 proxy 路徑；壓縮在本機；公開量測方法
- 限制/風險：散文類內容壓縮率低；壓縮可能遺失細節，README 建議以 retrieve 取回原文核對；proxy 模式多一層本機服務
- 通用適用場景：agent 工具輸出量大、想降低 token 成本的開發者與團隊

## jason-effi-lab/karpathy-llm-wiki-vault
- 連結：https://github.com/jason-effi-lab/karpathy-llm-wiki-vault（fork：https://github.com/ychu-git/karpathy-llm-wiki-vault）
- 來源：ychu-fork｜深度：README 已讀
- 定位：依 Karpathy LLM Wiki 理念的 Obsidian 知識庫範本，含 raw／wiki 分層與三個自訂 skills。
- 主要功能：raw 收件箱（文章、論文、轉錄、會議）處理後歸檔；wiki 層含 index、log、concepts、entities、sources、syntheses；/ingest 編譯、/query 雙鏈引用回答、/lint 健康檢查；CLAUDE.md 定義讀寫權限與 schema。
- 架構/技術：無主要語言（Markdown vault＋Claude Code skills）；在 Obsidian 開啟、以 Claude Code 或 Claudian 外掛操作
- 授權：未標示。未標示（TSV 與 README 均無授權聲明）；知識來源列 Gemini／Anthropic 等文件
- 維護狀態：stars 0、pushed 2026-04-13T10:49:55Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：分層與權限劃分清楚；結構可直接複製調整；指令面精簡
- 限制/風險：無授權聲明，散布與再利用權利不明；內容量小、屬範本性質；依賴 Claude Code 工作流
- 通用適用場景：想快速起步 LLM Wiki 型 Obsidian 知識庫的使用者

## karpathy/autoresearch
- 連結：https://github.com/karpathy/autoresearch
- 來源：qwzx-star+ychu-star｜深度：README 已讀
- 定位：Karpathy 的自主研究實驗：讓 agent 在單 GPU nanochat 訓練上整夜自行實驗迭代。
- 主要功能：agent 修改 train.py、訓練 5 分鐘、依指標保留或捨棄變更並重複；以 program.md 而非程式碼定義研究組織；prepare.py 固定資料準備與評估；附實驗 log。
- 架構/技術：Python；研究腳本，需單張 GPU 與 coding agent；刻意保持三檔案極簡結構
- 授權：未標示。TSV 未標示；README 授權章節標示 MIT
- 維護狀態：stars 103005、pushed 2026-03-26T00:07:37Z（2026-12-27 快照）
- 優點：概念與程式極簡、易讀易改；program.md 作為 agent 指令介面具示範性；衍生 fork 多
- 限制/風險：需 GPU 硬體；自主改碼與長時間執行需監控成本與結果；僅適用此訓練設定
- 通用適用場景：研究 autonomous research 迴圈與 agent 實驗管理的開發者

## kepano/kepano-obsidian
- 連結：https://github.com/kepano/kepano-obsidian
- 來源：qwzx-star+ychu-star｜深度：README 已讀
- 定位：Obsidian 創辦人 kepano 的個人 vault 範本，示範由下而上的筆記組織方式。
- 主要功能：下載解壓即為可用 vault；以屬性、連結與資料夾組織興趣主題；附作者說明文章連結。
- 架構/技術：無程式語言（Markdown vault 範本）；Obsidian 開啟使用
- 授權：MIT。MIT（TSV）；README 未另述授權細節
- 維護狀態：stars 7560、pushed 2026-01-09T00:01:53Z（2026-12-27 快照）
- 優點：結構來自長期實際使用；非教條、可取用部分改造；上手成本低
- 限制/風險：屬個人範本，無自動化功能；組織方式未必適合所有人
- 通用適用場景：想參考成熟 Obsidian 組織方式的新手與進階使用者

## kepano/obsidian-minimal
- 連結：https://github.com/kepano/obsidian-minimal
- 來源：qwzx-star｜深度：README 已讀
- 定位：Obsidian 主題 Minimal，提供高度可自訂的低干擾介面。
- 主要功能：桌面／行動／平板支援，含真黑 OLED 背景；搭配 Minimal Theme Settings、Hider、Style Settings 外掛調整色彩字體；helper classes 支援表格、卡片版面與圖片格；支援 Calendar、Dataview、Kanban 等外掛。
- 架構/技術：CSS；Obsidian 社群主題，經設定介面安裝
- 授權：MIT。README 明示 MIT，散布須保留版權與授權聲明
- 維護狀態：stars 6006、pushed 2026-11-12T18:09:03Z（2026-12-27 快照）
- 優點：官方最佳主題獎；自訂彈性高且文件站完整；外掛相容面廣
- 限制/風險：完整功能需另裝 companion 外掛；自訂選項多需時間調校
- 通用適用場景：Obsidian 使用者追求簡潔介面與版面自訂者

## KevinChu1110/driftnet
- 連結：https://github.com/KevinChu1110/driftnet
- 來源：ychu-star｜深度：README 已讀
- 定位：書籤／連結知識庫：把聊天、瀏覽器分享的連結收進本機目錄，摘要、分類並可搜尋。
- 主要功能：從 LINE、Slack、Discord、Telegram、Chrome 收集連結；有模型時追蹤貼文所談專案、產生摘要與建議資料夾，無模型仍可保存；桌面 app（免終端機）、Chrome 擴充、iPhone app；MCP server 供 agent 共用目錄，分享前連結警訊檢查。
- 架構/技術：TypeScript；本機應用（Node.js 22.19+ 或桌面 app），無需帳號與自架伺服器；模型可選接
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 27、pushed 2026-12-26T15:49:44Z（2026-12-27 快照）
- 優點：本機優先、無帳號；收集來源涵蓋常用聊天與瀏覽器；無模型也能用
- 限制/風險：專案較新、星數低；摘要品質依所接模型；跨裝置同步方式需查文件確認
- 通用適用場景：常在聊天與社群存連結、事後想找回主題的使用者

## khoj-ai/khoj
- 連結：https://github.com/khoj-ai/khoj（fork：https://github.com/ychu-git/khoj）
- 來源：ychu-fork｜深度：README 已讀
- 定位：自架個人 AI 應用，整合個人知識庫與網路搜尋，可擴展至多使用者雲端部署。
- 主要功能：索引 Markdown、Org、PDF、Word、Notion、GitHub 與圖片並結合網路搜尋；自訂 agent、深度研究迴圈與排程簡報；語音對話與圖片生成；瀏覽器、Obsidian、Emacs 介面，多種認證（OAuth／OIDC／magic link）。
- 架構/技術：Python；Web 應用，Docker 部署為主，pip 安裝需 PostgreSQL＋pgvector；支援雲端與本機 LLM（Ollama 等）
- 授權：AGPL-3.0。AGPL-3.0（TSV）；README 未另設授權章節
- 維護狀態：stars 0、pushed 2026-10-07T07:19:48Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：模型與資料來源彈性高；自架掌握資料；功能面完整
- 限制/風險：README 明示進入維護模式（maintenance mode），新開發轉向姊妹專案 Pipali；自架需維運資料庫與認證；AGPL 網路服務義務
- 通用適用場景：想自架個人知識庫 AI、且接受維護模式狀態的使用者

## KnowifyLab/Understand-Anything
- 連結：https://github.com/KnowifyLab/Understand-Anything（fork：https://github.com/ychu-git/Understand-Anything）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Claude Code 外掛，以多 agent 管線把 codebase 或知識庫轉成可探索的互動知識圖譜。
- 主要功能：檔案、函式、類別、相依關係成圖，節點附白話摘要與導覽；domain view 對照業務流程；/understand-knowledge 解析 LLM wiki 的 wikilink、實體與主張；圖譜可分享連結或團隊私有地圖（雲端付費方案）。
- 架構/技術：TypeScript；Claude Code plugin 為主，支援 Codex、Cursor、Copilot、Gemini CLI 等；互動 dashboard 呈現
- 授權：MIT。README 明示 MIT；雲端分享為付費服務
- 維護狀態：stars 0、pushed 2026-10-07T08:10:15Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：程式與知識庫兩種圖譜；導覽式學習取向；多平台安裝文件
- 限制/風險：分析品質與成本取決於模型；大型 repo 全量分析耗時；雲端分享涉及資料上傳與費用
- 通用適用場景：新加入大型專案、或想視覺化知識庫結構的開發者與團隊

## langchain-ai/openwiki
- 連結：https://github.com/langchain-ai/openwiki（fork：https://github.com/ychu-git/openwiki）
- 來源：ychu-fork｜深度：README 已讀
- 定位：CLI 工具，為 codebase 與知識來源撰寫並維護互連 Markdown wiki，供 agent 與人共讀。
- 主要功能：repo wiki 事實追溯來源證據、增量更新；多 repo wiki 工作區連結與跨庫搜尋（MCP）；平行頁面 worker 與可續跑更新；個人知識與排程更新，OKF v0.3 可攜輸出與圖譜檢視。
- 架構/技術：TypeScript；獨立 CLI（Node.js 22.22+）或嵌入 coding agent 使用其已認證模型 session；輸出 Markdown
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-07T07:50:58Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：文件與 agent 上下文共用同一 wiki；來源證據與可續跑設計；免另設模型供應商（嵌入模式）
- 限制/風險：獨立 CLI 需自備模型供應商設定；生成文件正確性需抽查；telemetry 設定需留意
- 通用適用場景：維護大型 repo 文件、希望 agent 上下文與文件同步的團隊

## mem0ai/mem0
- 連結：https://github.com/mem0ai/mem0
- 來源：qwzx-star｜深度：README 已讀
- 定位：AI agent 記憶層基礎設施，提供可嵌入應用的持久個人化記憶。
- 主要功能：單次 ADD-only 抽取、實體連結、多訊號檢索（語意＋BM25＋實體）與時間感知排序；SDK 整合多框架；託管平台與開源 SDK 雙軌；公開 LoCoMo、LongMemEval 等基準與評估框架。
- 架構/技術：Python 為主（另有 JS SDK）；函式庫＋託管 API，需 LLM 與向量儲存設定
- 授權：Apache-2.0。README 明示 Apache-2.0；README 註明基準分數為託管平台（含專有最佳化），開源 SDK 不保證相同數字
- 維護狀態：stars 71026、pushed 2026-12-16T11:30:24Z（2026-12-27 快照）
- 優點：API 簡單、整合面廣；基準與評估框架公開；生產導向文件
- 限制/風險：最佳數字來自託管版，開源版效果需自行量測；需模型與儲存成本；記憶抽取涉及使用者資料治理
- 通用適用場景：為聊天機器人、客服或 agent 產品加入長期記憶的開發者

## MemPalace/mempalace
- 連結：https://github.com/MemPalace/mempalace（fork：https://github.com/ychu-git/mempalace）
- 來源：ychu-fork｜深度：README 已讀
- 定位：本機優先 AI 記憶系統，逐字保存對話並以語意搜尋取回，不做摘要改寫。
- 主要功能：原文逐字儲存，wings／rooms／drawers 結構化索引；可插拔後端（預設 ChromaDB）；MCP server 與 auto-save hooks；四個 skills 引導安裝、回憶與任務委派；知識圖譜功能。
- 架構/技術：Python；本機套件＋MCP，零 API 呼叫可運作；可選共享 hub 模式
- 授權：MIT。README 明示 MIT；README 警告有冒充網站，官方來源僅 GitHub、PyPI 與指定文件站
- 維護狀態：stars 0、pushed 2026-10-07T07:21:01Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：逐字保存避免摘要失真；本機運作資料不外送；後端可替換
- 限制/風險：逐字保存使儲存與檢索量隨對話成長；Claude Code session 需正確設定 hooks 才不遺失；冒充網站風險需認明官方來源
- 通用適用場景：希望完整保留對話原文並跨 session 檢索的使用者

## microsoft/graphrag
- 連結：https://github.com/microsoft/graphrag
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：Microsoft Research 的圖形化 RAG 系統，以知識圖譜增強 LLM 對私有資料的推理。
- 主要功能：非結構化文本抽取實體與關係建圖；社群摘要支援全局問題回答；CLI 快速開始與 prompt tuning 指引；模組化管線可調整。
- 架構/技術：Python；函式庫＋CLI，需 LLM API 進行索引與查詢
- 授權：MIT。MIT（TSV）；README 未另設授權章節，註明為研究示範、非官方支援產品
- 維護狀態：stars 37520、pushed 2026-12-21T00:48:42Z（2026-12-27 快照）
- 優點：方法論與論文公開；適合全局彙整型問題；模組可替換
- 限制/風險：README 明示大致進入維護模式、不接受新功能 PR；索引成本高，官方警告先小規模試行；prompt 需依資料調校
- 通用適用場景：研究 GraphRAG 方法、處理敘事型私有資料問答的開發者

## microsoft/markitdown
- 連結：https://github.com/microsoft/markitdown（fork：https://github.com/ychu-git/markitdown）
- 來源：ychu-fork｜深度：README 已讀
- 定位：輕量 Python 工具，將多種檔案與 Office 文件轉為 Markdown 供 LLM 使用。
- 主要功能：支援 PDF、PowerPoint、Word、Excel、圖片、音訊、HTML、CSV／JSON／XML、ZIP、YouTube URL、EPUB；保留標題、清單、表格、連結結構；函式庫與 CLI 介面；圖片描述與語音轉錄可接雲端服務。
- 架構/技術：Python 3.10–3.14；函式庫＋CLI，本機轉換為主
- 授權：MIT。MIT（TSV）；README 未另設授權章節
- 維護狀態：stars 0、pushed 2026-10-07T07:20:13Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：安裝輕量、格式覆蓋廣；輸出 token 效率高；微軟維護
- 限制/風險：README 明示以當前程序權限做 I/O，未受信任環境需自行清理輸入；高保真人類閱讀轉換非其目標；部分功能依賴雲端服務
- 通用適用場景：文件攝入 LLM 管線、需要快速 Markdown 化的開發者

## microsoft/tgrep
- 連結：https://github.com/microsoft/tgrep（fork：https://github.com/ychu-git/tgrep）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Trigram 索引 grep，client／server 架構加速大型 codebase 的 regex 搜尋。
- 主要功能：本機索引後快速 regex 搜尋，server 模式自動增量更新；無 server 時依序用索引或掃描檔案系統；整合於 GitHub Copilot CLI；索引路徑與 symlink 安全檢查。
- 架構/技術：Rust；CLI＋本機 server，索引存於 .tgrep/（應加入 .gitignore）
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-07T07:52:01Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：大型 repo 搜尋速度快；安全邊界（不跟隨子目錄 symlink 等）寫明；無索引時自動退回掃描
- 限制/風險：索引可能落後檔案變更，強一致查詢需 --no-index；索引目錄不可提交或散布
- 通用適用場景：在大型 codebase 頻繁全文搜尋的開發者與 agent 工具

## mksglu/context-mode
- 連結：https://github.com/mksglu/context-mode
- 來源：qwzx-star｜深度：README 已讀
- 定位：本機外掛，把工具輸出隔離在 coding agent context 之外，以沙箱與 SQLite FTS5 檢索。
- 主要功能：工具在沙箱執行、完整輸出存本機 SQLite，agent 只取所需片段；Code Mode 以腳本處理資料、僅回傳列印結果；支援 11 種 coding agent；零 telemetry、可離線運作。
- 架構/技術：JavaScript；agent 外掛／hooks＋本機沙箱，索引存於 ~/.context-mode；另有付費託管 Gateway 服務
- 授權：NOASSERTION。TSV 為 NOASSERTION；README 明示 Elastic License 2.0（source-available，非 OSI 開源），禁止以託管服務形式提供等三項保留權利
- 維護狀態：stars 44742、pushed 2026-12-27T04:25:34Z（2026-12-27 快照）
- 優點：本機運作、資料不外送；跨多家 agent；公開採用統計
- 限制/風險：授權非開源，商用散布與託管受限；沙箱執行工具輸出仍需留意指令安全；Gateway 為另行付費服務
- 通用適用場景：coding agent 工具輸出量大、想控制 context 與成本的使用者

## nanocoai/nanoclaw
- 連結：https://github.com/nanocoai/nanoclaw（fork：https://github.com/ychu-git/nanoclaw）
- 來源：ychu-fork｜深度：README 已讀
- 定位：輕量 OpenClaw 替代方案，agent 在容器中隔離執行並連接多種訊息平台。
- 主要功能：每個 agent 獨立 Linux 容器與檔案系統隔離；連接 WhatsApp、Telegram、Slack、Discord、Gmail；記憶與排程工作；Slack 每 agent 獨立 app 身分；基於 Anthropic Agents SDK。
- 架構/技術：TypeScript；自架服務，需 Node.js、pnpm 與容器環境；訊息平台需各自設定
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-07T07:22:27Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：程式碼量小可理解；OS 層隔離而非僅權限檢查；多平台訊息整合
- 限制/風險：自架需維運容器與各平台憑證；agent 具訊息與檔案存取，隔離設定需正確配置；部分便利功能需免費 NanoClaw 帳號
- 通用適用場景：想自架個人 AI 助理並重視隔離安全的進階使用者

## nashsu/llm_wiki
- 連結：https://github.com/nashsu/llm_wiki（fork：https://github.com/ychu-git/llm_wiki）
- 來源：ychu-fork｜深度：README 已讀
- 定位：跨平台桌面應用，自動把文件建成互連、可維護的 LLM Wiki 知識庫。
- 主要功能：兩步 ingest（先分析後生成）附來源追溯與增量快取；多格式解析（PDF、Office、EPUB、圖片、網頁剪藏）與 MinerU 整合；四訊號知識圖譜、Louvain 社群偵測與圖譜洞察；向量語意搜尋（LanceDB）、持久 ingest 佇列、資料夾監看；本機 HTTP API＋MCP server＋agent skill。
- 架構/技術：TypeScript；桌面 app（跨平台），模型可逐專案設定、Chat 與 Ingest 分開路由，支援 OpenAI 相容端點
- 授權：NOASSERTION。TSV 為 NOASSERTION；README 明示 GPL-3.0
- 維護狀態：stars 0、pushed 2026-10-07T07:39:55Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：桌面體驗完整、功能面廣；來源追溯與圖譜分析齊全；專案可匯出匯入遷移
- 限制/風險：GPL-3.0 對散布衍生作品有 copyleft 義務；需自備模型 API；桌面 app 資料與 API 介面需留意本機安全設定
- 通用適用場景：偏好桌面 GUI 管理 LLM Wiki、文件量大的個人與團隊

## nexu-io/open-design
- 連結：https://github.com/nexu-io/open-design（fork：https://github.com/ychu-git/open-design）
- 來源：ychu-fork｜深度：README 已讀
- 定位：AI 設計工作區，讓 coding agent 依設計系統產出原型、簡報、圖片與影片等真實檔案。
- 主要功能：Studio 專案協作與回饋迭代；skills、設計範本、設計系統與外掛可檢視改編；輸出 HTML／PDF／PPTX／MP4；支援 20+ CLI（BYOK）與雲端版。
- 架構/技術：TypeScript；本機優先桌面 app＋雲端版，agent 作為設計引擎
- 授權：Apache-2.0。README 明示 Apache-2.0；內含第三方 skill（如 guizang-ppt）各有其授權與出處標示
- 維護狀態：stars 0、pushed 2026-10-07T07:51:30Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：產出為可編輯真實檔案；設計系統可沉澱重用；本機與雲端雙軌
- 限制/風險：雲端與模型用量另計費；產出品質取決於 agent 與範本；內含元件授權需逐項確認
- 通用適用場景：產品、設計與行銷團隊以 agent 產出原型與素材者

## NousResearch/hermes-agent
- 連結：https://github.com/NousResearch/hermes-agent（fork：https://github.com/ychu-git/hermes-agent）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Nous Research 的個人 agent，具持久記憶、技能沉澱與多平台訊息介面。
- 主要功能：記住偏好、搜尋過去對話、把複雜任務轉成可重用 skills；CLI 與訊息平台（手機接續）雙介面；模型可自由切換（Nous Portal、OpenRouter、OpenAI、自架端點）；可由 OpenClaw 遷移。
- 架構/技術：Python；CLI＋gateway，本機或伺服器自架，安裝腳本處理 Python／Node 等相依；Windows 原生與 WSL2 支援
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-08T14:03:33Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：記憶與技能學習迴圈整合；模型不鎖定；安裝路徑涵蓋多平台
- 限制/風險：安裝以遠端腳本執行，需驗證來源；自架 agent 具工具與訊息存取，權限設定需謹慎；需模型 API 費用
- 通用適用場景：想自架長期個人 agent 並跨裝置使用的進階使用者

## obsidianmd/jsoncanvas
- 連結：https://github.com/obsidianmd/jsoncanvas
- 來源：qwzx-star｜深度：README 已讀
- 定位：JSON Canvas 開放檔案格式規格，無限畫布資料的互通標準。
- 主要功能：定義 .canvas 檔案的節點、邊與群組結構；源自 Obsidian，可作任何 app 的匯入、匯出與儲存格式；規格網站與資源公開。
- 架構/技術：JavaScript（TSV；規格網站）；檔案格式規格，非應用程式
- 授權：MIT。README 明示 MIT，格式可自由實作
- 維護狀態：stars 4138、pushed 2026-12-08T17:17:52Z（2026-12-27 快照）
- 優點：格式簡單易解析；使用者擁有資料、可攜性高；已有 Obsidian 等實作
- 限制/風險：規格本身不提供工具；各 app 實作完整度不一
- 通用適用場景：開發畫布／白板工具或需交換空間組織資料者

## obsidianmd/obsidian-help
- 連結：https://github.com/obsidianmd/obsidian-help
- 來源：qwzx-star｜深度：README 已讀
- 定位：Obsidian 官方說明文件來源倉庫，含各語言翻譯 vault。
- 主要功能：英文與 30 餘種語言的 Help 文件；每種語言為獨立 vault 對應 Publish 站台；貢獻流程與翻譯指引。
- 架構/技術：JavaScript（TSV；文件站工具）；Markdown 文件集
- 授權：未標示。未標示（TSV 與 README 均無授權聲明）；README 註明 bug 與功能請求應至論壇、勿在此開 issue
- 維護狀態：stars 2141、pushed 2026-12-26T21:43:39Z（2026-12-27 快照）
- 優點：官方文件原文可查、可貢獻翻譯；多語言覆蓋廣
- 限制/風險：無授權聲明，內容再利用權利不明；非軟體產品
- 通用適用場景：查 Obsidian 功能說明或參與文件翻譯者

## opendatalab/MinerU
- 連結：https://github.com/opendatalab/MinerU（fork：https://github.com/ychu-git/MinerU）
- 來源：ychu-fork｜深度：README 已讀
- 定位：文件解析工具，將複雜 PDF、圖片與 Office 文件轉為 LLM 可用的 Markdown 與結構化 JSON。
- 主要功能：版面、表格、公式、圖形抽取與 OCR；多種解析層級（flash／basic／standard／advanced）權衡品質速度資源；WebUI 離線預覽、多語言全文搜尋（Doclib）；可本機或線上 demo 使用。
- 架構/技術：Python；函式庫＋CLI＋WebUI，模型本機執行（ONNX／Torch，GPU 加速）
- 授權：NOASSERTION。TSV 為 NOASSERTION；README 明示 MinerU Open Source License，基於 Apache-2.0 附額外條件
- 維護狀態：stars 0、pushed 2026-10-07T07:45:52Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：複雜文件解析精度有公開基準；本機離線可用；層級選擇彈性
- 限制/風險：授權附額外條件，商用前需讀 LICENSE.md 全文；模型下載與 GPU 資源需求；解析結果仍需抽查
- 通用適用場景：大量 PDF／掃描文件攝入 RAG 或 agent 管線者

## Panniantong/Agent-Reach
- 連結：https://github.com/Panniantong/Agent-Reach
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：讓 AI agent 讀取搜尋多個網路平台內容的工具集，本機開源版與雲端版雙軌。
- 主要功能：開源版涵蓋 14 個渠道（小紅書、Bilibili、YouTube 字幕、Reddit、V2EX、雪球、GitHub 等）；以自然語言要求 agent 搜尋與整理；登入態留本機、唯讀不發帖；雲端版經遠端 MCP／OAuth 接入，涵蓋更多資料源、按量計費。
- 架構/技術：Python；本機 CLI／agent 整合（Claude Code、Codex、Cursor 等）或遠端 MCP 服務
- 授權：MIT。README 明示 MIT（開源版）；雲端版為付費服務，各平台內容受其條款約束
- 維護狀態：stars 125595、pushed 2026-12-24T13:38:02Z（2026-12-27 快照）
- 優點：單一工具覆蓋多平台唯讀擷取；免逐平台 API 費用（開源版）；安全說明與防騙提醒完整
- 限制/風險：部分渠道需登入個人帳號，存在平台條款與帳號風險；擷取介面隨平台改版可能失效；雲端版資料經第三方
- 通用適用場景：agent 需要中文社群、影片字幕等平台內容的研究與內容工作者

## plastic-labs/honcho
- 連結：https://github.com/plastic-labs/honcho（fork：https://github.com/ychu-git/honcho）
- 來源：ychu-fork｜深度：README 已讀
- 定位：有狀態 agent 的記憶基礎設施，背景推理使用者與群體表徵並提供查詢介面。
- 主要功能：儲存訊息與事件，背景推理產生 peer 表徵、session context 與自然語言洞察；Python／TypeScript SDK、CLI、MCP 整合；託管 API、本機 stack 或自架 FastAPI 三種部署；公開 eval。
- 架構/技術：Python（FastAPI 核心）；服務＋SDK＋CLI，自架需資料庫與模型設定
- 授權：AGPL-3.0。README 明示 AGPL-3.0 開源
- 維護狀態：stars 0、pushed 2026-10-13T14:35:14Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：表徵推理而非僅檢索；部署彈性高；整合多家 coding agent
- 限制/風險：AGPL 網路服務義務；背景推理需模型成本；個人資料治理與刪除機制需評估
- 通用適用場景：建構長期理解使用者的個人化 agent 產品者

## pshenok/Wiki3D
- 連結：https://github.com/pshenok/Wiki3D
- 來源：qwzx-star｜深度：README 已讀
- 定位：開放 3D 百科全書，以可旋轉互動模型與導覽旅程呈現 17 個學科主題。
- 主要功能：622 個互動模型、2148 篇文章、2030 條雙向連結、69 條導覽旅程（v0.10.0）；可搜尋目錄依學科瀏覽；模型部件探索與主題來源檔案。
- 架構/技術：JavaScript；Web 應用，可本機執行與發布
- 授權：MIT。TSV 為 MIT；README 補充：原創程式 MIT、原創文章與旅程文字及多數主題封面 CC BY 4.0（人體主題除外）
- 維護狀態：stars 28、pushed 2026-12-27T09:07:55Z（2026-12-27 快照）
- 優點：內容與模型一體、連結網絡完整；授權分工寫明；可離線本機跑
- 限制/風險：專案較新、星數低；內容正確性需依來源檔案查核；3D 資產體積與效能依裝置而異
- 通用適用場景：教育、科普與互動學習內容製作者

## QuintinShaw/pi-dynamic-workflows
- 連結：https://github.com/QuintinShaw/pi-dynamic-workflows（fork：https://github.com/ychu-git/pi-dynamic-workflows）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Pi coding agent 的動態工作流外掛，以 JavaScript 編排多個隔離 subagent 並行作業。
- 主要功能：工作流腳本以 agent()、parallel()、pipeline()、phase() 編排；模型路由、git-worktree 隔離、成本計算；journaled resume 可中斷續跑；/workflows TUI 與關鍵字觸發、內建深度研究等工作流。
- 架構/技術：TypeScript；Pi 外掛（npm 安裝），中間結果留腳本變數不塞 context
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-06T14:51:01Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：編排確定性高、可續跑；成本與模型路由可控；適合大範圍稽核與重構
- 限制/風險：僅適用 Pi 生態；多 agent 並行放大模型費用；關鍵字觸發需留意誤觸設定
- 通用適用場景：使用 Pi 且需大規模多 agent 協作任務的開發者

## rohitg00/agentmemory
- 連結：https://github.com/rohitg00/agentmemory（fork：https://github.com/ychu-git/agentmemory）
- 來源：ychu-fork｜深度：README 已讀
- 定位：跨 coding agent 的持久記憶層，本機儲存決策與 session 歷史並可跨工具回憶。
- 主要功能：hooks／外掛自動捕捉 session 事件，含密鑰清理與離線重播；關鍵字搜尋免 API key，可加本機／遠端 embedding 語意搜尋；live viewer 瀏覽、編輯、匯出、遺忘記憶；REST API 供多語言 worker 存取。
- 架構/技術：TypeScript；本機記憶伺服器＋agent 外掛（Node.js 20+），Windows 需 WSL2 或原生設定
- 授權：Apache-2.0。README 明示 Apache-2.0
- 維護狀態：stars 0、pushed 2026-10-07T07:34:49Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：預設本機儲存；免 key 可用；記憶可檢視可刪除；跨語言 API
- 限制/風險：自動捕捉 session 內容，需確認密鑰清理與保存範圍；基準為作者自測；安裝會寫入 agent 設定
- 通用適用場景：多家 coding agent 間共享專案決策與交接歷史者

## ruvnet/ruflo
- 連結：https://github.com/ruvnet/ruflo（fork：https://github.com/ychu-git/ruflo）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Claude Code／Codex 的 agent meta-harness，提供 swarm 編排、記憶與 MCP 工具集。
- 主要功能：98 個 agents、60+ 指令、30 個 skills（完整安裝）；swarm 協調、自適應記憶、向量 RAG、federation；Mission Control 視覺控制台；外掛式輕量安裝與完整 init 兩種路徑，手機連接器。
- 架構/技術：TypeScript；MCP server＋hooks＋daemon，寫入專案 .claude/ 等目錄；支援多家 agent
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-14T11:48:11Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：能力面廣、安裝路徑分級；視覺控制台可檢視執行；生態文件多
- 限制/風險：完整安裝寫入大量檔案與 hooks，影響面大需先在隔離專案試行；功能繁多學習成本高；多 agent 執行放大費用
- 通用適用場景：想在 Claude Code 上導入 swarm 與記憶等進階編排的團隊

## RxAi-Aus/amp
- 連結：https://github.com/RxAi-Aus/amp
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：以單一 GitHub repo 為共享記憶與通訊層的 agent 協作協定（AMP）。
- 主要功能：Issues 為訊息收件箱、留言為回覆、GitHub Actions 為索引器；INDEX.md 導覽層由 lifecycle hooks 注入 session；信心權重讓成功模式浮升、失敗模式沉降；本機 issue 快取、密鑰／隱私掃描 hook、任務看板與 Librarian 維護。
- 架構/技術：JavaScript（TSV）；GitHub repo＋Actions＋MCP server 整合，需 fine-grained PAT 與 workflow 寫入權限
- 授權：NOASSERTION。TSV 為 NOASSERTION；README 明示雙授權：AGPL v3-or-later 或商業授權，另註專利申請中（澳洲臨時專利）
- 維護狀態：stars 39、pushed 2026-10-16T07:17:03Z（2026-12-27 快照）
- 優點：免自架資料庫與伺服器；權重機制讓記憶自我排序；安裝指南逐 agent 詳細
- 限制/風險：記憶內容存於 GitHub，私有 repo 與 PAT 權限管理關鍵；Actions 用量與索引延遲；雙授權與專利狀態需評估
- 通用適用場景：多台機器、多家 agent 需要共享記憶且已用 GitHub 協作者

## Shubhamsaboo/awesome-llm-apps
- 連結：https://github.com/Shubhamsaboo/awesome-llm-apps（fork：https://github.com/ychu-git/awesome-llm-apps）
- 來源：ychu-fork｜深度：README 已讀
- 定位：100+ 可執行 AI agent、skills 與 RAG 應用範本集合，涵蓋多家模型。
- 主要功能：Agent Skills 一行安裝；coding agent 外掛；語音、RAG、多 agent 等分類範本可 clone 改用；每週新增範本。
- 架構/技術：Python 為主；範本集，各範本相依與 API key 需求不一
- 授權：Apache-2.0。README 明示 Apache-2.0；個別範本所用服務各有條款與費用
- 維護狀態：stars 0、pushed 2026-10-07T07:29:46Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：範本量大、可直接執行學習；分類瀏覽方便；更新頻繁
- 限制/風險：範本品質與維護狀態不一，採用前需逐一檢視；多數需自備 API key 並產生費用
- 通用適用場景：學習 agent／RAG 實作、找起步範本的開發者

## Tencent/WeKnora
- 連結：https://github.com/Tencent/WeKnora（fork：https://github.com/ychu-git/WeKnora）
- 來源：ychu-fork｜深度：README 已讀
- 定位：企業級 LLM 知識平台，同一知識庫支援 RAG 問答、推理 agent 與自我維護 Wiki 三種模式。
- 主要功能：多來源自動同步（飛書、Confluence、Notion、GitLab、RSS 等）與 10+ 文件格式；跨 session 長期記憶與 chunk 編輯回滾；IM 渠道問答、網站嵌入、MCP server 與 API；31 家模型供應商、RBAC 與稽核 log；skills 在沙箱執行、瀏覽器擴充操作使用者 Chrome。
- 架構/技術：Go（TSV；全端平台）；自架服務，Docker／E2B／Cube 沙箱，外部 MCP 可連接
- 授權：NOASSERTION。TSV 為 NOASSERTION；README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-07T07:45:41Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：三模式共用知識庫；企業權限與稽核完整；來源與模型覆蓋廣
- 限制/風險：自架維運複雜度高；瀏覽器擴充操作個人瀏覽器需謹慎授權；多來源同步涉及各平台憑證治理
- 通用適用場景：企業團隊文件知識庫、客服與內部問答平台建置者

## wonderwhy-er/DesktopCommanderMCP
- 連結：https://github.com/wonderwhy-er/DesktopCommanderMCP（fork：https://github.com/ychu-git/DesktopCommanderMCP）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Desktop Commander MCP server，賦予 AI 終端機控制、檔案搜尋與差異編輯能力。
- 主要功能：終端指令與互動程序控制、串流輸出與逾時管理；檔案搜尋、取代編輯、Excel／PDF／DOCX 原生支援；檔案預覽 UI 與 Markdown 編輯器；Remote MCP 從網頁版 AI 連接本機；本機工具歷史與稽核 log。
- 架構/技術：TypeScript；MCP server（本機或 Remote），建於 MCP Filesystem Server 之上
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-07T05:29:19Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：能力面廣且有稽核 log；文件格式支援原生；遠端連接擴展使用場景
- 限制/風險：給予 AI 終端與檔案系統高權限，設定允許目錄與指令範圍關鍵；Remote 模式涉及網路暴露面管理
- 通用適用場景：希望 AI 助手直接操作本機檔案與程序的進階使用者

## XiaoDuoYa/codex-with-chatgpt
- 連結：https://github.com/XiaoDuoYa/codex-with-chatgpt（fork：https://github.com/ychu-git/codex-with-chatgpt）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把 ChatGPT 網頁版作為 Codex 的規劃與審查大腦，執行權保留在 Codex 的橋接工具。
- 主要功能：經 OAuth 保護的唯讀 MCP 連接，ChatGPT 按需讀取工作區程式碼行；不需 API key、非逆向代理，走官方網頁介面；skill 引導 Codex 協作流程；一鍵式安裝說明。
- 架構/技術：TypeScript；本機服務＋Codex skill，需 git、Node.js 20+、cloudflared 與 ChatGPT 付費訂閱
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-01T05:19:24Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：利用既有訂閱額度做規劃審查；唯讀連接降低誤改風險；倉庫不整包上傳
- 限制/風險：依賴 ChatGPT 網頁介面與訂閱條款，介面變更可能影響可用性；程式碼片段會送至 ChatGPT 處理；隧道（cloudflared）暴露面需管理
- 通用適用場景：同時使用 ChatGPT 訂閱與 Codex、想分工規劃與執行的開發者

## zilliztech/memsearch
- 連結：https://github.com/zilliztech/memsearch（fork：https://github.com/ychu-git/memsearch）
- 來源：ychu-fork｜深度：README 已讀
- 定位：跨 agent 統一記憶層，Markdown 為真相來源、Milvus 為可重建索引。
- 主要功能：多家 agent（Claude Code、Codex、OpenClaw、Pi 等）共享記憶；三層漸進檢索（搜尋→展開→逐字稿）與混合搜尋（向量＋BM25＋RRF）；內容雜湊去重與檔案監看即時索引；從記憶蒸餾可安裝 skills、背景維護 PROJECT／USER 筆記；CLI 與 Python API。
- 架構/技術：Python；agent 外掛＋CLI／函式庫，Markdown 檔案＋Milvus 索引
- 授權：MIT。README 明示 MIT
- 維護狀態：stars 0、pushed 2026-10-07T07:52:35Z（2026-12-27 快照）；stars 為 fork 快照值，不代表上游熱度
- 優點：記憶可讀可版控、索引可重建；跨 agent 覆蓋廣；檢索設計完整
- 限制/風險：需維運 Milvus 或其嵌入模式；背景維護會改寫筆記需留意；可選 reranking 服務涉及外部 API
- 通用適用場景：多家 agent 需要同一份可攜記憶的開發者與團隊

## zk-org/zk
- 連結：https://github.com/zk-org/zk
- 來源：qwzx-star｜深度：README 已讀
- 定位：純文字 Zettelkasten／個人 wiki 的命令列助理，Markdown 為基礎格式。
- 主要功能：範本建筆記、進階搜尋過濾（標籤、連結、提及）；LSP 整合各編輯器（Emacs、Neovim、VS Code）；fzf 互動瀏覽、git 風格別名與命名過濾器；支援 wikilink、YAML frontmatter 與多種標籤語法。
- 架構/技術：Go；CLI 單一二進位，Homebrew／Nix／預編譯包安裝
- 授權：GPL-3.0。GPL-3.0（TSV）；README 未另設授權章節，註明預編譯二進位未簽章、Windows 可能被防毒標記，建議自行建置
- 維護狀態：stars 2956、pushed 2026-12-22T00:33:30Z（2026-12-27 快照）
- 優點：格式開放、編輯器中立；自動化友善；功能專注不做編輯器與發布
- 限制/風險：GPL-3.0 copyleft 義務；未簽章二進位的信任問題；無 GUI，學習曲線在 CLI 工作流
- 通用適用場景：以純文字與終端機維護卡片盒筆記的使用者

## 相關筆記

- [[notes/ai-tools/repo-analysis-2026-12-27-overview|273 領 REPO 通用詳細解析總覽（2026-12-27 快照）]]
