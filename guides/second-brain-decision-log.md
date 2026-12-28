---
title: 第二大腦決策日誌（架構定案紀錄）
type: synthesis
aliases: []
categories: [second-brain-method, guides]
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

# 決策日誌（log.md）

只記重大決策，低頻人工寫。操作紀錄見 `logs/YYYY-MM.md`，正式結構與版本變更見 `CHANGELOG.md`。只追加不改舊筆；寫錯追加更正並連回原筆。

## [2026-12-12] decision | 長久架構定案（v1.5.0）

- 純 Markdown + git 為唯一知識真相；Notion 為索引鏡像、NotebookLM 為查詢鏡像，同步單向 GitHub → 鏡像，不反向回寫。
- 資料夾不搬（guides/、notes/ 兩層 PARA 保留），知識類型 type 放 frontmatter；加 aliases（只收有來源書寫變體）；舊頁現在分批補 frontmatter/wikilinks（價值優先＋lint），不等九月。
- frontmatter 規範見 SCHEMA.md：reviewed 非布林、stale_after 只給快變事實、lang 用 BCP 47、不加 confidence。
- 內容授權 CC BY-SA 4.0（第三方引用內容依其原授權，見 LICENSE）。
- 12 份主筆記寫入 33 條 wikilinks（gbrain 圖譜實測 33 條全數擷取）。
- 依據：長久架構研究（29+1 專案分級）與 AI 團隊 Consult 諮詢，YEN 2026-12-12 拍板。

## [2026-12-13] decision | 兩個 Muse 合作規則

- fork 方負責台灣歷史文化藝術與主臉書挖掘，自己寫、開 PR，上游審格式與來源；上游領域材料由 fork 方送進 inbox/links-from-fork.md 佇列，上游整理寫入。
- 公開邊界：主臉書先盤點標公開範圍，等 YEN 核准才寫入；朋友限定、私人與第三人內容不進公開 repo。
- 完整情境規則見 README「兩個 Muse 合作情境全盤規則」。

## 相關筆記

[[guides/collaboration-shared-principles|協作共用原則]]、[[guides/github-quest-levels|GitHub 闖關任務地圖]]
