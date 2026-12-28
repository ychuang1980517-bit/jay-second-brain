---
title: GitHub 闖關任務地圖（QUEST）
type: synthesis
aliases: []
categories: [method, second-brain]
sources:
  - title: 私人封存 repo 盤點回收（原創文件，2026-12-28 公開）
    url: null
    url_status: withheld-private
    private_queue_id: salvage-2026-12-28
    public_scope: unverified
    accessed: 2026-12-28
    type: other
    independent: false
reviewed:
  by: 阿文私人 repo 全盤點回收（2026-12-28）
  signoff: pending cross-sign（待麻糬交叉審核，未簽核）
status: draft
stale_after: 2027-06-26
lang: zh-TW
quality:
  level: L1
  fact_level: FU
  publishable: false
created: 2026-12-28
updated: 2026-12-28
---

# 第二大腦 冒險任務：把 GitHub 指導手冊玩通關

> 這是 YEN 的 GitHub 實作闖關計畫，像 RPG 一樣一關一關打。
> 每一關都對照 `guides/ai-github-handbook.md` 的章節，驗收標準寫在關卡裡，通過才算破關。
> 規則：AI 開 PR，人合併 PR；壞掉先 revert，不要 force push 到 main；secret 絕對不進 repo。
> 版本：v1.0.0（2026-12-09）｜2026-12-15 更新到實際狀態：Level 0、1、3、4 已完成（1、3、4 是佇佮阿弟實際協作中做過，毋是練習關卡），Level 7 做一半，遷移 M1–M5 完成、M6 進行中。
> 後續發展（2026-12-13–15）：舊 第二大腦 kap 舊技能 repo 經 publish_gate 盤點轉 private 封存，乾淨公開版 公開第二大腦 repo kap 公開技能 repo 上線；阿弟 fork 了後 PR #1 merge 15 篇台灣文化筆記（85c2e924），index 更新 PR #2 merge（2f482878），公開第二大腦 repo 現此時 v2.1.0。

## 通關地圖

| 關卡 | 名稱 | 對照手冊 | 核心技能 | 獎勵 |
|---|---|---|---|---|
| Level 0 | 新手村：開村 | §2.1 | 建 repo、README、公開設定 | 村子建成 |
| Level 1 | 第一把劍：分支與 Commit | §2.2、§1.2、§1.6 | GitHub Flow、分支、commit、push | 學會不直接改 main |
| Level 2 | 任務布告欄：Issue | §2.4 | 開 issue、label、milestone、連結 PR | 任務有編號可追蹤 |
| Level 3 | 組隊出發：Pull Request | §2.3、§3.3 | 開 PR、PR 範本、draft、squash merge | 第一個合併的 PR |
| Level 4 | 審查之眼：Code Review | §2.3、§3.2 | 審 PR、留言、Copilot review、revert | 看得出 AI 沒看懂的地方 |
| Level 5 | 守門人：CI | §2.5、§1.4、§1.7 | Actions workflow、Lint/Test/Build | CI 全綠才能合併 |
| Level 6 | 結界：分支保護與 Rulesets | §2.3、§2.8 | 保護 main、required checks、禁止 force push | main 永遠可部署 |
| Level 7 | 寶物守護：安全 | §2.8、§3.5 | 2FA、Secret Scanning、Push Protection、Dependabot | secret 不外洩 |
| Level 8 | 雲端工坊：Codespaces | §2.6、§1.8、§1.9 | Codespace、devcontainer.json、Prebuild | 換電腦也能馬上開發 |
| Level 9 | 刻碑：Release 與版本 | §2.9 | Tag、Release、Changelog、語意化版本 | v1.0.0 正式發布 |
| Level 10 | 魔王：CI/CD 自動化 | §2.5、§1.7、§3.3 | schedule、部署、Playwright、LLM as a Judge、自動合併 | 軟體工廠雛形 |
| Bonus | 出村歷練：開源貢獻 | §2.14 | Fork、上游同步、good first issue | 第一個上游 PR |

## 關卡細節

