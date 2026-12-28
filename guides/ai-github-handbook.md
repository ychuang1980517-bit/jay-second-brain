---
title: AI 與人協作 GitHub 指導手冊
type: guide
aliases: []
categories: [github, guide]
sources:
  - title: GitHub Flow（GitHub Docs）
    url: https://docs.github.com/en/get-started/using-github/github-flow
    accessed: 2026-12-12
    type: article
    independent: true
  - title: Managing a branch protection rule（GitHub Docs）
    url: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule
    accessed: 2026-12-12
    type: article
    independent: false
  - title: Managing security and analysis settings（GitHub Docs）
    url: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository
    accessed: 2026-12-12
    type: article
    independent: false
  - title: Contributing to open source（GitHub Docs）
    url: https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source
    accessed: 2026-12-12
    type: article
    independent: false
  - title: GitHub Codespaces 功能頁
    url: https://github.com/features/codespaces
    accessed: 2026-12-12
    type: article
    independent: false
  - title: 給非技術人員的 Github 教學（Gary Chen，YouTube）
    url: https://www.youtube.com/watch?v=atqcAb7MFAM
    accessed: 2026-12-12
    type: video
    independent: true
  - title: What CI/CD do you need to know to write programs using AI?（Gary Chen，YouTube）
    url: https://www.youtube.com/watch?v=aCvEYczBVSY
    accessed: 2026-12-12
    type: video
    independent: false
  - title: 使用 GitHub Actions 實作 CI/CD、網路爬蟲（kucw.io）
    url: https://kucw.io/blog/github-actions-intro/
    accessed: 2026-12-12
    type: article
    independent: true
reviewed:
  by: Muse（阿文，2026-12-17 依 2026-12-12 研究紀錄編譯；維護者人工簽核待補）
  at: 2026-12-17
status: draft
stale_after: 2027-03-18
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-09
updated: 2026-12-18
---

# AI 與人協作 GitHub 指導手冊

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

> 本版是編譯版手冊（2026-12-18 更新，併入 2026-12-16～17 實作紀錄）：主文只留照做步驟與對照表，研究過程、未核實數字與矛盾移入附錄。舊版 81KB 研究報告堆積已退場，不再以研究紀錄冒充手冊。快變事實（額度、價格、產品名稱）以 as-of 2026-12-12 標示，使用前查官方文件。

## 主文：照做步驟

### 第一步：先分清四個詞

- **commit**：一次存檔點，訊息寫「改了什麼、為什麼」。
- **branch**：從 `main` 切出的獨立工作線，一組不相關變更一個分支。
- **push**：把本地 commit 送上 GitHub。
- **Pull Request（PR）**：請人（或未來的自己）審查這條分支，審過、檢查綠了才合併回 `main`。

非技術背景先建立這組心智模型再動手，順序見附錄研究摘要 [6]。

### 第二步：開 repo 時一次放好

1. `README.md`：用途、怎麼讀、怎麼貢獻。
2. `LICENSE`：授權寫明，不留猜測。
3. `.gitignore`：先擋掉金鑰、`.env`、本機產物，再開始 commit。
4. 視需要加 `CONTRIBUTING.md`、issue／PR 範本、`SECURITY.md`、`CODEOWNERS`。官方開源指南要求貢獻前先讀這些指引 [4]。

### 第三步：日常協作走 GitHub Flow

預設工作流：`main` 永遠保持可發布狀態；每項工作開短命分支；在分支上 commit；開 PR；等 CI（Lint／Typecheck／Test／Build 依專案而定）全綠；至少一人審查；合併後刪分支 [1][7]。Git Flow 只留給排程發布、多版本並行的團隊；Trunk-based 需要更成熟的 CI 與 feature flag，一般小團隊不預設採用（證據與取捨見附錄）。

AI 協作時多加三條：

