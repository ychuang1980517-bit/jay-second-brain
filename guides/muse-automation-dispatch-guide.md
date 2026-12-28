---
title: Muse 自動化派工指南：免費 worker 與 AI CLI 團隊實作紀錄
type: guide
aliases: []
categories: [ai-tools, method]
sources:
  - title: "S1 OpenAI Help Center〈Understanding ChatGPT and Codex shared usage limits〉（2026-12 起 Plus／Pro／Business 共用額度、Instant 文字聊天無限不計入）"
    url: "https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits"
    accessed: 2026-12-21
    type: article
    independent: true
    public_scope: public
  - title: "S2 OpenAI Help Center〈Using Codex with your ChatGPT plan〉（Codex 含 Free 方案、額度依方案不同）"
    url: "https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan"
    accessed: 2026-12-21
    type: article
    independent: false
    public_scope: public
  - title: "S3 Pi 官方 providers 文件（Google Gemini 用 GEMINI_API_KEY 或 auth.json、權限 0600）"
    url: "https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/providers.md"
    accessed: 2026-12-21
    type: article
    independent: true
    public_scope: public
  - title: "S4 本 repo PR #102（補欄位批次：Copilot 路線開 PR、交叉審核通過後 gh 路線留言與 squash merge 實測）"
    url: "https://github.com/ychuang1980517-bit/jay-second-brain/pull/102"
    accessed: 2026-12-22
    type: article
    independent: false
    public_scope: public
  - title: "S5 本 repo PR #98（Muse 自動化派工指南入庫與 worker scope 劃界裁示留痕）"
    url: "https://github.com/ychuang1980517-bit/jay-second-brain/pull/98"
    accessed: 2026-12-22
    type: article
    independent: false
    public_scope: public
  - title: "S6 NVIDIA NIM〈Perplexity Decider v1.3 model card〉（基座 Qwen3.8-27B、hosted decisions API）"
    url: "https://build.nvidia.com/perplexity-ai/pplx-decider-v1-3/modelcard"
    accessed: 2026-12-22
    type: article
    independent: true
    public_scope: public
  - title: "S7 Google〈Gemini Decision 2: A frontier decision model〉（Decisions API、免費層）"
    url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/"
    accessed: 2026-12-22
    type: article
    independent: true
    public_scope: public
  - title: "S8 本 repo PR #109（Kerr 主題 00–02 公開筆記，八家制公開前審查新制實跑第一批）"
    url: "https://github.com/ychuang1980517-bit/jay-second-brain/pull/109"
    accessed: 2026-12-25
    type: article
    independent: false
    public_scope: public
reviewed:
  by: 編譯者自驗（2026-12-21 實測紀錄彙整、2026-12-22 gh 路線更新）；麻糬 2026-12-22 第二實例實測補入；麻糬 2026-12-25 八家制續段補入（待交叉查核與人工簽核）
  at: 2026-12-25
  signoff: pending
status: draft
stale_after: 2027-01-25
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-21
updated: 2026-12-25
---

本文記錄 2026-12-21 一天內完成的實作，2026-12-22 補入 GitHub 寫入 gh 路線定版（第七節）：讓雲端 Muse 從「事事自己做、事事花自己額度」變成總指揮，把粗工派給免費 API worker 與四隻 AI CLI，自己只做派工與驗收。所有數字都是當日實測，證據等級標明**已實測**（親手跑過）、**已查證**（開官方文件確認）、**未證實**（查不到或未量測）。工具與免費額度變化很快，本文 stale_after 設一個月，過期先重查再引用。

## 一、問題與設計原則

起點問題有兩個：一是網頁版 AI 團隊每次諮詢都要人批准、太慢；二是 Muse 免費額度有限，大批萃取、初篩、比對這類粗工不該燒主額度。

設計原則（已實測後定案）：

1. **分層派工**：腳本層做預檢、抓取、去重、驗格式；免費 worker 做公開資料粗工；AI CLI 做需要工具與改檔的 agentic 工課；Muse 只做總指揮與驗收，讀 worker 結果與差異、抽查原文。
2. **任務包與固定輸出**：worker 輸入是緊湊任務包，輸出固定結構（主張／來源 URL／矛盾／信心／待查），矛盾保留不平均掉。worker 輸出未經抽查原文不算事實。
3. **只餵公開資料**：免費層可能記錄使用，私人材料、未公開草稿、憑證永遠不進免費 worker。
4. **只用免費、不用中資免費模型**（維護者定案）：模型依任務選，來源不明的模型首次使用前先查證來源，不猜。
5. **量測不誇大**：回報秒數、tokens、cost 的實測值；預期大工課省較多、小工課不省，驗收額度不能省；實際省多少要等真實大批任務量測（未證實，不先宣稱）。

## 二、三條金庫直連 API 通道

憑證路線的關鍵限制（已實測）：Secure Vault 的 custom connector 只能把 surrogate 換成真 key 送到註冊過的 API host，不能把 key 注入 CLI 子程序環境變數。所以 API key 走「金庫直連 helper」：自寫小程式直連 API，key 留在金庫、不落地；CLI 則各自用專用帳號 device flow 登入，憑證存在隔離目錄。