### Level 0 新手村：開村 — 已破關
- [x] 在 <owner> 開公開 repo `第二大腦`，預設分支 main
- [x] README 寫用途：公開知識、公司資料不放進來
- [x] Muse 連結器讀取驗證通過，寫入驗證通過（README 更新提交 89916dc5）
- 驗收：打開 公開 repo 首頁 看得到 README、Public 標示

### Level 1 第一把劍：分支與 Commit — 已完成（實際協作中，2026-12-13–15）
- [x] 從 main 開分支，不要直接改 main（阿弟 PR #1、index PR #2 攏是分支作業）
- [x] 在分支上做小而完整的 commit，commit 訊息寫清楚
- [x] push 分支，GitHub 上看得到分支並開 PR
- 驗收：main 沒被直接改，分支上有一個小而完整的 commit
- 對照：手冊 §2.2 GitHub Flow、§1.6 commit 與 push、§1.2 本地與遠端

### Level 2 任務布告欄：Issue
- [ ] 開一個 issue，標題例如「Level 2：為 第二大腦 加上 issue 範本」
- [ ] 寫清楚問題、預期、驗收標準，貼 label（例如 enhancement）
- [ ] 在之後的 PR 描述裡用關鍵字連結這個 issue，合併時自動關閉
- 驗收：issue 有編號、有 label、有驗收標準，不是只有一句話
- 對照：手冊 §2.4 Issues、§1.10 Day 4 Issue 與 Labels

### Level 3 組隊出發：Pull Request — 已完成（實際協作中，2026-12-15）
- [x] 在分支上開 PR，base 是 main，head 是功能分支（阿弟 PR #1、index PR #2）
- [x] PR 寫標題、摘要（改了什麼、為什麼、怎麼驗證）
- [ ] 先開 draft PR 練習，再改成 ready for review，最後用 Squash 合併（未特別練，實作拄著才補）
- 驗收：PR diff 很小、看得懂，合併後 issue 自動關閉，分支已刪除
- 對照：手冊 §2.3 PR 流程、§3.3 標準協作流程

### Level 4 審查之眼：Code Review — 已完成（實際協作中，2026-12-15）
- [x] 審 PR：先看描述，再看 diff（阿弟 PR #1 照 publish_gate kap SCHEMA 審查）
- [x] 留審查留言，區分一定要修 kap P1 追蹤項（status 詞彙、sources 補登、index、反向 wikilinks）
- [ ] 練習救回：故意在分支上改壞一個小地方，再用 revert 救回，不要 reset / force push（未練，實作拄著才補）
- 驗收：能說出這個 PR 能不能合併、還缺什麼；revert 後歷史還在
- 對照：手冊 §2.3 審查順序、§1.6 改壞怎麼救、§3.2 Review 分工

### Level 5 守門人：CI — 已完成（2026-12-16，公開第二大腦 repo PR #13 merge）
- [x] 在 `.github/workflows/` 加第一條 workflow `ci.yml`，job 名 `docs`，跑 `scripts/check_docs.py`：受控詞彙、map period_ids、index/CHANGELOG 版本一致性、斷鏈、通用密鑰形狀硬擋（error）；sources 待補、placeholder、wikilink 斷鏈逐檔警告（warning）。私人 pattern 故意毋入 CI（腳本會公開），維持 publish_gate 本地第一關
- [ ] 故意推一個會失敗的 commit，看 Actions log 找出第一個失敗點（未做演練；error 案例已在本地 staging 實測，拄著真紅燈再補）
- [x] PR 頂頭 CI 全綠 merge，main 頂頭 `docs` check 嘛 success
- 驗收：PR 頁面看得到 CI 檢查，紅燈時知道是哪一關紅、不是亂猜
- 對照：手冊 §2.5 Actions CI/CD、§1.4 Gary Chen CI 影片、§1.7 kucw.io 實作

