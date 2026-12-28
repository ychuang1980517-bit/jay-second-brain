---
title: 台語辭典資料集 L0 登記：公開四份與授權邊界
type: guide
aliases: []
categories: [taigi, taigi-production]
sources:
  - title: "ChhoeTaigi/ChhoeTaigiDatabase README 第 6、7 節（逐資料集授權說明，repo 已 archived 凍結於 2021-08-08）"
    url: "https://github.com/ChhoeTaigi/ChhoeTaigiDatabase"
    accessed: 2026-12-27
    type: other
    independent: true
    public_scope: public
  - title: "教育部《臺灣台語常用詞辭典》版權聲明頁（CC BY-ND 3.0 臺灣）"
    url: "https://sutian.moe.edu.tw/zh-hant/piantsip/pankhuan-singbing/"
    accessed: 2026-12-27
    type: other
    independent: true
    public_scope: public
  - title: "i3thuan5/itaigi（現行網站程式 MIT，資料 CC0 以 ChhoeTaigi 登記版為準）"
    url: "https://github.com/i3thuan5/itaigi"
    accessed: 2026-12-27
    type: other
    independent: false
    public_scope: public
reviewed:
  by: 阿文編譯（2026-12-27 逐資料集開原文查證彙整；待協作者交叉查核與人工簽核）
  at: 2026-12-27
  signoff: pending
status: draft
stale_after: 2027-06-27
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-27
updated: 2026-12-27
---

# 台語辭典資料集 L0 登記：公開四份與授權邊界

本頁是台語辭典資料集的 L0 來源登記：只登記來源、授權與可用範圍，不匯入辭典內容。查證方式為逐資料集開原文（repo README、官方版權頁），不靠二手摘要；登記日期 2026-12-27。

核心結論：ChhoeTaigiDatabase 共 9 份 CSV（repo 已 archived 凍結於 2021-08-08），同一 repo 內三種授權並存，整包匯入必出事，必須逐資料集分流，每份資料集各自帶 license 欄位。逐份條數加總 328,727 條：公開可用 117,536 條（CC BY-SA 4.0 三份 98,490 條＋CC0 一份 19,046 條），私人引用 211,191 條（CC BY-NC-SA 3.0 TW 四份 186,583 條＋CC BY-ND 3.0 TW 一份 24,608 條）。README 統計表另列總共 353,511 條與「#10 其他索引資料：無公開」，與逐份加總差 24,784 條，差額歸屬未驗證（見附錄），不計入上述公開／私人分流。

## 一、公開四份逐領登記

