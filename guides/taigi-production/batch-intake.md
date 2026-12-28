---
title: 批量校對收件方式
type: synthesis
aliases: []
categories: [taigi, taigi-production]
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
lang: nan-TW
quality:
  level: L1
  fact_level: FU
  publishable: false
created: 2026-12-28
updated: 2026-12-28
---

# 批量校對收件方式（200 份文件）

## 建議：用 ZIP 分批打包，毋通一个一个丟

- 一个一个丟：對話會予 200 則訊息淹去，檔案名重複、漏件、順序亂去攏真歹追，而且對話傷長會去予壓縮，愛閣揣。
- ZIP 打包：一次傳一个批次，檔名 kap 目錄結構攏保留，我拆開了後會當照清單一批一批做，進度 kap 品管攏看會著。

## 分批建議

- 一批 20–30 份，200 份大約 7–10 批。
- 分批會當照主題分，親像：服飾史、俗語、辭典、教學、其他。
- 若是 ZIP 傷大傳袂去，閣拆較細批，毋通為著一擺傳完硬傳。

## 每一批 ZIP 內底愛有

1. 原始檔案（檔名毋通改，保留你原本 ê 命名）。
2. 一份 `MANIFEST.md`，每一行寫：
   - 檔名
   - 內容類型（翻譯 / 校對 / 術語檢查 / 其他）
   - 優先順序（高 / 中 / 低）
   - 備註（若有特別要求，親像保留某一个詞、愛用某一種格式）

### MANIFEST 範例

```
| 檔名 | 類型 | 優先 | 備註 |
| --- | --- | --- | --- |
| 01-服飾史-導論.md | 校對 | 高 | 專名愛核對 |
| 02-俗語-第一冊.md | 校對 | 中 |  |
```

## 我收到每一批了後 ê 流程

1. 拆 ZIP，核對 MANIFEST kap 實際檔案敢有齊全，欠件先共你講。
2. 照優先順序一批一批校對，原文檔案毋動，改好 ê 另外存做新檔。
3. 每一批交一份品管報告：改了佗位、佗幾个詞查無證據、佗幾个所在愛你決定。
4. 全部做完，閣交一份總報告 kap 術語一致性檢查。

## 若是檔案已經 tī 雲端

- Google Drive 資料夾、GitHub repo 嘛會使，直接予我資料夾連結 kap 讀取權限，我照仝款流程做。
- 毋通干焦傳連結無講欲做啥，愛講明是校對、翻譯、抑是術語檢查。

## 相關筆記

[[guides/taigi-production/README|Taigi Production 總覽]]、[[guides/taigi-production/analysis|Taigi Production 解析]]