### Level 6 結界：分支保護與 Rulesets — 已完成（2026-12-16，公開第二大腦 repo）
- [x] 為 main 設定 Rulesets `protect-main`（Active）：要求 PR 才能合併（required approvals 0，家己開的 PR 袂予自核卡牢）、required status check `docs`、禁止 force push 與刪除、無 admin bypass（擁有者帳號嘛愛走 PR）；分支 up to date 無要求，免得阿弟 PR 一直相衝。干焦上游做，阿弟 fork main 莫設，sync 才袂予擋
- [x] 試著直接推 main，確認被擋下來（2026-12-16 實測：Repository rule violations，愛走 PR、required check docs）
- [x] 再走一次 Level 3 的 PR 流程，確認保護規則沒有把正常 PR 卡死（2026-12-16 PR #14 .gitignore，docs 綠燈正常 merge）
- 驗收：直接推 main 會失敗，走 PR 可以合併
- 注意：同一分支多條規則只有一條生效，job 名稱不要重複，否則 PR 會卡住
- 對照：手冊 §2.3 Branch protection / Rulesets、§2.8

### Level 7 寶物守護：安全 — 賰外洩演練（2026-12-17）
- [x] 確認 GitHub 帳號已開 2FA（2026-12-16 檢查未啟用；2026-12-17 YEN 親手綁 Authenticator app 並保存 recovery codes，阿文檢查確認 enabled、Preferred 2FA method 為 Authenticator app）
- [x] 開啟 Secret Scanning、Push Protection、Dependabot alerts（2026-12-16，公開第二大腦 repo kap 公開技能 repo 兩領攏本來未開、現已開；開 Dependabot 連帶開 dependency graph）
- [x] 檢查 repo 裡沒有 `.env`、API Key、金鑰（publish_gate 兩關盤點 kap 秘密掃描零命中；`.gitignore` 2026-12-16 補入兩領 repo，PR #14 / skills PR #1 merge）
- [ ] 演練一次 secret 外洩處理：先到服務商撤銷 / 輪換，再清理程式碼（只刪檔案再 commit 是不夠的，secret 還在歷史裡）
- 已做：email privacy 開啟、commit 改 noreply、Block command line pushes that expose my email 開啟、公開前 publish_gate 兩關驗證定為必要步驟
- 驗收：Security 設定三項確認 On；假 secret 經 API 推測試分支無予擋（假 token checksum 可能無效、抑是 API commit 無經過 push protection，未證實，測試分支已刪、無 alert），真 git push 測試等有本機 clone 才補
- 對照：手冊 §2.8 Security、§1.10 Day 20-25、§3.5 權限風險

### Level 8 雲端工坊：Codespaces
- [ ] 從 第二大腦 repo 開一個 Codespace，確認不用在本機裝環境就能看檔案、改檔案
- [ ] 加 `.devcontainer/devcontainer.json`，定義 image、擴充、post-create 指令
- [ ] 從一個 PR 直接開 Codespace，重現那個 PR 的狀態
- 驗收：新開的 Codespace 裡環境是一致的，用完記得停掉 / 刪除，不要燒掉免費額度（每月 120 core hours）
- 對照：手冊 §2.6 Codespaces、§1.8 官方頁、§1.9 Day 2-13

### Level 9 刻碑：Release 與版本 — 已完成（2026-12-16 補打 v2.6.0）
- [x] 打 tag 寫 Release，說明這一版有什麼、改了什麼（原定 v1.0.0，實際補打現行版 v2.6.0 佇 main f3580de，Releases 頁 Latest，notes 照 CHANGELOG v2.6.0 加同日基礎建設）
- [ ] 用 GitHub 的自動產生發布說明起手，再人工補 Breaking changes 與升級注意事項（未用自動產生，notes 人工照 CHANGELOG 寫；下版升版時試自動產生對照）
- [x] 更新 CHANGELOG.md（逐版記錄已行之有年，v2.6.0 佮 index 版本一致，CI 有檢查）
- 驗收：Releases 頁看得到 v2.6.0 Latest，tag 沒有被移動過；以後逐版升版就打 tag 寫 Release
- 對照：手冊 §2.9 Release / Tag / Changelog