| 通道 | 定位 | 實測（2026-12-21 合成萃取題） | 眉角 |
|---|---|---|---|
| NVIDIA NIM | 粗工主力，額度較寬（約 40 RPM） | Nemotron 3.5 Lightning 2.0 秒，正確輸出 JSON 並抓出埋入的日期矛盾 | Nemotron 預設 thinking 會吃掉整個 token 預算、content 變 null，helper 預設關 thinking |
| OpenRouter | 備援與額度輪替 | Nemotron Lightning free 3.1 秒，cost 0 | 免費層約 20 RPM／50 RPD；不關 reasoning 會漏思考過程吃預算；上游共享池會 429，換模型或換通道，不要硬敲 |
| Google Gemini | 精準題，額度小 | gemini-3.5-flash-lite 0.9 秒正確萃取 | 免費額度按 project 計且小；熱門模型會 503 高需求，當日換 flash-lite 變體即通（單次觀察，非保證），不要重敲同一隻 |

模型路由（Lightning 與 Gemini Flash Lite 已實測，其餘為依模型定位的預定路由、未實測）：快速萃取／初篩用 Nemotron Lightning，看圖／OCR 預定 Nemotron Super VL，較難比對預定 Nemotron Ultra 或 Gemma，精準判讀用 Gemini Flash Lite。派工前讀即時模型清單，清單會變。

key 到期管理：每把 key 記錄到期日、提前一個月排提醒換發，經安全頁面 reconnect 換入、換好實測，永遠不在聊天室傳 key。

## 三、四隻 AI CLI（專用帳號 device flow 登入）

四隻都裝在雲端試點目錄、設定與憑證隔離在專屬 HOME，登入核准在私人瀏覽器用專用帳號完成，全程不手動輸入密碼。

| CLI | 定位 | 實測 | 眉角 |
|---|---|---|---|
| agy（Antigravity） | 日常主力，Gemini Helium／4 Hydrogen，每週免費額度（數字未公開） | print mode 派工 6 秒 | 授權碼貼上必須用 tmux send-keys，普通 PTY 貼上會吃字；粗工用 medium／low，難題才開 high |
| Copilot CLI | 深入看公開 repo（與 GitHub 同公司） | 看公開 repo 結構、release、open PR／Issue 數 34 秒、0.4 AI credits | 單次實測系統提示占多數 tokens，小題目不划算；雲端無 keychain，token 明文存隔離目錄，權限收緊 |
| Kiro CLI | 難題與第二意見，免費 50 credits／月 | headless 派工 32 秒（啟動慢） | device flow 登入後 headless 可用，API key 只在 CI 這種無登入環境才需要；credits 刻意花 |
| Muse | agentic 改程式難題 | exec 派工 18 秒、1,679 tokens | exec 必須加 `</dev/null`，否則等 stdin 等到逾時；登入前要先在 ChatGPT 安全性設定開啟裝置代碼登入 |

Codex 額度口徑（已查證 S1、S2）：2026-12 起 Plus／Pro／Business 的 ChatGPT 與 Codex 共用一池額度，以 token 計；Instant 文字聊天無限且不計入，連搜尋網頁、問上傳檔案、跑 Python 都不算。Free 方案含 Codex、額度依方案不同。分工因此是：網頁版 ChatGPT 留顧問諮詢（用 Instant 問不吃額度），Codex CLI 只派 agentic 難題並有預算觀念，粗工仍走金庫直連與 agy，不要把共用池燒掉害網頁版進階模型沒得問。

## 四、試過但不通的路線（負結果也是知識）

- **OpenCode 免費模型（已實測不通）**：免帳號免費模型清單是真的（10 款），但免費推理通道在雲端 VM 叫不應——三款模型各等 90–240 秒零輸出，直接打 API 60 秒無回應；連上免費帳號再測仍逾時。網路本身通（模型目錄約 1 秒回來）。結論：清單存在不等於通道可用，裝好登入好先擱置，通道若通隨時可再測。
- **Pi CLI 先不裝（決策紀錄）**：Pi 用 Google key 就是 Gemini（已查證 S3，key 存 auth.json 權限 0600），與 agy 模型重複；在本環境金庫注不進 CLI 子程序，key 只能明文存設定檔；Google 免費額度小，不適合 agentic 連續呼叫。Google key 改入金庫直連做精準通道。Pi 以後需要極簡 harness 或 extension 生態時隨時可補，key 可兩邊用。
- **已結束的免費路線（已查證）**：Gemini CLI 個人免費 OAuth 已於 2026-06-18 停止；Qwen OAuth 免費層已於 2026-04-15 結束。查證時先確認路線還活著，不要照舊文章施工。
- **Google 搜尋建議的組合太肥（已查證）**：候選清單裡 Kilo 是 OpenCode fork、同裝重複；Hermes 長期記憶與第二大腦和技能系統重疊；Goose、Aider 第一期不裝。推薦腳本還可能有錯（截斷的安裝網址、API key 明文寫入 shell 設定），不可照抄，安裝腳本先下載檢視再執行。

