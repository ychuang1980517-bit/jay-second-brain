---
title: Taigi Production 台語文專業產品
type: guide
aliases: []
categories: [taigi, taigi-production]
sources:
  - title: ChhoeTaigi 台語辭典（ka-choa̍h 查證入口）
    url: https://chhoe.taigi.info/s?s=su&f=e&lmjf=pu&lmj=ka-choa̍h
    accessed: 2026-12-13
    type: other
    independent: true
  - title: ChhoeTaigi 台語辭典（ka-choa̍h 漢字查證入口）
    url: https://chhoe.taigi.info/s?s=kianpun&f=c&v=ka-choa̍h
    accessed: 2026-12-13
    type: other
    independent: false
  - title: 教育部《臺灣台語常用詞辭典》（ka-choa̍h 查證入口）
    url: https://sutian.moe.edu.tw/zh-hant/tshiau/?lui=tai_ku&tsha=ka-choa̍h
    accessed: 2026-12-13
    type: other
    independent: true
status: draft
lang: zh-TW
quality:
  level: L1
  fact_level: FU
  publishable: false
created: 2026-12-10
reviewed:
  by: Muse（阿文，2026-12-17 口徑統一補強；維護者人工簽核待補）
  at: 2026-12-17
updated: 2026-12-17
---

# Taigi Production 台語文專業產品

> ⚠️ 待簽核：本篇未經維護者人工簽核，`quality.level: L1`、`publishable: false`、`status: draft`；簽核前不作定版或公開宣稱，內容以查證日期與附錄等級為準。

這是 Taigi Production 的規則、解析與校對報告，2026-12-10 推入第二大腦。
目標：產出忠實、自然、可直接使用的台語文（Hanlo，漢字為主），讓其他 AI 也能照同一套規則輸出台語文。

## 輸出規則摘要

- **輸出用台語文 Hanlo，漢字為主**；功能詞、助詞、語法標記用 POJ 白話字，**不用台羅**。
- **只做 Eng → Taigi**，不直接做 Mandarin → Taigi。華文直轉容易帶華語思維，產生華式台語文。
- 華文原文：簡單的先在內部轉英文意思再翻台語，並加註是華文來源；較難的先用 Claude、ChatGPT、Gemini 翻英文，Muse 再統整萃取後翻台語。
- 優先順序：意思 → 語用適切 → 自然台語表達 → 文法 → 術語證據 → 正字法 → 格式。
- 術語以詞彙庫 `02_CANONICAL_TERMS` 為準（原紀錄 62 筆全 Approved，as-of 2026-12-13）。**限制明標：詞彙庫與語料不在本 repo**（本地檔案），repo 內只有方法文件；沒有詞彙庫的讀者無法完整重現查證流程，須改走 ChhoeTaigi 與教育部辭典公開查證，結果可能與詞彙庫定版有出入。
- 查證優先本地詞彙庫，再走 ChhoeTaigi → 教育部《臺灣台語常用詞辭典》。不編造漢字、不憑聲音猜漢字。
- 蟑螂的正確台語是虼蚻 `ka-choa̍h`，不可直讀華文音。

## 檔案清單

| 檔案 | 說明 |
| --- | --- |
| `Taigi_Production_Specification_v2.0.0_Stable.md` | 產品規範 v2.0.0 Stable，11 章 48 條，最高權威 |
| `Taigi_Production_Runtime_instructions.md` | 執行期指令 10 節 |


## 主文：三件套怎麼用（口徑統一，2026-12-17）

三份文件口徑一致，**只做 Eng → Taigi**：輸入是英文（或已轉成英文意思的材料），輸出是漢字為主的台語文 Hanlo（POJ 輔助、不用台羅）。不直接做 Mandarin → Taigi，因為華文直轉容易把華語語序與搭配帶進台語，產生華式台語文。華文原文的處理分工：簡單的在內部先轉英文意思再翻台語並加註華文來源；較難的先由其他 AI 翻成英文，統整萃取後再走 Eng → Taigi。其他語言材料同理，先取得英文意思再進入本流程，不在三件套內另開直譯路徑。

| 檔案 | 角色 | 何時讀 |
|---|---|---|
| 本頁 README | 入口與口徑總覽 | 先讀，確認範圍與限制 |
| `Taigi_Production_Specification_v2.0.0_Stable.md` | 最高權威規範（11 章） | 規則衝突時以它為準 |
| `Taigi_Production_Runtime_instructions.md` | 執行期指令（10 節） | 實際生產時照它跑流程 |