### Level 10 魔王：CI/CD 自動化
- [ ] 加一條定時 workflow（`schedule` + cron，例如每天固定時間跑一次），參考 kucw.io 爬蟲例子：checkout → 跑腳本 → 把結果 commit 回 repo
- [ ] 加部署：把文件站或靜態頁面用 GitHub Pages 發布
- [ ] 進階第二道防線：Playwright 或 LLM as a Judge，CI 只是底線，不是全部
- [ ] 只有在 verification skill、獨立驗證、revert 能力都齊全時，才考慮自動合併；否則人合併 PR
- 驗收：定時任務真的會跑、失敗會寄信通知，部署成功後看得到網站
- 對照：手冊 §2.5、§1.7、§1.4 進階關卡、§1.5 pstack、§3.3

### Bonus 出村歷練：開源貢獻
- [ ] 找一個喜歡的專案，先讀 CONTRIBUTING、授權，找 `good first issue`
- [ ] 先在 issue 問維護者再開 PR，Fork → clone 自己的 fork → 開分支改 → 推回 fork → 開 PR 回上游
- [ ] 保持 fork 與上游同步
- 驗收：第一個 PR 從文件、錯字或壞連結開始，不要第一個 PR 就重構架構
- 對照：手冊 §2.14 開源貢獻流程

## 第二部：第二大腦遷移闖關（把 Notion / NotebookLM 的內容搬上 GitHub）

> v1.0.0 只有指導手冊，是因為那是當時唯一做成 Markdown 全文的內容。其他第二大腦內容本來在 Notion（索引）與 NotebookLM（本體），GitHub 是後加的公開鏡像，所以要一項一項搬過來，不是整批倒進去。
> 搬運規則：每搬一項，都走一次完整的 GitHub 流程（Issue → 分支 → PR → CI → 合併），這樣遷移本身就是在練 GitHub。分類見 `index.md`，不要超過兩層。
> v1.1.0 已搬的項目見下表，標 [x] 的是已推入，標 [ ] 的是下一輪要搬的全文版。

### 遷移 M1：總目錄與分類 — 已完成（v1.1.0）
- [x] 定分類：`guides/`、`notes/第二大腦/`、`notes/ai-cli/`、`notes/ai-tools/`、`notes/cross-machine/`、`inbox/`、`archives/`
- [x] 寫 `index.md`，列出全部 7 項內容、GitHub 路徑、Notion 連結、NotebookLM 來源編號、狀態
- [x] 更新 README 結構與 CHANGELOG
- 驗收：其他 AI 打開 `index.md` 就知道全部內容在哪裡、哪一項還只是精華版

### 遷移 M2：第二大腦方法論 — 全文已推（2026-12-09）
- [x] 推 `notes/第二大腦/how-to-build-第二大腦.md` 全文版，照 Notion 原文搬過來，含修正後的數字定位、Pocket 定位、PARA／Zettelkasten 張力、5 個原始來源
- [x] 已對照 Notion 全文，確認每一句都有來源，狀態已改成「全文已推」
- 驗收：精華版的每一句都能在 Notion 全文找到出處，沒有 Muse 自己加的數字

### 遷移 M3：免費 AI-CLI 團隊（FCC + herdr）— 全文已推（2026-12-09）
- [x] 推 `notes/ai-cli/fcc-team-integration.md` 全文版，照 Notion 原文搬過來：FCC 8082、ECPA 8317、magpie 3425、CC-SWITCH 直接模式
- [x] 推 `notes/ai-cli/herdr-multi-agent.md` 全文版：TUI v0.9.5、9 個 CLI 支援表、Aider 零支援
- [x] 推 `notes/ai-cli/herdr-roles-dispatch.md` 全文版：無內建角色、派工靠 lead 用 CLI，含提示詞模板與官方來源連結
- [x] 三篇皆已對照 Notion 全文搬過來，未改寫內容，狀態已改成「全文已推」
- 驗收：埠號、版本、支援表三項關鍵數字，與官方文件一致

### 遷移 M4：跨機整合與 AI 工具 — 全文已推
- [x] 推 `notes/cross-machine/tailscale-herdr-muse-chatgpt-antigravity.md` 全文（NotebookLM 來源 6）
- [x] 推 `notes/ai-tools/desktop-commander-mcp-gemini.md` 全文
- 驗收：兩篇全文的來源連結都在，錯誤說法（例如 Antigravity 每週次數、官方 Muse Bot）已標示為不可信