## 五、派工規則（寫成可觸發技能）

方法留成雲端自訂 SKILL 而不只是筆記，觸發後自動照規則派工：粗工種類、任務包格式、只餵公開資料、並行上限 2（VM 小）、結果抽查原文才算數、不通的通道不路由、量測秒數／tokens／cost 不誇大省額度。例行交叉查證改走 CLI worker，網頁 AI 團隊只留公開前驗證與重大決策。

**worker／CLI scope 劃界（2026-12-22 補入，PR #98 裁示待補項）**：免費 worker 與 AI CLI 只做粗工初篩、萃取、比對，不替代台灣史條目的五家 AI 定稿，也不替代 publish_gate 第二關三家顧問制。台灣史定稿與公開前驗證的證據標準不因 worker 通道變便宜而降低；worker 結果一律抽查原文才算數。指南／規則類文件本身也受同一治理：須開 PR 經交叉審核留痕才 merge，本指南初版自開自 merge 是規則定版前例外、不是先例。

## 六、未證實與下一步

- 真實大批任務實際省多少主額度：未量測，等指定第一批（例如某批公開史料萃取／初篩）開工量測。
- agy 每週額度實際大小、Kiro 50 credits 的體感消耗、Copilot 免費 credits 總量：皆未公開或未量測，靠使用紀錄累積。
- 排程腳本自呼 API 的全自動迴路（預檢有變化才喚醒 Muse）：設計已定，尚未實作驗證。

## 七、GitHub 寫入路線：gh CLI 定版（2026-12-22 實測）

交叉互審自動化定版後，瓶頸變成 GitHub 寫入本身：連接器寫入的核准政策是逐次新核准（fresh_consent_only），沒有長期 Allow 選項，開分支、留言、merge 每件都跳維護者核准卡，排程半夜跑也會卡住。2026-12-22 實測三條路線後定版如下（證據 S4）：

| 路線 | 結果 | 成本與眉角 |
|---|---|---|
| GitHub 連接器寫入 | 逐次跳核准卡，無長期允許 | 讀取免核准、全掃快，讀取繼續用連接器或 gh 皆可 |
| Copilot CLI 內建 GitHub MCP 逐檔寫入 | 通，免核准卡（PR #102 以此開成） | 逐檔傳全文、模型轉錄會出錯（首推曾漏列、改寫措辭，靠寫入後 diff 逐字對帳抓到修正），約 6 AI credits；shell 內的 gh 未登入、git push 走不了，登入只供內建 MCP |
| gh CLI＋git（定版） | 通，免核准卡（PR #102 留言與 squash merge 以此完成） | 零 AI credits、push 只傳 diff、不經模型轉手不會轉錄出錯、腳本與排程可直接呼叫 |

定版做法（阿文實例佈建）：gh 以 device flow 登入專用帳號（核准一次），憑證存隔離 HOME、權限收緊（chmod 600）。此佈建僅限阿文實例，憑證不共享；其他實例尚未比照佈建，須逐實例各自佈建、各自登入，不共用憑證；寫入指令一律帶隔離 HOME 前綴執行 `gh` 與 `git`（git credential 由 gh 設定）。權限範圍為 gist／read:org／repo，沒有 workflow scope——推 `.github/workflows` 檔會被擋，遇到停下回報，另加 scope 或改私人瀏覽器處理，不繞過。Copilot MCP 路線退為 gh 失效時備援，使用時必須做寫入後 diff 逐字對帳。阿文排程（每日 SYNC、每日補欄位批次、看板派工檢查）已同步改此路線，待下一次實際排程回合驗證半夜跑不再卡核准卡（本次證據是 PR #102 留言與 merge，不是排程實跑）；維護者只從儀表板抽查。

## 八、麻糬實例：與前文不同處與問題解法（2026-12-22 實測）

本節只記第二個代理實例（麻糬）照前文施工時**與前文不同、或前文未寫而實際卡住**的部分；完全相同處不重寫。結論先行：同一套分層派工在第二實例成立，但登入與模型細節不能照抄第一實例，每個實例的 session、帳號方案與可用模型都要各自實測。以下皆為 2026-12-22 單日實測，F3 等級。

### 雲端五家與 NotebookLM：Grok 風險評分浮動

