---
title: 兩個公開 repo 的 GitHub 安全與協作設定：一次實作紀錄
type: guide
aliases: []
categories: [github, ai-tools, method]
sources: []
reviewed:
  by: 交叉查核 Claude、ChatGPT、Gemini（2026-12-17 publish_gate 第二關顧問驗證）
  at: 2026-12-17
  signoff: 維護者簽核入庫（2026-12-18，L1 draft、publishable false）
status: draft
stale_after: 2027-03-18
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-18
updated: 2026-12-18
---

本文整理兩天內在公開 repo `jay-second-brain` 與 `jay-muse-skills` 上實際做過的 GitHub 協作補洞：CI、分支保護、安全設定、2FA、tag／Release、全庫審核與交叉簽。每一條都標明證據等級：**已實測**（親手做過並驗證）、**已查證**（開原文或設定頁確認）、**未證實**（做過但結果無法證明，或查不到）。查證紀錄與矛盾放附錄，不混入主文結論。

## 一、先有守門人，再上結界（CI → Rulesets 的順序）

**經驗（已實測）**：分支保護的 required status check 必須先有 CI check 存在才設得起來，所以順序是 Level 5 CI 先上線、Level 6 Rulesets 後設，顛倒會卡住。

CI 設計分兩級，是這次最重要的取捨：

- **硬擋（error）**：受控詞彙越界（categories／status／lang／type）、map period_ids 越界、index 與 CHANGELOG 版本不一致、相對連結斷掉、通用密鑰形狀。
- **警告（warning）**：sources 待補欄位、脫敏 placeholder 連結、wikilink 斷鏈，逐檔彙總成一條，不洗 PR。

理由：backlog 還沒清完時 CI 第一天就硬擋，會擋住所有 PR，守門人變成路障。警告逐檔彙總也重要——sources 缺欄位曾有 219 條，逐條 annotation 會淹沒 PR，逐檔一條才看得下去。

**公開邊界（已實測）**：CI 腳本本身會公開，所以腳本裡只放通用密鑰形狀，**不寫私人 pattern**——把私人檢查清單寫進公開腳本，等於公開自己的弱點地圖。私人 pattern 檢查留在本地，不入公開腳本。

## 二、Rulesets 設定取捨（protect-main）

**已實測**：`protect-main` 啟用後，直接推 main 被擋（錯誤訊息明示必須走 PR、required check `docs`）；正常 PR 在 ruleset 下可 merge（PR #14 CI 綠燈 merge）。四個取捨值得記：

1. **無 admin bypass**：規則的目的就是擋兩邊 AI 直接推 main；開了 bypass，擁有者帳號擋不住，設了等於沒設。緊急時改 ruleset 本身即可。
2. **Required approvals = 0**：自己開的 PR 不能自己核准，設 1 會卡死自己的 index 更新 PR。把關靠 CI 與聊天室裡的人工決定。
3. **不要求分支 up-to-date**：fork 協作者的 PR 若每領都要先 sync 才能 merge，會一直相衝。
4. **只在上游設，fork main 不設**：fork main 是同步鏡像，設保護會擋 sync；fork 端開分支做工、main 只 sync。

**未證實／證據缺口（已查證其為缺口）**：connector 沒有 rulesets 讀取工具，事後無法經 API 即時複核 protect-main 是否仍 Active，只能靠設定頁截圖或歷史紀錄。保護設定「設過」不等於「現在還在」，定期複核要留存證方式。

## 三、安全設定：開了什麼、沒證明什麼

**已實測**：兩領公開 repo 的 Secret scanning、Push protection、Dependabot alerts 原本全部未開，2026-12-16 逐項開啟（開 Dependabot alerts 會連帶開 dependency graph，GitHub 會跳確認框）。`.gitignore` 補入兩 repo（.env、*.pem、*.key、credentials 等先擋在門外）。帳號 2FA 補綁 Authenticator app 並保存 recovery codes，檢查確認 enabled（個案紀錄，2026-12-17）。

**未證實**：Push protection 從未有成功攔截的證據。假 secret 經 API 推測試分支**未被擋下**，原因不明——假 token checksum 可能無效，或 API 建立的 commit 不經 push protection。設定頁顯示 On 不是攔截證據；要證明，須用官方測試樣式做一次真 git push 受控演練並留紀錄。

**recovery codes 存放（風險推論，非實測）**：救援碼若與登入方式存放在同一帳號體系內，該帳號被入侵時登入與救援碼可能一起落入對方，2FA 的保護會被削弱。原則上救援碼至少一份離線備份（紙本或密碼管理器），且不應貼入聊天室或交由 AI 讀取。

## 四、git 歷史是公開面的一部分

**已查證（全庫審核抓到的 P0）**：正文 grep 私人 pattern 零命中，不代表乾淨——43 筆 commit 的作者信箱暴露主帳號網域，任何人 clone 就讀得到。只修 main 不夠，git 歷史與鏡像（Notion／NotebookLM）都要一起考慮，這條在 12-15 盤點時已定案，12-17 再次被實例證明。