| 資料集 | 來源 | license | 條數 | 署名要求 | 查證日期 |
|---|---|---|---|---|---|
| 台華線頂對照典（2002+） | [ChhoeTaigi/ChhoeTaigiDatabase](https://github.com/ChhoeTaigi/ChhoeTaigiDatabase) `ChhoeTaigi_TaihoaSoanntengTuichiautian.csv` | CC BY-SA 4.0 | 91,339 | 基礎資料鄭良偉教授、增修楊允言教授與義工；BY-SA 標示來源、相同方式分享 | 2026-12-27 |
| 台灣白話基礎語句（1956） | 同上 `ChhoeTaigi_TaioanPehoeKichhooGiku.csv` | CC BY-SA 4.0 | 5,429 | 原作者高積煥、陳邦鎮，數位化編修名單見 README | 2026-12-27 |
| 台灣植物名彙（1928） | 同上 `ChhoeTaigi_TaioanSitbutMialui.csv` | CC BY-SA 4.0 | 1,722 | 原作者佐佐木舜一，數位化編修名單見 README | 2026-12-27 |
| iTaigi 華台對照典（2016+） | 同上 `ChhoeTaigi_iTaigiHoataiTuichiautian.csv` | CC0 | 19,046 | 無強制署名（仍建議標來源）；現行網站程式 [i3thuan5/itaigi](https://github.com/i3thuan5/itaigi) 為 MIT，資料以 CC0 版為準 | 2026-12-27 |

證據：ChhoeTaigiDatabase README 第 6、7 節逐項授權說明（2026-12-27 讀原文）；repo archived、最後推送 2021-08-08、無單一 LICENSE 檔，授權以逐資料集說明為準。

## 二、授權邊界（私人引用，不入公開內容）

以下五份只作私人引用：公開頁只做連結引用與自述整理，辭典內容不進公開 repo。

| 資料集 | license | 條數 | 邊界 |
|---|---|---|---|
| 台日大辭典台譯版（1932） | CC BY-NC-SA 3.0 TW | 69,513 | NC 與公開 CC BY-SA 不相容 |
| Maryknoll 台英辭典（1976） | CC BY-NC-SA 3.0 TW | 55,903 | 同上 |
| Embree 台英辭典（1973） | CC BY-NC-SA 3.0 TW | 36,800 | 同上 |
| 甘字典（1913 廈門音新字典） | CC BY-NC-SA 3.0 TW | 24,367 | 同上；1913 原著公有領域狀態未查證，不逕行主張 |
| 教育部《臺灣台語常用詞辭典》 | CC BY-ND 3.0 TW | 24,608（ChhoeTaigi 版；現行版條數已成長） | ND 禁止改作，刪欄位、翻譯、重編皆屬改作，公開散布衍生版不合授權；引用回官方站、標版本日期 |

教育部現行授權已查官方版權聲明頁確認：仍為 CC BY-ND 3.0 臺灣（文字、音檔），第二版 2023-06、2024-08 更名《臺灣台語常用詞辭典》。現行官方條數未經官方頁複核，不在此寫死。

三條邊界原則：

1. **code 授權不等於資料授權**：有 repo 的 LICENSE 檔為 MIT（程式／腳本），README 明示字典資料為 CC BY-NC-SA 3.0 TW；i3thuan5/itaigi 程式 MIT、資料 CC0。判斷一份資料能不能公開，看資料授權說明，不看 repo 的 LICENSE 檔。
2. **改作不改變授權**：刪欄位、加翻譯欄、轉羅馬字都屬改作。NC-SA 來源的衍生版仍受 NC-SA 拘束（非商業、相同方式分享），ND 來源的衍生版仍受禁止改作拘束；BY-SA 來源的改作仍 BY-SA，與公開 repo 相容。
3. **自有工作試算表逐分頁分流**：維護者自有辭典工作試算表多源自上述資料集（可公開分頁合計約 118,000 列，私人用分頁合計約 185,000 列）。整包不可公開，須逐分頁依上游授權分流：公開四份來源的分頁可公開（標示來源、BY-SA），NC-SA／ND 來源的分頁維持私人用。

## 三、後續 L1 整理流程建議

1. 第一批（公開）：台華線頂對照典、台灣白話基礎語句、台灣植物名彙、iTaigi CC0——本頁即 L0 登記；內容入庫走 L1 整理流程（標來源、署名、BY-SA 相同方式分享、抽查條目對上游原文），不整批搬運。
2. 自有工作試算表的可公開分頁與上游同源，入庫時以上游登記為授權依據，註明刪欄等改作。
3. NC-SA／ND 維持私人區，公開頁只寫自述整理＋連結；教育部辭典引用回官方站、標版本日期。
4. 更新追蹤：chhoe.taigi.info 與 iTaigi 現行資料版本、教育部辭典修訂，列入定期複核（建議半年）。chhoe.taigi.info 2026-12-27 查證網站存活，但頁面未顯示資料版本號，現行資料是否新於 2021 快照未驗證，引用時標擷取日期。

## 附錄：未驗證項

- README 統計總數 353,511 與九份逐份加總 328,727 差 24,784 條，是否即「#10 其他索引資料（無公開）」條數，未驗證。
- chhoe.taigi.info 現行資料版本與授權是否與 archived repo 一致。
- 教育部辭典現行官方條數（第三方稱 29,592，未經官方頁複核）。
- 甘字典 1913 原著公有領域狀態與自行數位化可行性。
- iTaigi 網站即時新增詞條的 CC0 涵蓋範圍。

## 相關

- [[guides/taigi-production/README|Taigi Production 指南入口]]
- [[guides/taigi-production/Taigi_Production_Specification_v2.0.0_Stable|Taigi Production Specification]]
- [[guides/taigi-production/Taigi_Production_Runtime_instructions|Taigi Production Runtime instructions]]