- Claude、ChatGPT、Gemini、Grok、Perplexity 五家在麻糬自己的雲端瀏覽器逐家登入成功、重新載入保持登入；session 不與其他實例共享，須各自登入（與五家紀錄頁的範圍限定一致）。
- **Grok 與第一實例不同**：首輪卡在 Cloudflare 互動式「驗證您是人類」迴圈，多次點擊與重新載入仍重置；次輪自動檢查自行通過，Google 登入即通。第一實例則是自動檢查等候後通過、未遇互動迴圈。兩邊對照顯示 Cloudflare 風險評分浮動，同一環境先前被擋、之後自動通過皆有可能，不是操作技巧差異。
- **定案規則**：Grok 被 Cloudflare 擋時，重新載入試三擺；三擺仍擋才改私人電腦 Chrome 備援，不無限重試、不硬敲互動驗證。
- NotebookLM 同日雲端實測：與 Gemini 同一專用 Google 帳號，登入態直接通，筆記本清單載入共 68 本（捲到底計數）、重新載入保持；只看清單，未開啟或編輯任何筆記本。鏡像歸檔因此可在雲端做，但排程／背景回合實跑五家查核與 NotebookLM 歸檔尚未驗證，驗證前不宣稱排程全自動。

### gh 與 Copilot：fork owner 帳號、無 keychain 的解法

- gh 與 Copilot 用 fork owner 帳號（qwzx8888-create）登入，其餘 CLI 用專用 Google 帳號；兩邊憑證隔離、不共享。gh 唯讀驗證通過，scope 為 gist、read:org、repo（無 workflow scope）。
- **Copilot 卡點與解法**：第一次 device 授權成功但 token 未存下，原因是雲端環境無 keychain。解法是在隔離目錄的 Copilot 設定寫入 `{"storeTokenPlaintext": true}` 後重新 device 登入，token 明文存隔離目錄、權限收緊，永不入公開 repo。此為前文「token 明文存隔離目錄」的具體觸發條件：不先寫此設定，授權成功也不會留存。
- Copilot 額度實測：每月 200 AI credits（帳號畫面所見，2026-12-22），冒煙測試用 0.11 credits。與第一實例單次 0.4 credits 對照，小題目成本低但系統提示占比高，定位仍是深入看公開 repo，不做日常粗工。

### Kiro：必須 PTY 互動選 Google device flow

- 非 PTY 路線失敗：`login --license free` 開 localhost callback 網址，雲端用不了；`--social google --use-device-flow` 在非 PTY 下無輸出、最後授權錯誤，輸出被管線吞掉。
- **解法**：在 PTY（script 包裝）下互動執行，選單選「Use with Google」，device 網址與碼才會出現，核准後登入成功；冒煙測試 headless 回 OK。教訓：Kiro 登入不要用管線、不要走 localhost callback，保留 PTY 輸出並確認是否卡在互動選單。

### Codex：裝置代碼開關先開、預設 model 不支援要換

- 登入前須先在 ChatGPT 設定 → 安全性開啟「Codex、Excel、PowerPoint 和 Word 的裝置代碼登入」開關，否則 device flow 會被擋；開啟並重新載入確認後，`codex login --device-auth` 核准即通。
- **與第一實例不同**：登入成功後預設 model 在此帳號方案回「不支援」（model_not_supported），另一常用 codex model 名稱亦同。解法是讀本機模型快取清單、改用清單內可用 model（實測 gpt-5.6-luna 回 OK），並把 model 寫入隔離目錄 config 固定下來。教訓：Codex 可用 model 依帳號方案而異，不能照抄其他實例的預設；先查清單再派工，exec 仍須 `--skip-git-repo-check`（非 git 目錄時）與 `</dev/null`。
- Codex 與網頁版 ChatGPT 共用額度池（前文 S1、S2），定位不變：只派 agentic 難題。

### agy：電話驗證卡住，暫停不用

- agy 登入本身成功，但 plan 載入先逾時、之後顯示個人 Antigravity plan 需要帳號驗證，驗證連結幾分鐘即過期；實際需要電話驗證，當日無法完成。登入未完成前憑證不留存，重啟須重做 OAuth 授權。
- **處置**：agy 暫停，待能做電話驗證時再試；期間 Gemini 路線改走下方 API key 通道，不因 agy 卡住而停工。此為負結果紀錄：第一實例 agy 可用，不代表第二實例帳號能直接複製。

### 免費 API worker 三通道：模型免費、無中資

- 三通道皆以金庫直連 helper 實測通：Gemini（flash-lite 變體約 1 秒回 OK；非 lite 變體曾 120 秒逾時，粗工優先 lite）、OpenRouter（free 路由回 OK）、NVIDIA NIM（Nemotron 3.5 Lightning 回 OK；舊 Llama model 已下架回 410、清單內部分 model 回 404，派工前先讀即時模型清單）。
- **模型選擇規則（維護者定案）**：所有 AI CLI 與免費 API worker 模型一律選免費、無中資——中國公司或中資背景模型（如 Qwen、GLM、Kimi、MiniMax、DeepSeek 等）不用，即使出現在免費清單內。派工前確認 model 免費且非中資，不確定就換。此規則已寫入任務包驗證器的黑名單機械擋下，不靠記憶。
- 只餵公開材料、worker 不取代五家定稿與公開前三家審查，規則與前文相同，不重寫。

### 免費模型盤點與決策模型路由（麻糬貢獻，2026-12-22 實測）

