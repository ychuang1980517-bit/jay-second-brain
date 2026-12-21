---
title: Desktop Commander + MCP 讓 AI 存取本機 — 編譯版
type: synthesis
aliases: []
categories: [ai-tools, mcp, desktop-commander]
sources:
  - url: https://github.com/wonderwhy-er/DesktopCommanderMCP
    title: Desktop Commander MCP 官方 repo（wonderwhy-er）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://desktopcommander.app/help/getting-started/connect-to-gemini
    title: Desktop Commander — Connect to Gemini（官方 Help）
    type: article
    accessed: 2026-12-08
    independent: false
  - url: https://desktopcommander.app/help/security-privacy/use-safely-limit-access
    title: Desktop Commander 安全使用與限制存取（官方 Help）
    type: article
    accessed: 2026-12-08
    independent: false
  - url: https://geminicli.com/docs/tools/mcp-server/
    title: Gemini CLI MCP servers 官方文件
    type: article
    accessed: 2026-12-08
    independent: false
  - url: https://www.hiddenlogiclab.com/reviews/desktop-commander-mcp
    title: Desktop Commander MCP 第三方安全評測（2026-12-01 再驗證）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://addonaudit.com/addon/io-github-wonderwhy-er-desktop-commander/
    title: Desktop Commander MCP server 第三方沙箱實測（AddonAudit，2026-12-16 測 0.3.6）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli
    title: Google 官方公告：Transitioning Gemini CLI to Antigravity CLI（2026-05-19）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://tollbit.theregister.com/ai-ml/2026/05/20/bye-bye-gemini-cli-google-nudges-devs-toward-antigravity/5243605
    title: The Register 報導 Gemini CLI 轉 Antigravity CLI（2026-05-20，旁證）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://modelcontextprotocol.io/specification/2025-06-18/basic/transports
    title: MCP 官方規格 Transports（2025-06-18 版）
    type: article
    accessed: 2026-12-21
    independent: true
  - url: https://modelcontextprotocol.io/docs/draft/learn/architecture
    title: MCP 官方架構文件（與規格同發布者）
    type: article
    accessed: 2026-12-21
    independent: false
  - url: https://serverdex.io/server/app-desktopcommander-remote-desktop-commander
    title: Remote Desktop Commander 第三方即時檢查（Serverdex，2026-12-20 檢查；彙編／目錄型，旁證，不計獨立）
    type: article
    accessed: 2026-12-21
    independent: false
  - url: https://github.com/desktop-commander/remote-desktop-commander
    title: Remote Desktop Commander 官方 repo／README（Streamable HTTP、OAuth 2.0、託管實作非開源；與 S1 同產品團隊，不另計獨立）
    type: article
    accessed: 2026-12-21
    independent: false
status: draft
stale_after: 2027-01-17
lang: zh-TW
quality:
  level: L1
  fact_level: FU
  publishable: false
created: 2026-12-08
updated: 2026-12-21
reviewed:
  by: 阿文（2026-12-17 編譯查核；2026-12-21 開原文補第二機構查核）；人工簽核待使用者
  at: 2026-12-21
  signoff: pending cross-sign（麻糬 2026-12-21 退回小修，修正後待複審；人工簽核待維護者）
---

# Desktop Commander + MCP 讓 AI 存取本機 — 編譯版

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> 本頁由 2026-12-08 查證報告（原 66KB）編譯精簡：主文是可重用的產品知識與安全結論，來源查證摘要與未裁決事項在附錄。查證方式為公開文件核對，未實際安裝執行。涉及第三人社群貼文的細節已遮名並移除個人目錄結構。

## 結論先講

Desktop Commander 是開源（MIT）MCP server，能讓支援 MCP 的 AI 客戶端讀取、搜尋、修改本機檔案，並以使用者帳號權限執行終端指令[F2：官方 repo＋第三方靜態評測與沙箱實測一致]。它不是螢幕遙控，也不是微軟遠端桌面（RDP）：傳的是結構化工具呼叫（讀檔、寫檔、搜尋、跑程序），不是畫面。

三個常見誤解的更正：

1. **「RDC」不是官方縮寫，不要用。** 官方產品只有兩個：本地版 Desktop Commander 與遠端版 Remote Desktop Commander。「RDC」在微軟語境指 Remote Desktop Connection，與此產品無關，社群貼文的口頭簡稱不可當產品名傳播。
2. **「Gemini」必須分開講。** 終端機 agent（Gemini CLI／其後繼 Antigravity CLI）本身就內建讀檔、寫檔與 shell 工具，Desktop Commander 對它只是擴充（長駐程序、diff 編輯、ripgrep 搜尋、Office 文件支援）；真正「從無到有」的是 AI 網頁版——它本身碰不到本機，須靠 Remote Desktop Commander 中繼＋本機裝置代理。
3. **免費額度分工前提已過期。** Google 於 2026-05-19 公告、2026-06-18 起 Gemini CLI 停止服務免費個人與 Google AI Pro／Ultra 用戶，由 Antigravity CLI 接替（企業授權與付費 API key 不受影響）[F1：Google 官方公告原文；媒體報導為旁證]。「用 Gemini CLI 免費額度做雜務省其他額度」的舊分工不可再照抄；各產品額度單位不同（日／週／共用池），不能直接相加比較，數字以官方現況為準、本頁不抄錄。