生產流程摘要：先定命題與語用（誰對誰說、極性、情態、語域），再查高風險詞（名詞、術語、專名、不確定漢字），比較候選後用自然台語文法重構整段，最後做靜默放行檢查（意思、術語一致、Hanlo／POJ 拼寫、華語干擾清除）。優先順序固定：意思 → 語用適切 → 自然台語表達 → 文法 → 術語證據 → 正字法 → 格式。不編造漢字、不憑聲音猜漢字；查無可靠漢字時用可辯護的 POJ 或描述性說法。

原創轉換（口徑對照表）：

| 議題 | 統一口徑 | 證據／狀態 |
|---|---|---|
| 翻譯方向 | 只做 Eng → Taigi | 三件套 2026-12-17 對齊；Spec 舊 Scope 含 Mandarin 已修正 |
| 輸出書寫 | Hanlo 漢字為主、POJ 輔助、不用台羅 | 三件套一致 |
| 詞彙查證順序 | 本地詞彙庫 → ChhoeTaigi → 教育部辭典 | 詞彙庫不在 repo，見上方限制 |
| `tio̍h-ài` 寫法 | **未定案（FU）**：暫保留 POJ 寫法入規則清單，不宣稱為定版 | 待維護者拍板 POJ 或漢字，見附錄 |
| 蟑螂 | 虼蚻 `ka-choa̍h`，不可直讀華文音 | ChhoeTaigi 與教育部辭典查證入口見 sources |

查證紀律補充：高風險詞先查本地詞彙庫的核准術語，再以 ChhoeTaigi 與教育部辭典交叉確認漢字與 POJ；兩邊不一致時不自動調和，記錄矛盾並選證據較強、語境較合者，必要時標未裁決。專名、品牌、技術符號保留原文或用已定版台語形式，不為顯示漢字量硬造字。放行前逐項檢查：意思與情態保留、術語一致、文法自然、Hanlo／POJ 拼寫一致、無華語語序殘留。

## 出處與回訪

- ChhoeTaigi：https://chhoe.taigi.info/s?s=su&f=e&lmjf=pu&lmj=ka-choa̍h
- 教育部《臺灣台語常用詞辭典》：https://sutian.moe.edu.tw/zh-hant/tshiau/?lui=tai_ku&tsha=ka-choa̍h

## 附錄：查證紀錄與未裁決（事實等級低於主文）

### claim 對帳（主文關鍵主張）

| claim | 來源編號 | 事實等級 |
|---|---|---|
| 只做 Eng → Taigi、不直接做 Mandarin → Taigi（本專案規範，非外部事實） | 三件套內部規範（無外部來源） | F3（規範主張，待人工簽核） |
| 蟑螂台語為虼蚻 ka-choa̍h | S1、S3（S2 與 S1 同機構，independent: false） | F2 |
| 詞彙查證順序：本地詞彙庫 → ChhoeTaigi → 教育部辭典 | S1、S3 為公開查證入口；本地詞彙庫不在 repo | F3（不可完整重現） |
| tio̍h-ài 用 POJ 或漢字 | 無定案來源 | FU（未定案） |
| Hanlo 漢字為主、POJ 輔助、不用台羅（書寫規範） | 三件套內部規範 | F3（規範主張） |

- 2026-12-17 口徑檢討：舊版三件套方向口徑矛盾（README／Runtime 只做 Eng → Taigi，Spec Scope 含 Mandarin 與 other-language），Runtime 殘留私人助理指令句、核心詞彙庫與語料不在 repo 使方法不可完整重用、`tio̍h-ài` 未定案已寫入規則。本批逐項修正或明標限制。
- 未裁決（FU）：①`tio̍h-ài` 用 POJ 或漢字，待維護者拍板，拍板前三件套一律標未定案；②詞彙庫是否公開或提供公開子集，未定，定案前本方法對外部讀者是「方法可讀、詞彙不可驗」；③維護者人工簽核待補。

## 相關

- [[guides/taigi-production/Taigi_Production_Specification_v2.0.0_Stable]]

- [[guides/taigi-production/Taigi_Production_Runtime_instructions]]
- [[guides/taigi-production/taigi-dictionary-l0-registry|台語辭典資料集 L0 登記]]

相關回收頁：[[guides/taigi-production/analysis|Taigi Production 解析]]、[[guides/taigi-production/batch-intake|批量校對收件]]、[[guides/taigi-production/verification-3-pending|三份證據核對]]、[[guides/taigi-production/dress-paper-taigi|服飾論文台語文]]、[[guides/taigi-production/dress-paper-terms-verification|服飾詞彙查證]]