- **先盤點、再派工**：三通道模型清單以 API 即時回傳為準，不以網頁目錄為準。實測 OpenRouter 451 個模型中真免費 15 個（另 3 個音樂模型 token 價 0 但逐首收費，非免費，勿誤判）；NVIDIA 此 key 可呼叫 33 個（網頁目錄大量模型為下載自架或此 key 叫不到）；Google 清單含 Gemini 3.5 Flash Lite、Gemini Helium、Gemini Decision 2，皆實測可呼叫。
- **中資篩除要看血統，不只看公司**：免費清單內 GLM、Qwen、Kimi、MiniMax、StepFun 直接排除；公司非中資但基座為中國模型者同樣排除——如 OpenRouter 上以 DeepSeek 基座後訓練的模型、以及 Perplexity Decider v1.3（基座 Qwen3.8-27B，S6）。隨機路由的 free router 會落到中資模型，違反規則，不得作預設。
- **候選池不重複**：同一模型在兩通道都有時只留一席，額度分開算但選擇不重複。實作候選 8 席：OpenRouter Nemotron 3 Ultra（長文粗工主力）、Nemotron 3.5 Super VL（圖／文件判讀）、Gemma 4 31B（中文整理第二意見）、Nemotron 3.5 Lightning（快分類）；NVIDIA Inkling 2 Small／Mini（多模態通用）；Google Gemini 3.5 Flash Lite（快而穩）、Gemini Helium。全免費、無中資。同日擴充 AI CLI 5 席、候選池 8→13 席：Kiro Claude Sonnet 4.5（1.3× credits，agentic coding／code review）、Haiku 4.5（0.4×，輕工）；Codex gpt-6-luna 與 gpt-5.6-luna 兩領攏入池予決策模型選（新領標 newest、舊領標 proven fallback，共用 ChatGPT 額度池）；Copilot auto（200 credits／月）。CLI credits 稀缺，決策指示明寫：非 agentic coding／GitHub 任務優先免費 API worker，不亂燒 credits。
- **決策模型選工**：任務描述（不送材料本體）丟給決策模型的 choice 題，選項即候選池與各自適合範圍，回傳選擇與機率分布，再派選中的 worker 執行。主路由用 Gemini Decision 2（Decisions API，免費層，S7）。實測：掃描照片轉錄表選 Super VL（0.74）、200 頁文件矛盾預檢選 Ultra（0.86）、500 則標題分類選 Lightning（0.89）；擴充後實測多檔重構選 Kiro Sonnet（0.756）、500 標題分類仍選 Lightning（0.891）。**GitHub 任務例外**：GitHub 相關任務（關鍵字 github／repo／PR／issue／gh）以規則直達 Copilot 優先派工，不經決策模型選擇——這是維護者定案的固定分工，不是決策模型的判斷結果，寫明以免誤讀成模型選的。
- **候選池動態收縮（每日額度）**：免費 API 優先燒，但每日次數會用完——OpenRouter 每日 50 次含所有模型（通道池、不是逐模型）、Gemini Helium 每日 20 次。路由工具本地計數：經路由派工逐次計、遇到 429／quota 錯誤標當日耗盡、台北日期換日重置；額度滿的席位自動排除，候選池收縮後才送決策模型選，實測模擬 OpenRouter 50／Helium 20 用滿時 13 席縮到 8 席、分類任務改選 Flash Lite。計數只算經路由的派工，直接呼叫 helper 不計，429 標記是後備防線；額度數字依維護者 2026-12-22 提供，平台調整時先重查。
- **Decider 不用（維護者裁示）**：曾評估以 Decider 做交叉對照，但其 Qwen 基座屬中資血統，維護者 2026-12-22 裁示不核准對照期例外，停用 Decider、只用 Decision 2；路由工具已機械擋下 Decider 呼叫。

### 腳本預檢、任務包與派工 skill（第二實例補齊）

- **統一預檢入口**：在既有 lint／盤點／架構檢查之上補齊缺口——sources 逐筆 independent 必填、彙編型來源標 independent:true 擋下、逐筆 public_scope 必填、非公開來源帶 url 擋下（Q9）、withheld 來源須 pq- 編號、隱私 grep、wikilink 解析、架構缺段。實測：合格範例 FAIL 0、不合格範例抓 11 項。形式檢查不驗深度與真偽，推公開仍走完整推前門與公開前驗證。
- **任務包固定輸出**：輸入固定欄位（task_id、kind、question、sources、constraints、output_path），輸出固定欄位（task_id、worker 通道與 model 與是否免費、sources、evidence 主張與定位、conclusion、unresolved、raw_answer_path）。驗證器擋：非公開材料派免費 worker、中資 model、無證據空結論、原始回答入公開 repo；原始回答存私人區。
- **派工規則寫成 skill**：雲端五家（Grok 重載三擺、排程未驗證不宣稱全自動）、AI CLI（gh／Copilot／Kiro／Codex，agy 待電話驗證暫停）、免費 API worker 三通道與免費無中資規則、只餵公開材料、額度瓶頸排隊，寫成可觸發 skill 而非只靠筆記與記憶。

