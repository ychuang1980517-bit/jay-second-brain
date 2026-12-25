# jay-second-brain

第二大腦知識庫（LLM_WIKI）：公開網路知識整理，給人與 AI 共用，聚焦台灣語文文化傳承與 AI 工具方法。

本 repo 是公開可讀的 draft 知識庫：110 頁條目全數 `status: draft`、`publishable: false`（L1 109 篇、L2 1 篇蔡阿信範本），尚未經人工簽核晉升定稿；「公開」指可讀與誠實標級，不等於已驗證定稿。私人筆記與對話不在此處。引用任何一頁前先看其 quality 分級與狀態。內容授權 CC BY-SA 4.0，見 `LICENSE`；第三方引文依其原授權處理。

## 先讀這三份

1. `index.md`：總目錄與入口，含各頁狀態標示。
2. `SCHEMA.md`：格式規範，frontmatter、wikilinks、aliases、來源追溯、過期日與知識品質規則。
3. `purpose.md`：為什麼做這個第二大腦——夢想、分層與品質原則（2026-12-17 補齊）。

## 結構

- `guides/`：可以照著做的長篇手冊，含 `guides/taigi-production/` 台語文生產方法
- `notes/second-brain/`：第二大腦方法論
- `notes/ai-cli/`：免費 AI-CLI 團隊方法
- `notes/ai-tools/`：AI 工具解析
- `notes/cross-machine/`：跨機整合方法
- `notes/taiwan-culture/`：台灣歷史文化筆記（categories 分 history／culture／literature／art 四類，兼具多列）
- `purpose.md`：目的與品質原則
- `CHANGELOG.md`：版本紀錄

分類用兩層：第一層是 PARA，第二層是主題，不要超過兩層。

## 貢獻與公開邊界

- 每筆知識都要有來源連結，開啟原文確認後才寫入，不只靠 AI 投票；矛盾並列登記，不自動調和。
- 私人材料、朋友限定或第三人私人內容、未經同意的照片、公司資料、憑證金鑰，一律不進公開 repo。
- 推公開必經 publish_gate 兩關：第一關自驗（隱私 scrub、宣稱降級、來源核對），第二關獨立顧問複查，維護者核准後才公開；公開範圍未核實的來源只登記 withheld 線索，主文只寫公開資訊查證到的部分（SCHEMA Q9）。
- fork 貢獻先 sync 上游（Update branch，不 Discard 本地提交）再開 PR，避免用舊版規則寫作。
- 公開 `index.md` 由上游維護；貢獻者提供新增／修改清單與連結，index 版本異動的同一 PR 必須同步 `CHANGELOG.md`。
- 內容用 Pull Request 送回，PR 說明寫清楚新增或修改哪些頁、來源是什麼；不要直接推 main。
- 鏡像（如 Notion、NotebookLM）只從本 repo 單向同步，不反向回寫。

## 版本

目前版本見 `index.md` 頁首。加新主題是 minor 版號，只修錯字是 patch，大改結構才是 major 版號。