- **任務先寫成 issue 或明確交代**：範圍、不要動什麼、驗收方式。AI 產出以 PR 形式回來，不直接改 `main`。
- **小 PR**：一個 PR 只做一件事，diff 人看得完。AI 寫得多不是價值，驗證得住才是。
- **人把關不可外包的清單**：公開範圍、權限與金鑰、`.github/workflows` 變更、刪除與 force push、對外發布。這些步驟 AI 可以準備，人必須核准。

### 第四步：CI 是底線，不是品質保證

在 `.github/workflows/` 放 workflow，讓 push／PR 自動跑檢查 [8]。CI 綠只證明機械檢查通過；內容正確性仍靠審查與原文核對。把每次修正盡量變成確定性檢查（lint 規則、測試、文件檢查），同一個錯不要靠人記性擋第二次。

實作取捨（2026-12-16～17 個案）：檢查分兩級——硬擋（error）給受控詞彙、版本一致性、斷鏈、通用密鑰形狀；警告（warning）給待補欄位與 placeholder，逐檔彙總一條不洗 PR。backlog 未清完時第一天全硬擋，守門人會變路障。CI 腳本本身會公開，腳本裡只放通用檢查，不寫私人 pattern——把私人檢查清單寫進公開腳本等於公開弱點地圖，私人檢查留本地。

### 第五步：保護 main

對 `main` 設 branch protection／ruleset：要求 PR 才能合併、要求狀態檢查通過、禁止 force push 與刪除 [2]。設定後實測一次「直接推 main 應被擋」，不要只看設定畫面就宣稱完成。fork 的 `main` 若是同步鏡像，不要設會擋 sync 的保護，規則只設在上游。

順序與取捨（2026-12-16 個案）：required status check 要先有 CI check 存在才設得起來，CI 先上線、ruleset 後設。無 admin bypass 時擁有者帳號也必須走 PR，規則才擋得住 AI 直接推 main；required approvals 設 0 的前提是自己開的 PR 不能自己核准、且把關靠 CI 與人工決定——CI 綠不等於內容正確，團隊規模或風險較高時應要求 approval 或 CODEOWNERS。不要求分支 up-to-date 可避免 fork PR 一直相衝，代價是合併前不保證與最新 main 相容。

### 第六步：安全四件套與帳號

公開 repo 至少開啟：Dependabot alerts、Secret scanning、Push protection；程式 repo 再加 Code scanning [3]。帳號開啟 2FA 並保存 recovery codes，救援碼至少一份離線備份、不要與登入方式存在同一帳號體系、不要貼入聊天室。secret 一旦外洩：先輪換（rotate）再清歷史，只刪 commit 不夠。fork PR 預設不給 secret；agent 只給最小權限。

設定開啟不等於攔截證據（2026-12-16～17 個案）：Push protection 設定顯示 On，但假 secret 經 API 推測試分支未被擋下、原因未證實。要宣稱防護有效，須做受控攔截演練並留紀錄。git 歷史也是公開面：正文乾淨不代表 commit 作者信箱、登記編號等 metadata 乾淨，只修 main 不夠，歷史與鏡像要一起考慮；往後用 noreply 作者信箱止血只影響未來 commit，不改既有歷史。

### 第七步：版本與發布

每次合併是 commit；打 tag 加寫 Release 才算一個版本。版號規則：加新主題升 minor、只修錯字升 patch、大改結構升 major。`index` 類入口檔的版本異動，同一 PR 同步 CHANGELOG，避免版本對不上。版本規則定了就逐版打 tag，累積多版才補打時 tag 指向的 commit 含其他變更，Release notes 要註明。

### 第八步：環境與工具（需要才用）

Codespaces 是雲端託管開發環境，以 dev container 檔案做 configuration-as-code，適合 onboarding 與重現 PR 環境 [5]。額度與價格是快變事實（as-of 2026-12-12 研究紀錄），本手冊不寫死數字，使用前查官方 billing 文件。AI coding 工具同理：先確認它在哪裡執行、拿到什麼權限、產出如何審查，再談模型強弱。