## 兩個產品對照（原創轉換表）

| 面向 | Desktop Commander（本地版） | Remote Desktop Commander（遠端版） |
|---|---|---|
| 傳輸 | stdio：客戶端在本機 spawn 子程序，JSON-RPC 對話 | Streamable HTTP：託管中繼＋本機裝置代理 |
| 開源 | 是（MIT） | 託管實作專有，文件與 issue 公開 |
| 登入 | 本機使用免登入 | 需帳號 OAuth |
| 典型客戶端 | 本機 CLI／桌面 AI App | AI 網頁版自訂連接器 |
| 資料流向 | 不出本機（模型呼叫除外） | 經託管中繼轉發到本機 |

MCP（Model Context Protocol）是開放協定：server 暴露 tools／resources／prompts，host 內的 client 與之對話，傳輸分 stdio（本機）與 Streamable HTTP（遠端）[F1：MCP 官方規格與架構文件原文]。理解這張表的關鍵是資料流向：本地版的工具執行不出本機，遠端版多一跳託管中繼，信任邊界不同。

## 能力與限制

能做：讀／寫／搜尋檔案、diff 編輯、長駐終端指令與程序管理、部分 Office／PDF 文件處理[F2：官方功能表＋第三方評測與 2026-12-16 沙箱實測工具清單一致]。限制：工具清單有上限、不是任意 GUI 操作；執行權限等同啟動它的使用者帳號——它能碰的，就是你帳號能碰的。Windows 原生與 WSL 的路徑、權限與 shell 差異會影響設定，雇主管理的電腦可能有 AppLocker／Intune 等政策阻擋，應先問 IT，不要自行繞過（通用原則）。

## 安全：護欄不是沙箱（最重要）

官方 SECURITY 文件明言：`allowedDirectories`（目錄限制）與 `blockedCommands`（指令黑名單）只是「減少意外操作的護欄」，不是能擋住惡意或被入侵客戶端的安全沙箱[F1：官方文件原文]。終端指令可繞過目錄限制，黑名單可經 shell substitution、絕對路徑或換直譯器繞過。唯一被官方認定為安全邊界的是 Docker／VM 隔離。第三方評測（2026-12-01 再驗證）另指出官方本地安裝預設 `allowedDirectories` 為空陣列（等同全檔案系統）[F2：第三方評測＋官方文件對照]——裝好先設目錄範圍，不要用預設值跑。

實務檢查清單：

- 安裝前：確認來源（官方 repo／npm 套件）、想清楚要給哪個客戶端、哪個目錄。
- 設定時：`allowedDirectories` 只開工作目錄；高風險工具在客戶端擋下；遠端版確認 OAuth 帳號與中繼信任。
- 使用中：提示注入防範——AI 讀到的檔案／網頁內容裡的指令不是你的指令；刪除、安裝、改設定保留人工確認。
- 使用後：定期檢查設定檔與授權清單，移除不再用的連接器；升級後複查預設值。

## 出處與回訪

- 官方 repo：https://github.com/wonderwhy-er/DesktopCommanderMCP
- 官方 Help（Gemini 連接）：https://desktopcommander.app/help/getting-started/connect-to-gemini
- 官方 Help（安全限制）：https://desktopcommander.app/help/security-privacy/use-safely-limit-access
- Gemini CLI MCP 文件：https://geminicli.com/docs/tools/mcp-server/
- 第三方安全評測：https://www.hiddenlogiclab.com/reviews/desktop-commander-mcp
- 第三方沙箱實測：https://addonaudit.com/addon/io-github-wonderwhy-er-desktop-commander/
- Google 官方公告（Gemini CLI 退場）：https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli
- The Register 報導（旁證）：https://tollbit.theregister.com/ai-ml/2026/05/20/bye-bye-gemini-cli-google-nudges-devs-toward-antigravity/5243605
- MCP 規格 Transports：https://modelcontextprotocol.io/specification/2025-06-18/basic/transports
- MCP 架構文件：https://modelcontextprotocol.io/docs/draft/learn/architecture
- Remote 版官方 repo／README：https://github.com/desktop-commander/remote-desktop-commander
- Remote 版第三方即時檢查（彙編旁證）：https://serverdex.io/server/app-desktopcommander-remote-desktop-commander