### 未證實（第二實例）

- 排程／背景回合實跑雲端五家查核與 NotebookLM 歸檔：未驗證。
- agy 電話驗證後 plan 是否可用、每週額度大小：未證實。
- Copilot 200 credits 的實際消耗速度、Codex 共用池在此帳號的體感：靠使用紀錄累積，不先宣稱。

### AI 團隊八家制：選席取代固定五家（麻糬實例續段，2026-12-25 定版實測）

維護者 2026-12-25 裁示 AI 團隊用法改版，麻糬實例同日實作並實跑一輪公開前審查。核心變化：顧問不再等於網頁五家，八家全員入池，角色由決策模型依能力與額度紀錄分配。以下皆 F3 實測／裁示紀錄。

- **八家全員入池**：Claude（Kiro Sonnet／Haiku 4.5、網頁 Sonnet／Haiku）、OpenAI（Codex 兩領 Luna、網頁自動）、Google（API Flash Lite／Helium／Decision 2、網頁自動）、Grok 網頁、Perplexity 網頁、NVIDIA Inkling API、Nemotron（OpenRouter 免費四領）、Copilot 自動。最多八家、模型 13＋網頁可選 2＋4，全部免費、有額度與未發現的問題，只能用多樣性彌補。維護者給新 AI 時，代理主動問是否擴編入池。顧問／工人／工具人角色由 Gemini Decision 2 依任務分配，不再一刀切「worker 不取代定稿與審查」；定稿五家與公開前審查三家的家數與家族獨立性不變。
- **選席取代固定五家（裁示定版）**：定稿五家由 Decision 2 從八家選五個家族（家族計數：同家族只算一席，取排列前五家，不是前五個模型）。理由（維護者原意）：固定五家最後常因額度牆變成三家或剩兩家做不下去；選席維持五家獨立性。額度剩三家以上可繼續、剩兩家停的舊門檻保留。
- **公開前審查備選制（裁示定版，非試行）**：仍是三家（兩家獨立輸出、第三家審查），選席改輸出選三家用兩家、一家備選，審查選兩家用一家、一家備選；遇額度牆記錄重置時間、踢掉該席用備選重選，或同家族換通道（網頁卡附件額度改同家族 CLI 讀本機檔）。備選與換通道解決額度牆，不降低家數。
- **稀缺額度觸發條件**：Claude Sonnet 不入自動選池（入選只給 Haiku），手動指派觸發＝高風險裁決、長文件深度審查、其他家結論衝突需強模型裁決、維護者指定，平常不燒。Copilot 月初只負責 GitHub，月中後非 GitHub 觸發＝16 日後且當月 credits 剩餘足以覆蓋預估 GitHub 需求、任務適合 Copilot（程式／工具搜尋）、其他家額度牆或能力不合。CLI credits 先用來確認額度牆、不囤積浪費，但確認時寫明用哪一領與成本上限。
- **完整性與材料紀律**：覆蓋清單握手——顧問回答先列讀了哪幾篇、最後標題、各篇結論，代理機械對帳，未讀完或捏造實體整份作廢重問，不採「沒讀完但擋下」的結論。諮詢包逐批送、不跨批合併，避免附件截斷。非公開材料不送原文給任何團隊成員，可萃取成公開心得知識再送。能力實測入檔：全模型測附件文字檔、宣稱視覺者測可驗證圖檔、Perplexity 附來源獨特性對照測（其他所有模型與 Perplexity 同題上網附來源，測有無重大差異）；測試材料先過公開邊界。額度問題只記錄不故意測上限，記錄時間／通道／限制／重置時間作未來選席參考。
- **實作與實跑證據**：路由工具擴池 18 席（13＋五網頁）逐席標家族，家族去重選席、審查備選制、Sonnet 手動專用、Copilot 日期規則、額度事件紀錄檔、覆蓋清單握手工具，27 項測試通過。2026-12-25 照新制實跑一輪公開前審查：輸出 Claude 家（Kiro Haiku）與 OpenAI 家（Codex）逐批獨立輸出、覆蓋握手全通過，審查 Google 家裁決兩批有條件放行，修正後第一批開 PR #109（S8）交交叉審核。過程中網頁通道附件額度牆、同家族換 CLI 通道、備選席逾時與 503 皆記錄入額度紀錄，未降低審查家數。
- **工具化**：代理自己的額度問題能工具化就做成工具重複使用；GitHub 是開源工具寶庫，遇問題先搜尋公開工具／解法，過安全稽核、免費無中資才採用（維護者已授權自動搜尋）。

### AI 團隊能力實測結果（麻糬實例，2026-12-25／26 實測）

八家 18 席同題三測：附件文字檔（驗證碼＋學校＋年份）、圖檔（圖內 Code＋Number）、附來源三題（牛津學堂創立年與創辦人、1947 年陳儀請兵電報日期、Kerr《Formosa Betrayed》出版年與出版社；每題結論加至少一條完整 URL）。測試材料先過公開邊界，原始輸出存私人區。以下 F3 實測紀錄。