### 第九步：稽核留痕與全掃（多人／多 AI 協作）

交叉審查結論寫入 PR review／comment 留痕，不留在傳話或本地工具輸出裡；傳話只講「看最新更新」，審查內容本身寫在 PR。理由（2026-12-17 個案）：單日 54 次 merge、中位數 1.7 分鐘，審查若在 PR 之外，事後無法重建誰在何時依何證據簽了什麼。同步接手時先全掃所有 open PR 逐領列狀態與處置、結尾對帳領數，不只看自己開的或傳話提到的；清單完整性靠腳本檢查（無留痕就 FAIL），不靠記憶。腳本只查留痕有無，內容是否屬實仍靠交叉審查。

### 第十步：認清工具邊界與速率限制

AI 的 GitHub 連接器能力不等於 GitHub 本身：個案實測連接器不能新建 repo、不能寫 `.github/workflows/`（403）、沒有 tag／Release 與 ruleset 讀取工具，這些要走網頁介面。批次自動化對 API／連接器採序列呼叫加退避重試；平行查詢觸發 429 時，「未取得」與「查無資料」分開記錄，不要把缺證據寫成沒問題。保護設定「設過」不等於「現在還在」，無法經 API 複核的設定要留截圖存證並定期複核。

## 原創轉換：QUEST 對照表

下表把本 repo 已走過的闖關步驟對照手冊章節，讀者可照順序自檢。狀態以本 repo CHANGELOG 與 index 為準（as-of 2026-12-17），其他 repo 請自行核對。

| 關卡 | 做什麼 | 手冊對應 | 本 repo 狀態（2026-12-17） |
|---|---|---|---|
| 開局 | 建公開 repo、README、讀寫驗證 | 第二步 | 已完成（v1.0.0） |
| CI | PR 自動跑文件／品質檢查，硬擋與警告分開 | 第四步 | 已上線（v2.8.0 起含品質警告） |
| 分支保護 | ruleset 要求 PR 與檢查、擋 force push | 第五步 | 已啟用並實測直接推被擋 |
| 安全 | Secret scanning、Push protection、Dependabot；帳號 2FA 為通用建議 | 第六步 | repo 三項已開 |
| 版本 | tag＋Release、CHANGELOG 同步 | 第七步 | 已補打 tag 與 Release |
| 品質閘門 | 主文＋附錄、done 與 publishable 拆狀態 | 第三步人把關 | v2.8.0 入 SCHEMA，逐批清 backlog 中 |
| 稽核留痕 | 交叉簽結論寫 PR review／comment、SYNC 全掃對帳 | 第九步 | v2.8.7–v2.8.9 入 SCHEMA 與腳本，workflow 待啟用 |
| 實作紀錄 | 兩天補洞經驗逐條標證據等級入庫 | 全文 | v2.9.0 新增實作紀錄頁（L1 draft） |

## 主張與來源對照（claim 覆蓋）

| 主文主張 | 來源 | F 等級 |
|---|---|---|
| GitHub Flow 步驟 | [1] GitHub Docs | F1 |
| 分支保護可要求 PR／檢查、擋 force push | [2] GitHub Docs | F1 |
| 安全四件套名稱與用途 | [3] GitHub Docs | F1 |
| 貢獻前先讀指引檔 | [4] GitHub Docs | F1 |
| Codespaces 為雲端環境、dev container 設定 | [5] GitHub 官方頁 | F1 |
| 新手先學 commit／branch／PR 心智模型 | [6] 教學影片（僅標題／描述／章節核對） | F3，僅作學習路徑建議 |
| CI 關卡組成與「CI 是底線」 | [7] 教學影片＋[8] 實作文章 | F2 |
| Actions workflow 放 `.github/workflows/` | [8] 實作文章 | F3（單一機構，嚴門降級） |
| CI 兩級、ruleset 取捨、留痕與全掃、工具邊界 | 本 repo 實作紀錄頁（2026-12-16～17 個案） | F3（自家紀錄，個案不作普遍宣稱） |

