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
  - title: "S2 OpenAI Help Center〈Using Codex with your ChatGPT plan〉（Codex 含 Free 方案、額度依方案不同）"
    url: "https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan"
    accessed: 2026-12-21
    type: article
    independent: false
  - title: "S3 Pi 官方 providers 文件（Google Gemini 用 GEMINI_API_KEY 或 auth.json、權限 0600）"
    url: "https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/providers.md"
    accessed: 2026-12-21
    type: article
    independent: true
  - title: "S4 本 repo PR #102（補欄位批次：Copilot 路線開 PR、交叉審核通過後 gh 路線留言與 squash merge 實測）"
    url: "https://github.com/ychuang1980517-bit/jay-second-brain/pull/102"
    accessed: 2026-12-22
    type: article
    independent: false
  - title: "S5 本 repo PR #98（Muse 自動化派工指南入庫與 worker scope 劃界裁示留痕）"
    url: "https://github.com/ychuang1980517-bit/jay-second-brain/pull/98"
    accessed: 2026-12-22
    type: article
    independent: false
reviewed:
  by: 編譯者自驗（2026-12-21 實測紀錄彙整、2026-12-22 gh 路線更新，待交叉查核與人工簽核）
  at: 2026-12-22
  signoff: pending
status: draft
stale_after: 2027-01-21
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-21
updated: 2026-12-22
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

## 出處與回訪

- S1、S2：OpenAI 官方 Help Center，Codex 額度口徑以此為準，引用前重查更新日期。
- S3：Pi 官方 providers 文件，key 存放方式以此為準。
- S4：本 repo PR #102，gh 路線與 Copilot 備援路線的實測證據（自有紀錄，independent false）。
- S5：本 repo PR #98，worker／CLI scope 劃界裁示留痕（自有紀錄，independent false）。
- 其餘數字為 2026-12-21 編譯者實測紀錄（合成萃取題：埋入 1911-05-03 與 1911-05-04 日期矛盾，測 worker 能否正確輸出 JSON 並抓出矛盾），屬單一來源實測，F3 等級；工具版本 agy 1.6.1、Kiro CLI 3.13.0、Copilot CLI 1.0.129、Muse 0.164.0-alpha.9、OpenCode 2.6.6。

## 附錄：查證紀錄與矛盾

查證紀錄：2026-12-21 先查官方文件與最新狀況（額度、免費層存續、安裝方式），再逐隻安裝實測；安裝腳本先下載檢視才執行。Kiro headless 文件曾有衝突（一邊說 device flow 登入後可 `--no-interactive`，一邊說 headless 需付費 API key），實測裁決：免費版登入後 headless 可用，API key 只在 CI 需要。

來源發布者註明：S1、S2 發布者為 OpenAI（同機構，只計一筆 independent）；S3 發布者為 Pi 專案（earendil-works），github.com 只是寄存平台。

矛盾與未裁決：OpenCode 免費通道不通的原因未查明（通道限流、地區、或 VM 出口問題皆未證實），只記錄現象不猜原因。agy 額度數字官方未公開，不以體感推數字。

### claim 對帳表

入表主張全對帳（12/12）：

| 主張 | 來源 | 等級 |
|---|---|---|
| ChatGPT 與 Codex 共用額度、Instant 不計入 | S1 | F3 |
| Free 方案含 Codex | S2 | F3 |
| Pi 的 Google key 存 auth.json 權限 0600 | S3 | F3 |
| 三條金庫直連通道實測秒數與眉角 | 編譯者實測 2026-12-21 | F3 |
| 四隻 CLI 實測秒數、credits 與眉角 | 編譯者實測 2026-12-21 | F3 |
| OpenCode 免費推理在雲端逾時 | 編譯者實測 2026-12-21 | F3 |
| Gemini CLI 個人免費 OAuth、Qwen OAuth 免費層已結束 | 編譯者查證 2026-12-21 | F3 |
| GitHub 連接器寫入逐次核准、無長期 Allow | 編譯者 2026-12-22 實測／查核紀錄 | F3 |
| Copilot MCP 逐檔寫入通但轉錄會出錯、約 6 credits | S4 實測 2026-12-22 | F3 |
| gh 路線留言與 squash merge 免核准卡、零 credits | S4 實測 2026-12-22 | F3 |
| worker／CLI 只做粗工、不替代五家定稿與 publish_gate 第二關 | S5（維護者裁示 2026-12-21，PR #98 留痕） | F3 |
| 阿文排程已改 gh 路線、待下一次實際排程回合驗證 | 編譯者 2026-12-22 實測／查核紀錄（排程實跑未驗證） | F3 |

## 相關

- [[guides/ai-team-free-record|五家 AI 免費版實測紀錄與分工建議]]
- [[guides/ai-github-handbook|AI 與人協作 GitHub 指導手冊]]
- [[notes/ai-tools/github-collaboration-practice-record|兩個公開 repo 的 GitHub 安全與協作設定：一次實作紀錄]]