### 遷移 M5：指導手冊進 Notion 與 NotebookLM（反向同步）— 已完成（2026-12-09）
- [x] Notion 加一筆「AI 與人協作 GitHub 指導手冊」，寫摘要、11 章大綱、手冊連結，Status 已整理
- [x] NotebookLM 加手冊當第 7 個來源，驗證提問一次，確認它能引用手冊回答
- [x] `index.md` 第 7 項狀態改成 Notion 與 NotebookLM 都已打勾
- 驗收：三邊標題一致，Notion、NotebookLM、GitHub 都找得到同一份手冊

### 遷移 M6：以後每一則新知識 — 進行中（逐則照流程行）
- [ ] 新東西先放 `inbox/`，寫一句「這對我有什麼用」
- [ ] AI 團隊交叉檢查 → Muse 開原文核對 → 列來源連結
- [ ] 同時寫入三處：Notion 一筆、NotebookLM 一個來源、GitHub 一個 Markdown 檔
- [ ] 走 PR 流程推上 GitHub，合併後在 `index.md` 加一行，在 CHANGELOG 記一筆
- [ ] 加新主題升 minor（v1.2.0、v1.3.0），只修錯字升 patch，大改結構才升 major
- 驗收：新知識在三處都找得到，標題一致，來源連結都能點開

## 優先順序（2026-12-15 YEN 定）

原則：很少用到但很重要的先選出來做，因為實作中袂自然學著；跟阿弟實作就會用到的毋免急，邊做邊學；很少用到、重要性較低的排最後。

### 第一優先：很少用到但很重要，先做（設定一次，保護以後每一領 PR）
1. ~~Level 5 CI~~ 已完成（2026-12-16，PR #13）。
2. ~~Level 6 分支保護 kap Rulesets~~ 已完成（2026-12-16，protect-main 直接推實測予擋）。
3. ~~Level 7 安全補完~~ 已完成（倉庫三項 2026-12-16 開、帳號 2FA 2026-12-17 綁好；賰 secret 外洩演練屬第二優先邊做邊學）。
4. ~~Level 9 Release/tag 補打~~ 已完成（2026-12-16，v2.6.0 tag kap Release 上線）。

### 第二優先：重要，毋過實作就會用到，毋免急
- Level 2 Issue：阿弟下一批任務開始用 issue 追蹤，PR 連結自動關閉，邊做邊學。
- Level 3 賰的 draft/squash、Level 4 revert 演練：實作拄著才練。
- M6 新知識流程：逐則照行。

### 第三優先：很少用到、重要性較低，有空才做
- Level 8 Codespaces：私人電腦 kap 雲端 Muse 已經夠用，雲端開發環境需求低。
- Level 10 CI/CD 自動化：定時同步、部署是未來需求，CI 先有才談。
- Bonus 開源貢獻：有興趣的專案出現才做。
- 手冊官方再驗證（Copilot 方案、Codespaces 額度、Actions 計費、Live Share）：用到才查。

## 版本規則：v1、v1.1、v2 怎麼分

- 每一次推上去都是一個 commit，不是版本。
- 版本是打 tag + 寫 Release 的時候才算數。
- `v1.0.0`：第一版，本次推的手冊 + 本闖關計畫。
- `v1.1.0`：明天加一個新主題（例如第二大腦的新筆記），內容增加、沒有打破舊結構，就是 minor 升一格。
- `v1.1.1`：只修錯字、修連結、修小錯誤，就是 patch 升一格。
- `v2.0.0`：只有大改結構、改目錄、改命名、舊連結失效這種 breaking change，才升 major。
- 所以明天加新內容，先推 commit，再打 tag `v1.1.0`、寫 Release，就算是第二版。

## 進行方式

- 一次只打一關，不要一次開十個分支。
- 每一關完成後，在下面打勾，並在 CHANGELOG.md 記一筆。
- 卡關先看 Actions log、PR diff、官方文件，不要為了讓 CI 變綠而刪測試。
- 手冊寫錯就修手冊，修完再推一版，這就是邊做邊實驗。

## 相關筆記

[[guides/ai-github-handbook|AI 與人協作 GitHub 指導手冊]]、[[guides/collaboration-shared-principles|協作共用原則]]