## 出處與回訪

[1] https://docs.github.com/en/get-started/using-github/github-flow
[2] https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule
[3] https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository
[4] https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-open-source
[5] https://github.com/features/codespaces
[6] https://www.youtube.com/watch?v=atqcAb7MFAM
[7] https://www.youtube.com/watch?v=aCvEYczBVSY
[8] https://kucw.io/blog/github-actions-intro/

## 附錄：研究證據摘要與未裁決（查證紀錄，事實等級低於主文）

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| GitHub Flow：短命分支、PR、檢查綠了才合併 | S1 | F1 |
| 分支保護可要求 PR／狀態檢查、擋 force push 與刪除 | S2 | F1 |
| 安全設定含 Dependabot alerts、Secret scanning、Push protection | S3 | F1 |
| 貢獻前先讀 README／CONTRIBUTING 等指引 | S4 | F1 |
| Codespaces 為雲端託管開發環境、dev container 設定 | S5 | F1 |
| 新手先建立 commit／branch／PR 心智模型（學習路徑建議） | S6 | F3（僅標題／描述／章節核對） |
| CI 是底線而非品質保證、workflow 放 .github/workflows/ | S7、S8 | F2 |
| 本 repo QUEST 狀態（CI／ruleset／安全三項／tag） | 本 repo CHANGELOG／index（非外部來源） | F3（自家紀錄，引用前查 repo 現況） |

目的：保留 2026-12-12 研究的證據與矛盾，不讓研究過程冒充手冊知識。附錄主張未經主文等級查證者標 F3／FU。

- **影片證據限制（F3）**：原研究 6 支 YouTube 影片只核對頻道、時長、標題、描述與章節，未取得完整逐字稿；凡描述未列的細節不編造。主文因此只引用其學習路徑與概念順序，不引用片中未核實數字。
- **產量自述（FU）**：研究中「每月合併逾 10,000 PRs」「個人 2,500 PRs／月」等為團隊／個人自述，第三方口徑不一（約 2,000、2,462 並存），不可當可複製保證，已移出主文。
- **額度與價格（FU，快變）**：Codespaces／Actions 免費額度在原研究不同來源寫法不一且計費方式已變，主文改為不寫死、查官方 billing。
- **舊系列時效（F3）**：iThome 鐵人賽 2021／2024 兩系列的觀念（Actions、Codespaces、安全）仍可參考，但產品名稱、方案與定價已變動，主文不逐日複述，查現行官方文件。
- **AI 產品區分（FU）**：原研究對各家 AI coding 產品的版本與價格多來自第三方指南站，未逐一開官方頁核對，主文只留「先確認執行位置、權限、審查方式」的通用原則。
- **權限風險（F3）**：PR／issue 隱藏指令劫持 CI agent 的案例來自 2026 年第三方研究整理，主文只採其防禦原則（最小權限、workflow 變更逐行審、fork 不給 secret），案例細節待開原文再入主文。
- **未裁決清單**：①各 AI coding 工具現行版本／價格官方核對；②Codespaces／Actions 現行額度；③維護者人工簽核（硬門檻第 4 項）待補，簽核前本篇分級為 L1（內容成熟度評估為 L2 候選）、publishable: false、status: draft，非定版宣稱。

相關頁面：[[guides/ai-team-free-record]]

## 相關

- [[notes/ai-tools/gradient-descent-to-mingpt]]
- [[guides/ai-team-free-record]]

- [[guides/muse-automation-dispatch-guide|Muse 自動化派工指南：免費 worker 與 AI CLI 團隊實作紀錄]]
- [[notes/ai-tools/github-collaboration-practice-record|兩個公開 repo 的 GitHub 安全與協作設定：一次實作紀錄]]
- [[guides/collaboration-shared-principles|協作共用原則]]

相關回收頁：[[guides/github-quest-levels|GitHub 闖關任務地圖]]