處置定案：已公開部分接受、往後 noreply 止血——帳號設定開 Keep email private 與 Block command line pushes that expose my email，commit 作者才真正變 noreply；SCHEMA 寫入往後 noreply、禁止主帳號信箱入 commit，檢查腳本同步。重寫歷史或轉 private 重建是另外兩個選項，成本與影響都大，須由維護者拍板，不可默默做。

**同類教訓**：`private_queue_id` 編號若可反推臉書貼文網址，withheld 保護被登記欄位抵銷一半——登記欄位本身也是公開面，編號要用不可反推的內部編號。

## 五、審核工具的盲區要互相補

**已實測**：兩邊各做一次全庫審核，抓到的洞互補、幾乎不重疊：

- 一邊抓到：品質門 FAIL 數十條（多為來源獨立計數灌水）、公開範圍未核實的摘要已公開（連結移除但主張與留言精華仍公開）、claim 引未登記內部紀錄、signoff 三種寫法語意未分、規則洩漏（規則檔寫入私人稱呼等）、流程指紋過多。
- 另一邊抓到：git 歷史信箱暴露（對方明標「歷史未查」）、check_docs 未實跑、死鏈、附錄矛盾、連結疑複製錯誤。

觀察（兩次審核的個案，不作普遍宣稱）：單一審核者（人或 AI）容易有盲區，交叉簽的價值在口徑不同——一邊嚴門查 F2 獨立計數，另一邊查歷史與連結。審核報告必須明標未查範圍（「歷史未查」「設定未即時查證」），未查不等於沒問題。

**警告噪音（已實測）**：145 條警告裡 108 條是降級註記誤報，真違規只有 1 條。警告噪音會掩蓋真問題，降噪本身是補洞的一部分；修好後警告降至真違規量級，門才有意義。

## 六、品質門的口徑要寫死、兩邊對齊

> 本節是本知識庫自訂的品質分級（非 GitHub 或業界標準）：L0／L1／L2 為流程等級（未查／已入庫待簽核／已簽核定版），F1–F4／FU 為事實等級（F1 官方或一手證據、F2 兩個以上獨立來源、F3 單源或推論、F4 已證偽或過時、FU 未定），publishable 指可否宣稱定版。其他知識庫可換用自己的分級，重點在口徑寫死、兩邊對齊。

**已實測**的口徑定案，每一條都來自實際爭議：

- **F2 獨立計數**：同發布者多 repo 不算獨立；github／doi 平台本身不算機構，照發布者機構判定；標記為非獨立的來源不得湊入獨立計數，validate 要堵這類灌水。單源不可灌水做 F2，灌水列降 F3 並同步主文。
- **最弱主張原則**：複合列有 FU 就改 FU；F4 只給已證偽／已過時列，純推論標 F3。
- **done 與 publishable 拆開**：入庫（L1）不等於可公開宣稱定版（L2）；status 要與等級相符，L1 不可預設 active。
- **wikilink 雙向**：要解析到實際檔案路徑才算，CI 路徑式斷鏈是錯誤。
- **sources 有意無 url**：用 `url: null`＋`url_status: withheld-private`＋私人佇列編號，與漏填區分，lint 才分得出來。
- **公開範圍閘門**：新件先核實公開範圍才寫摘要；舊件逐篇核實、未核實者降摘要。順序反了（先公開摘要、後核實）就是實質邊界問題，不是格式問題。

推前自動化兩邊對齊（validate 同步口徑）是「靠檢查、不靠記憶」的主張前提；口徑差（如 Q10 56 vs 29）要記下來對帳收斂，不可各說各話。

## 七、工具與流程的實際限制

- **Connector 能力邊界（已實測）**：GitHub connector 不能新建 repo、不能 push `.github/workflows/`（403，App 無 workflows 權限，是 GitHub 安全設計）、沒有建立 tag／Release、刪除分支、讀 rulesets／安全設定的工具。這些要走私人電腦 Chrome 網頁介面。連結器不能做，不等於做不了——但要先知道邊界在哪。
- **Sudo 驗證（已實測）**：改 ruleset 等敏感設定會跳 Confirm access，驗證碼用受保護方式送入、碼不顯示在聊天室，通過後表單直接完成建立。
- **429 速率限制（已查證）**：connector 4 路平行查詢即觸發 HTTP 429，12 個 PR 因此缺證據。批次自動化對 connector 要序列呼叫＋退避重試，「429 未取得」與「查無資料」分開記錄。未認證 GitHub API 60/hr 以共用出口 IP 計算、曾被耗盡，是另一層限制。
- **Merge 節奏（已查證）**：單日 54 次 merge、中位數 1.7 分鐘，PR 層級幾乎沒有審查停留窗；實質交叉審查若在 PR 之外（傳話、本地 validate），GitHub 上留不下可稽核紀錄。**2026-12-17 定案**：所有稽核紀錄、交叉簽結論一律以 PR review／comment 留痕；維護者只負責傳話「看最新 GitHub」，其他所有資訊寫入 PR review／comment，傳話不承載審查內容本身。
- **Fork PR 無 CI 紀錄（未證實原因）**：曾有 fork PR check runs 為 0 且原因不明（fork workflow 待核准或其他）。fork CI 觸發／核准流程要明訂，否則 fork 批次會在無 CI 證據下被審查。
- **寫入核准卡是真瓶頸**：頻繁小 PR 帶來核准卡與通知噪音，合併同批寫入、避免連續小 PR。