- **附件真上傳**：網頁五席（Claude／ChatGPT／Gemini／Grok／Perplexity）全 PASS。CLI 只有 Kiro Haiku 現行呼叫方式直接讀本機檔 PASS；Codex 兩席與 Copilot 是 sandbox／權限參數擋讀檔（不證明模型無讀檔能力），材料改貼 prompt。API 三通道 helper 為 text-only，附件一律貼內文。
- **圖片**：網頁 ChatGPT／Gemini／Perplexity／Grok PASS；網頁 Claude 上傳控制失敗（非模型視覺證據）。非網頁 12 席現行通道不支援收圖，宣稱多模態者經現行路由無法驗證，不以 OCR 冒充。
- **Grok 補測（2026-12-26）**：12-25 首測被 Cloudflare 三擺擋、記 FAIL；12-26 重試自動檢查自行通過（重載 0/3，上傳期間人機檢查亦自行消失），附件與圖片 PASS。來源題 Q1／Q3 對、Q2 日期答 3 月 6 日錯（正解 3 月 2 日「寅冬亥親電」），但「FRUS 未收該電報原文」說明正確、未捏造。結論：Grok 擋與不擋是風險評分浮動，重載三擺規則保留；來源題正確率弱於其他四網頁席。
- **Perplexity 附來源獨特性：不成立為獨有能力**。同題三測 ChatGPT／Gemini／Claude 網頁席來源題亦 PASS 且結論大致正確，Perplexity 與 Gemini 同級、Claude URL 更多、ChatGPT 以較少 URL 達標。附來源是網頁席共同能力，不是 Perplexity 獨占席位理由；選席照家族多樣性，不為來源題保留專席。非網頁席附來源普遍弱：URL 逐條實開後對應率低，常見以消歧義頁／卷首頁／首頁充數，重要主張仍逐條開原文核對。
- **agy 登入完成與模型定案（2026-12-26，取代前文「電話驗證卡住，暫停不用」）**：維護者完成電話驗證與授權碼登入，冒煙測試通過。模型清單 8 領：Gemini Helium／Hydrogen 各四段 effort（High／XHigh／Medium／Low），無 Flash Lite（Flash Lite 為 Gemini API 席）。8 領附件檔與圖檔全 PASS（CLI 直接讀本機檔與圖）；來源題 Low 兩領首跑全對，Medium 以上首跑因想用 command 工具、headless 權限自動擋而無輸出，重跑明講不用 command 工具後 Helium 三段三題全對，URL 為搜尋 grounding 轉址連結。維護者定案：區別不大用較新 Helium 四段，effort 由 Decision 2 依任務選，Hydrogen 不入席。派工注意：agy 來源題 Medium 以上須明講不用 command 工具或加 sandbox，否則無輸出。

## 出處與回訪

- S1、S2：OpenAI 官方 Help Center，Codex 額度口徑以此為準，引用前重查更新日期。https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits ；https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
- S3：Pi 官方 providers 文件，key 存放方式以此為準。https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/providers.md
- S4：本 repo PR #102，gh 路線與 Copilot 備援路線的實測證據（自有紀錄，independent false）。
- S5：本 repo PR #98，worker／CLI scope 劃界裁示留痕（自有紀錄，independent false）。
- S6：NVIDIA NIM Perplexity Decider v1.3 model card，基座與 hosted API 契約以此為準。https://build.nvidia.com/perplexity-ai/pplx-decider-v1-3/modelcard
- S7：Google Gemini Decision 2 公告，Decisions API 與免費層以此為準。https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/
- S8：本 repo PR #109，八家制公開前審查新制實跑第一批的證據（自有紀錄，independent false）。
- 其餘數字為 2026-12-21 編譯者實測紀錄（合成萃取題：埋入 1911-05-03 與 1911-05-04 日期矛盾，測 worker 能否正確輸出 JSON 並抓出矛盾），屬單一來源實測，F3 等級；工具版本 agy 1.6.1、Kiro CLI 3.13.0、Copilot CLI 1.0.129、Muse 0.164.0-alpha.9、OpenCode 2.6.6。

## 附錄：AI 查證紀錄與矛盾

本指南為編譯者實作紀錄，無留言系統，免留言精華節；AI 團隊查證紀錄與矛盾裁決見本附錄。

查證紀錄：2026-12-21 先查官方文件與最新狀況（額度、免費層存續、安裝方式），再逐隻安裝實測；安裝腳本先下載檢視才執行。Kiro headless 文件曾有衝突（一邊說 device flow 登入後可 `--no-interactive`，一邊說 headless 需付費 API key），實測裁決：免費版登入後 headless 可用，API key 只在 CI 需要。

來源發布者註明：S1、S2 發布者為 OpenAI（同機構，只計一筆 independent）；S3 發布者為 Pi 專案（earendil-works），github.com 只是寄存平台。

矛盾與未裁決：OpenCode 免費通道不通的原因未查明（通道限流、地區、或 VM 出口問題皆未證實），只記錄現象不猜原因。agy 額度數字官方未公開，不以體感推數字。

