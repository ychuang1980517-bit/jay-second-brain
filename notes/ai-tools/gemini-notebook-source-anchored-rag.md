---
title: Gemini Notebook（原 NotebookLM）與來源錨定方法（RAG 類比）
type: method
aliases: []
categories: [ai-tools, second-brain]
sources:
  - title: NotebookLM is now Gemini Notebook
    url: https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
    accessed: 2026-12-16
    type: article
  - title: Add or discover new sources for your notebook
    url: https://support.google.com/gemininotebook/answer/16215270?co=GENIE.Platform%3DAndroid
    accessed: 2026-12-16
    type: other
  - title: Learn about Gemini Notebook's plans
    url: https://support.google.com/gemininotebook/answer/16213268
    accessed: 2026-12-16
    type: other
  - title: I started using NotebookLM with Evernote and I'm not going back
    url: https://www.xda-developers.com/using-notebooklm-with-evernote/
    accessed: 2026-12-16
    type: article
  - title: Use Gemini in Chrome
    url: https://support.google.com/gemini/answer/17117411?hl=en
    accessed: 2026-12-16
    type: other
reviewed:
  by: AI 團隊交叉查核（ChatGPT、Gemini）
  at: 2026-12-16
status: active
stale_after: 2027-03-16
lang: zh-TW
---

# Gemini Notebook（原 NotebookLM）與來源錨定方法（RAG 類比）

這頁分兩層：產品現況會變，方法不會。現況段查證日期為 2026-12-16，三個月內應回訪；方法段講的是「來源錨定」工作流，換任何工具都成立；標題的 RAG 是方法類比，指先檢索來源段落、再據此生成的近似流程，非宣稱 Google 的內部實作就是 RAG，Google 未公開其檢索實作細節。第二大腦把此工具用作查詢鏡像，整體架構見 [[how-to-build-second-brain]]，跨家 AI 分工見 [[ai-team-free-record]]。

## 產品現況（2026-12-16 查證）

Google 官方部落格於 2026-07-16 宣布 NotebookLM 改名為 **Gemini Notebook**，仍是獨立產品，並擴展到 Gemini app 與 Google Search。舊心得文若照舊名稱與舊介面寫操作，現在已過時。

官方說明列出的來源類型包括 PDF、Google Docs／Slides／Sheets、Word、Markdown、CSV、ePub、Web URL、公開 YouTube 影片（只匯入字幕逐字稿）、音訊與圖片等；每份來源上限 500,000 字或上傳檔 200MB（[官方來源說明](https://support.google.com/gemininotebook/answer/16215270)，查證 2026-12-16）。Web URL 匯入範圍依同一官方頁：只擷取該 HTML 網頁的文字內容，圖片、嵌入影片與巢狀網頁不匯入，付費牆網頁不支援。方案上限依[官方個人方案頁](https://support.google.com/gemininotebook/answer/16213268)（查證 2026-12-16，官方標示使用上限可能變動）：免費每 notebook 50 份來源、Plus 100、Pro 300、Ultra 500–600。

**截至 2026-12-16 查核之官方來源清單未列 Evernote／ENEX 直接匯入**：官方來源清單未列 Evernote 或 ENEX 遷移工具；公開實作的做法是把筆記匯出 PDF 或文字再上傳，產出再貼回筆記軟體。這是「清單缺席＋公開實作」的結論，不是官方宣布永不支援，回訪時應再確認。

## 方法：來源錨定工作流

原理近似 RAG（先檢索相關段落、再據此生成），但這是方法類比：本頁只主張「來源錨定」工作流，不宣稱 Google 的內部實作就是 RAG。可遷移的步驟是：

1. **選來源**：一份 notebook 對一個研究問題；來源分級（原始數據、官方報告、二手整理），淘汰過期來源。
2. **限定提問**：問題點名來源、縮小範圍，要求回答附引用。
3. **逐條核對**：點開引用，確認該段落真的支持那句主張；引用只證明出處在哪，不證明主張正確。
4. **才寫入**：核對通過的結論才進報告，並登記來源與查核日期。

失敗模式要先知道：來源本身錯誤時，錨定只會忠實重述錯誤；檢索可能漏掉關鍵段落或抓到過期版本；綜合多份來源時可能把不同年份、不同定義的數字混在一起。警語一句話：**有引用只代表可回溯，不代表正確**；數字與專有名詞永遠回原文核對。

## 附錄：顧問知識

ChatGPT 顧問把流程拆成三個可稽核環節——檢索（抓到哪些段落）、引用（每句主張對應哪段）、綜合（跨來源如何合併）——任何一環出錯，結論就不可靠；核對時應逐環檢查，而非只看最終答案是否流暢。

Gemini 顧問補上單頁摘要的替代路徑：即時讀一頁用瀏覽器內建 AI 摘要（如 Gemini in Chrome，可摘要當前分頁、跨分頁比較；截至 2026-12-16，[官方說明](https://support.google.com/gemini/answer/17117411?hl=en)標示仍在逐步推出、非所有使用者都可用，台灣列在 18 歲以上支援地區清單中，實際可用性以帳號與地區為準），跨多份文件比對才進 Gemini Notebook；自訂 prompt 範本（要點、字數上限、翻譯、簡化）以 Markdown 保存，不綁單一工具。舊式第三方摘要擴充若長期未更新又要求交出登入態或 API Key，隱私成本高於便利，應改用內建功能——這是工具評估的通用判準：看最後更新日期、權限揭露、是否有官方替代。

## 出處與回訪

- 改名公告：Google 官方部落格（2026-07-16），見 frontmatter sources。
- 來源類型、單源上限與 Web URL 擷取範圍：[Gemini Notebook Help 官方頁](https://support.google.com/gemininotebook/answer/16215270)（查證 2026-12-16）；方案上限：[官方個人方案頁](https://support.google.com/gemininotebook/answer/16213268)（官方標示可能變動，查證 2026-12-16）。
- Evernote 路徑：XDA 公開實作（2025-08-03）與官方清單對照。
- 回訪（2027-03-16 前）：產品名與入口、來源上限、方案分級、Evernote 是否新增直接匯入；方法段不需隨產品改版重寫。