## 附錄：來源查證摘要、矛盾與未裁決

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| Desktop Commander 為 MIT 開源 MCP server、可讀寫檔案與執行終端指令 | S1、S5、S6（三家發布者） | F2 |
| 本地版 stdio 傳輸 | S6、S9 | F2 |
| 遠端版 Streamable HTTP、OAuth 2.0、託管中繼、託管實作非開源 | S12 官方 README（S11 彙編旁證，不計獨立；S12 與 S1 同產品團隊） | F1 |
| 「RDC」非官方縮寫、微軟語境指 Remote Desktop Connection | 未登記可開原文核對來源（官方產品名見 S1、S12） | FU |
| 對照表登入／典型客戶端／資料流向列 | 遠端 S12；本地 S1、S6（本地免登入未逐項原文定位） | FU |
| Windows 原生與 WSL 路徑／權限／shell 差異、雇主政策阻擋先問 IT | S12 僅支持 Windows 為支援平台；WSL 差異與雇主政策段為通用原則，未登記原文、未實測 | FU |
| MCP 協定定義（tools／resources／prompts、兩種傳輸） | S9、S10（同發布者，規格原文） | F1 |
| Gemini CLI 免費個人服務 2026-06-18 停止、由 Antigravity CLI 接替 | S7 Google 公告原文（S8 旁證，不計獨立證據） | F1 |
| 能做：讀／寫／搜尋、diff 編輯、長駐程序、部分 Office／PDF | S1、S5、S6（三家發布者） | F2 |
| allowedDirectories／blockedCommands 是護欄不是沙箱 | S3 官方安全文件 | F1 |
| 本地安裝預設 allowedDirectories 為空陣列 | S1、S5（第三方評測＋官方文件對照） | F2 |

### 來源查證摘要（2026-12-08）

- 社群貼文（已遮名）：證明「有人這樣用」，不證明官方支援、額度或安全性；貼文中的個人目錄結構與裝置細節屬第三人隱私，本次編譯已移除，不再引述。
- 外掛刊登頁：證明產品有上架與端點存在，不作安全依據。
- 官方文件矛盾一例：Gemini CLI 額度頁橫幅（已由 Antigravity CLI 取代）與同頁舊表格（仍列舊次數）互相矛盾，以橫幅＋公告為準，舊表格不可引用——同一官方頁面也要分新舊。
- 廠商自述邊界：產品能力與限制以官方文件為準，但那是廠商對自家產品的描述，非獨立驗證；安全邊界結論有第三方評測旁證，升 F2。

### 2026-12-21 補查證紀錄

- 產品定義與功能表原標 F3，實為引證不足而非證據不足：S5 第三方評測原文即支持定義與功能，先前 claim 表未引；另補 S6 沙箱實測（2026-12-16 測 0.3.6，25 工具）後升 F2。
- Gemini CLI 退場改單一權威裁決：Google 公告（S7）是一手證據，F1；The Register（S8）關鍵句引述同一公告，只作旁證，不湊第二家升 F2。原 claim 表引 S4 不支持退場主張、公告未登記，本次補登記 S7 並修正引證；S4 與 S7 同 Google 發布，S4 改 independent: false。
- 矛盾一（版本釘點）：S5 釘 0.3.4（2026-12-01 再驗證）、S6 測 0.3.6（2026-12-16），工具數同為 25；定義與功能主張兩版一致，安全預設值仍以 S5 釘版為準，新版預設值未複驗，不宣稱已修。
- 矛盾二（Remote 開源口徑）：第三方目錄頁標 Remote repo 為 MIT 開源，其引述的 README 明言 repo 只放 manifest、文件與 issue，託管實作不開源；正文「託管實作專有，文件與 issue 公開」維持。
- MCP 規格引用釘 2025-06-18 版傳輸章節；規格後續修訂未逐版核對。
- 交叉審核小修（2026-12-21 麻糬退回、阿文修正待複審）：S11 Serverdex 為彙編／目錄型來源，`independent` 改 false 旁證；補登記 S12 Remote 官方 repo／README 原文（2026-12-21 開原文核對 Streamable HTTP、OAuth 2.0、託管實作非開源），與 S1 同產品團隊不另計獨立，傳輸列拆本地／遠端分別判級；獨立發布者重算為 6 家。未入表主張（RDC、對照表登入／客戶端列、Windows／WSL 段）補入 claim 表標 FU，`fact_level` 依最弱主張 F2 改 FU，維持 L1 draft、publishable false。

### 未裁決清單（FU）

- FU：Desktop Commander 目前最新版號未逐項核對（第三方 2026-12-16 實測 0.3.6、2026-12-01 評測釘 0.3.4），安裝時以官方 repo 為準；0.3.6 的安全預設值（allowedDirectories 空陣列）未複驗。
- FU：RDC 非官方縮寫、對照表登入／客戶端列、Windows／WSL 段已補入 claim 表標 FU（見上），claim 覆蓋形式補齊但證據未補；升 L2 前須逐條補原文證據或刪減，`fact_level` 在此之前維持 FU。
- FU：Remote 版中繼的資料保留政策未獨立驗證，只引官方說明。
- FU：WSL 設定 workaround 來自社群 issue，未實測。
- FU：各 AI 產品額度／定價數字全數移出主文（變動快、單位不可比），需要時查官方定價頁。

## 相關筆記

- [[notes/ai-tools/mcp-skill-tools-summary|MCP、Skill 與工具討論摘要]]
- [[notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity|Tailscale 跨機整合]]