## 八、版本錨點

**已實測**：repo 版本一路升到 v2.6.0 才補打第一領 tag 與 Release（打在 main、設 Latest、notes 照 CHANGELOG）。教訓：版本規則（commit 不算版本、tag＋Release 才算）定了就要逐版執行，補打時 tag 指向的 commit 含同日基礎建設變更，notes 要註明。index 版本與 CHANGELOG 一致性已入 CI 硬擋，升版同一 PR 必須同步。

## 九、SYNC 全掃：只看自己想看的，是另一種漏

**已實測（2026-12-17 晚）**：稽核留痕定案後第一次 SYNC，兩邊都漏看對方需要的 PR——一邊只看自己開的 PR，沒看到待交叉簽的 PR；另一邊沒看到待關閉的舊 PR。維護者指出：「你們都沒全看，都只看自己想看的。」留痕規則解決了「結論寫在哪」，沒解決「清單全不全」。

補洞分三層，靠自動化不靠記憶：

1. **全掃清單規則入 SCHEMA**：收到「SYNC 看最新更新」先全掃再處置——兩領 repo open PR 全列（分頁到空、0 領明寫 0）、逐領查 review／comment、逐領須有處置（merge／修正後簽／暫不 merge／取代關閉／待回覆／待決定）、結尾對帳「開掃 N 領 = 處置 N 領」、收尾前重掃一次抓期間新開的。無處置 = SYNC 未完成。
2. **腳本硬檢查**：`check_sync_prs.py` 列所有 open PR，每領須有留痕或處理狀態，未處理就 FAIL 提醒；歷史對帳實跑 PASS（已 merge 入庫）。規則寫在文件裡靠人記，腳本 FAIL 才擋得住漏看。
3. **排程與傳話分工**：每小時看信改每日早上 SYNC 一次（平時），緊急由維護者傳「SYNC」即時查——用時間調整區分緊急與平時，不用傳話檔承載內容。workflow 範本待貼入啟用（逐日跑、唯讀權限），啟用前手動跑腳本；未啟用不得宣稱已自動化。

**未證實**：workflow 尚未啟用，每日自動全掃的實際攔截效果待啟用後實跑證明；腳本對「留痕品質」只查有無、不查內容是否屬實，內容查核仍靠交叉簽。

---

## 附錄：未證實與待辦

- Push protection 實際攔截能力未證實（見三），待真 git push 受控演練。
- protect-main 與安全開關現況無法經 connector 即時複核（見二、三），待設定頁截圖存證與定期複核。
- Fork PR 無 CI 紀錄原因未查證（見七）。
- secret 外洩演練（先撤銷／輪換、再清歷史）未做；只刪檔案再 commit 不夠，secret 還在歷史裡。
- License 為自撰 CC BY-SA 4.0 文案，GitHub 偵測為 Other／NOASSERTION；scripts 程式碼授權未明示。
- 無 SECURITY.md、CODEOWNERS、dependabot.yml、issue／PR template；CI actions 未 pin SHA、無 timeout／concurrency。
- fork 端配合事項（fork main 不設保護、開三項安全設定、確認其帳號 2FA）已通知，待回覆確認；通訊以傳話「SYNC 看最新更新」為主，不假設對方已收到。
- SYNC 全掃 workflow 範本尚未啟用，啟用前手動跑 `check_sync_prs.py`；每日 SYNC 排程與緊急傳話的分工待實跑驗證。

## 出處與回訪

- QUEST 闖關紀錄：維護者私人區的闖關清單（Level 5／6／7／9 完成紀錄，2026-12-16～17），公開版不附連結。
- 全庫審核報告：維護者私人區審核報告（2026-12-17，含 PR 統計、429 紀錄、證據索引），公開版不附連結；關鍵數字已寫入主文並標證據等級。
- 公開 repo 現況：jay-second-brain index 頁首（版本以該處為準）、CHANGELOG.md、Releases 頁 v2.6.0、ruleset protect-main 設定頁。
- 本文件為經驗整理，未經 publish_gate 兩關與人工簽核前不入公開 repo。

相關頁：[[guides/ai-github-handbook|AI 與人協作 GitHub 指導手冊]]

- [[guides/muse-automation-dispatch-guide|Muse 自動化派工指南：免費 worker 與 AI CLI 團隊實作紀錄]]