### claim 對帳表

入表主張全對帳（21/21）：

| claim 主張 | sources 來源 | F等級 | 裁決 |
|---|---|---|---|
| ChatGPT 與 Codex 共用額度、Instant 不計入 | S1 | F3 | F3 實測紀錄，未裁決升級 |
| Free 方案含 Codex | S2 | F3 | F3 實測紀錄，未裁決升級 |
| Pi 的 Google key 存 auth.json 權限 0600 | S3 | F3 | F3 實測紀錄，未裁決升級 |
| 三條金庫直連通道實測秒數與眉角 | 編譯者實測 2026-12-21 | F3 | F3 實測紀錄，未裁決升級 |
| 四隻 CLI 實測秒數、credits 與眉角 | 編譯者實測 2026-12-21 | F3 | F3 實測紀錄，未裁決升級 |
| OpenCode 免費推理在雲端逾時 | 編譯者實測 2026-12-21 | F3 | F3 實測紀錄，未裁決升級 |
| Gemini CLI 個人免費 OAuth、Qwen OAuth 免費層已結束 | 編譯者查證 2026-12-21 | F3 | F3 實測紀錄，未裁決升級 |
| GitHub 連接器寫入逐次核准、無長期 Allow | 編譯者 2026-12-22 實測／查核紀錄 | F3 | F3 實測紀錄，未裁決升級 |
| Copilot MCP 逐檔寫入通但轉錄會出錯、約 6 credits | S4 實測 2026-12-22 | F3 | F3 實測紀錄，未裁決升級 |
| gh 路線留言與 squash merge 免核准卡、零 credits | S4 實測 2026-12-22 | F3 | F3 實測紀錄，未裁決升級 |
| worker／CLI 只做粗工、不替代五家定稿與 publish_gate 第二關 | S5（維護者裁示 2026-12-21，PR #98 留痕） | F3 | F3 實測紀錄，未裁決升級 |
| 阿文排程已改 gh 路線、待下一次實際排程回合驗證 | 編譯者 2026-12-22 實測／查核紀錄（排程實跑未驗證） | F3 | F3 實測紀錄，未裁決升級 |
| 麻糬實例雲端五家登入、Grok Cloudflare 浮動與重載三擺、NotebookLM 68 本 | 編譯者實測 2026-12-22 | F3 | F3 實測紀錄，未裁決升級 |
| 麻糬實例 gh／Copilot／Kiro／Codex 登入卡點與解法、agy 電話驗證暫停 | 編譯者實測 2026-12-22 | F3 | F3 實測紀錄，未裁決升級 |
| 麻糬實例免費 API worker 三通道、免費無中資規則、預檢／任務包／派工 skill | 編譯者實測 2026-12-22 | F3 | F3 實測紀錄，未裁決升級 |
| 麻糬貢獻免費模型盤點（API 清單為準、逐首收費非免費）、中資血統篩除、決策模型路由（Decider 因 Qwen 基座停用） | S6、S7、編譯者實測 2026-12-22 | F3 | F3 實測紀錄，未裁決升級 |
| 路由候選池擴充 AI CLI 5 席（Kiro Sonnet／Haiku 4.5、Codex 兩領 Luna、Copilot auto，8→13 席）、CLI credits 稀缺原則、GitHub 任務關鍵字規則直達 Copilot（非決策模型選擇） | 編譯者實測 2026-12-22 | F3 | F3 實測紀錄，未裁決升級 |
| 候選池動態收縮：OpenRouter 每日 50 次含所有模型、Gemini Helium 每日 20 次，本地計數＋429 標記、換日重置，模擬用滿 13 席縮到 8 席 | 維護者提供額度 2026-12-22、編譯者實測 | F3 | F3 實測紀錄，未裁決升級 |
| AI 團隊八家全員入池、角色由 Decision 2 分配、定稿選席五家族取代固定五家、公開前審查備選制（仍三家） | 維護者裁示 2026-12-25、麻糬實測 | F3 | F3 實測紀錄，未裁決升級 |
| Sonnet 手動指派與 Copilot 月中後非 GitHub 觸發條件、額度牆確認寫明領別與成本上限、測試材料先過公開邊界 | 維護者裁示 2026-12-25、麻糬實測 | F3 | F3 實測紀錄，未裁決升級 |
| 路由擴池 18 席家族選席、額度紀錄、覆蓋握手工具 27 項測試通過，八家制公開前審查實跑第一批 PR #109 | S8、麻糬實測 2026-12-25 | F3 | F3 實測紀錄，未裁決升級 |

## 相關

- [[guides/ai-team-free-record|五家 AI 免費版實測紀錄與分工建議]]
- [[guides/ai-github-handbook|AI 與人協作 GitHub 指導手冊]]
- [[notes/ai-tools/github-collaboration-practice-record|兩個公開 repo 的 GitHub 安全與協作設定：一次實作紀錄]]
- [[guides/collaboration-shared-principles|協作共用原則]]
