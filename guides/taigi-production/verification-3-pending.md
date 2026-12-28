---
title: 三份證據核對佮三筆待確認決議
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

# 三份證據核對佮三筆待確認決議

日期：2026-12-09
檔案收著時間：22:34
結論：三份攏收著，51 筆攏核對過，三筆待確認攏有解，建議攏改做 Approved。

---

## 1. 收著ê檔案

| 檔案 | 大細 | 行數 | 備註 |
|---|---|---|---|
| `enhanced-taigi-translator-hanlo.md` | 24 KB | 512 行 | 內底有 Hanlo 用詞偏好表、§2.5、§2.8、§3 強制規則 |
| `prompt_2026-2-26.md` | 1.2 KB | 18 行 | 干焦 9 筆對照表，是一份提示片段，毋是完整規格 |
| `Taigi_Hanji-to-POJ_Converter_2026_3_12.md` | 16 KB | 280 行 | 漢字轉 POJ ê轉換器，輸出是純 POJ＋英文，毋是 Hanlo 翻譯 |

**檔名注意**：詞彙庫 `02_CANONICAL_TERMS` 寫ê是「補充prompt_2026-2-26.md」，實際收著ê檔名是「prompt_2026-2-26.md」，無「補充」二字。內容對會起來，是仝一份，建議 kā詞彙庫ê證據欄改做實際檔名，免得後擺揣無。

---

## 2. 51 筆核對結果

| 來源檔案 | 筆數 | 核對結果 |
|---|---|---|
| `enhanced-taigi-translator-hanlo.md` | 43 筆 | 攏揣有原文，TECH-009、FUNC-001～012、CONV-001～024、NATIVE-001～005、REG-002 交叉引用，結論佮詞彙庫一致 |
| `prompt_2026-2-26.md` | 9 筆 | REG-001～009，9 筆一字無差，攏對會起來 |
| `Taigi_Hanji-to-POJ_Converter_2026_3_12.md` | 1 筆 | CONV-008 交叉引用，§2.3 寫「是按怎／sī-án-chóaⁿ」，佮 §3 一致 |

無一筆是詞彙庫寫了、原文無--ê。51 筆ê「結論」攏站會在，缺ê干焦是原文檔，這馬已經補起來。

---

## 3. 三筆待確認決議

### 3.1 FUNC-002：and → `kap`，POJ-only，建議 Approved

**原文ê衝突是真--ê，毋是我看毋著：**

- 偏好表寫：and 用 `kap`，毋通寫漢字「佮」。
- §3 強制表寫：和／與／跟 →「佮／kap」，兩个攏列出來。
- 轉換器 §2.1 寫：and ê漢字是「佮」，POJ 是 `kap`。
- 補充提示寫：and／with 用 `kap`，毋通寫 `kah`／`hām`。

**辭典獨立證據：**

- kautian 有詞目「佮／kap」，解說 With／Together，例句「相佮／saⁿ-kap」。所以「佮」是真正有ê漢字，毋是亂寫--ê。
- ChhoeTaigi 大辭典 `kap` 這个音有真濟無仝意思ê漢字：與、合、鴿。同音字傷濟，這就是愛用 POJ ê理由之一。

**建議：照詞彙庫目前ê決議行，一律寫 POJ `kap`，狀態改做 Approved。**

理由有三：第一，Spec §7.1 講功能詞用 POJ，`kap` 是連接詞，佮 `ê`、`tī`、`teh`、`hō͘`、`kā`、`ùi`、`kàu` 仝款，攏著用 POJ，才會一致。第二，§3 表ê「佮／kap」是漢字加 POJ ê對照，毋是講兩種輸出攏會使；偏好表才是講輸出格式，伊講了真清楚。第三，`kap` 同音字傷濟，用 POJ 較袂誤解。

### 3.2 CONV-008：why → `是按怎`／`sī-án-chóaⁿ`，建議 Approved

**原文ê衝突也是真--ê：**

- 偏好表寫：why 用混寫「是 án-chóaⁿ」，毋通寫純漢字「是按怎」。
- §3 強制表寫：為什麼 →「是按怎」。
- 轉換器 §2.3 寫：why ê漢字是「是按怎」，POJ 是 `sī-án-chóaⁿ`。
- 另外，enhanced §4 ê例嘛用混寫「是 án-chóaⁿ」，佮偏好表仝邊。

**辭典獨立證據是關鍵：**

- kautian 有詞目「是按怎／sī-án-chóaⁿ」，解說 Why／How come，例句「你是按怎無來？／Lí sī-án-chóaⁿ bô lâi？」。這是 Tier 1 辭典ê直接證據。
- ChhoeTaigi 大辭典無「sī-án-chóaⁿ」這个詞目，m̄-koh kautian 有就夠。

**建議：照詞彙庫目前ê決議行，用 `是按怎`，狀態改做 Approved。**

理由有三：第一，§3 是強制規則，檔頭寫「MUST OBEY — NO EXCEPTIONS」，效力比偏好表較懸。第二，轉換器是另外一份獨立文件，伊嘛支持 `是按怎`，兩份對一份，偏好表是少數。第三，CONV-009 講 how 用漢字「按怎」，why 用「是按怎」才會對齊；若寫混寫「是 án-chóaⁿ」，「按怎」這个詞佇仝一套系統內底一下用漢字、一下用 POJ，家己打家己。

**愛補一筆**：enhanced §4 ê例「是 án-chóaⁿ伊無學著？」著改做「是按怎伊無學著？」，無以後閣會有人照例寫毋著。

### 3.3 CONV-016：need／want → POJ `ài`，毋寫漢字「愛」，建議 Approved

**原文無衝突，兩邊講仝款：**

- 偏好表寫：need／want 用 POJ `ài`，毋通寫漢字「愛」。
- §3 強制表寫：需要 → `ài`。
- §2.5 寫：需要 → `ài`。
- 轉換器 §2.3 寫：need／want ê漢字是「愛」，POJ 是 `ài`。這是漢字轉 POJ ê對照表，毋是講輸出著寫漢字。

**辭典獨立證據：**

- ChhoeTaigi 大辭典 `ài` 這个音，對應ê漢字有「愛」佮「隘」。「愛」ê解說是 (2) 欲、合意、意愛，(3) 容易。
- kautian 「愛／ài」ê解說是 Love／Like，例句「我真愛𨑨迌／Góa chin ài chhit-thô」，「愛情／ài-chêng」，「愛心／ài-sim」。辭典內底「愛」ê主要意思是「愛、佮意」，毋是情態動詞「需要」。

**建議：照詞彙庫目前ê決議行，情態動詞一律寫 POJ `ài`，狀態改做 Approved。**

理由有三：第一，`ài` 做「需要」ê時陣是功能詞，照 Spec §7.1 著用 POJ，佮 `beh`、`ē-sái`、`ē-tàng` 仝款。第二，寫漢字「愛」，讀者較會先讀做「愛情、佮意」，用 POJ 較袂誤解。第三，轉換器ê表干焦證明「愛」讀做 `ài`，無證明輸出著寫漢字，兩个無衝突。

---

## 4. 這三份較早期，我ê建議

這三份是 2026 年 2 月、3 月ê舊檔案，Spec v2.0.0 是後來ê定本。舊檔案佮新 Spec 有衝突ê所在，攏著以 Spec v2.0.0 為準。以下是我對舊檔案ê建議：

### 4.1 輸出格式：舊檔案已經過時

- enhanced §1 講輸出是「台語加英文對照，台語佇頂懸、英文佇下跤」，閣講「NO Chinese／Mandarin output allowed」。Spec §0.3、§9.3 講預設干焦出 Taigi Hanlo，無英文對照。**建議：以後生產照 Spec 行，舊檔案ê對照格式無閣用。**
- enhanced §1 閣講「Do not perform any other translation directions（例如 Mandarin → Taigi）」。**這句毋通作廢，我頭前建議毋著，2026-12-09 22:54 已經更正。**理由是你講--ê：華文轉台語定定會紮華語ê想法佮思維慣性，致使華式台語文出現。流程是按呢：華文原文先佇前段 AI 網頁版翻做英文，閣提英文來遮，我干焦處理 Eng → Taigi。仝款，若是我上原始ê輸出是英文，就直接行 Eng → Taigi，毋通先轉華文閣翻做台語，免得予華語思維牽走。這條是這个副聊天室ê行路規則，Spec 本身ê範圍較闊，毋過遮干焦行 Eng → Taigi。

### 4.2 §3 強制表ê讀法：著統一講清楚

- §3 表內底ê「佮／kap」、「佇／tī」這種寫法，是漢字加 POJ ê對照，毋是兩種輸出攏會使。這个讀法若無寫清楚，FUNC-002 這款衝突閣會出現。**建議：佇詞彙庫抑是 Spec 備註加一句，講 §3 表是對照表，輸出格式以偏好表為準。**

### 4.3 舊檔案內底ê錯誤佮自相矛盾

| 所在 | 問題 | 建議 |
|---|---|---|
| enhanced §2.5 | 「應該、必需」ê台語替代寫「eng-kai、to̍h-ài、tio̍h-ài」，kā `eng-kai` 嘛列做替代，佮 CONV-011「毋通寫應該」衝突 | kā `eng-kai` 對替代欄提掉，干焦留 `tio̍h-ài` |
| enhanced §2.8 | 「因為 OK，but prefer 按呢講 for 'so'」，「按呢講」毋是因果連接詞，講了無清楚 | 改做「因為」會使，毋過表因果ê時陣較愛用 `só͘-tì` |
| enhanced §2.8 | 「了解 OK」，佮 NATIVE-005「較愛用知影」衝突 | 改做「了解會使，毋過較愛用知影」 |
| enhanced §4 | 例句用漢字「因為…所以」，佮 §3「所以 → 所致」衝突 | 例句改做「因為…所致」 |
| enhanced §6 | 檢查表寫「Negation uses 毋／無／袂」，用漢字「毋」，佮偏好表 `m̄` 用 POJ 衝突 | 改做 `m̄`／`bô`／`bē` |
| enhanced §4 | 問句例「是 án-chóaⁿ伊無學著？」 | 照 3.2 決議改做「是按怎伊無學著？」 |

### 4.4 轉換器ê定位：伊是另外一種產品

- 轉換器ê輸出是純 POJ 加英文，伊ê任務是漢字轉 POJ，毋是 Hanlo 翻譯。伊ê表是「輸入漢字 → 輸出 POJ」ê對照，毋通直接提來做 Hanlo 輸出ê根據。**建議：轉換器干焦用來確認漢字ê讀音，Hanlo 寫法猶原照 Spec §7 佮詞彙庫行。**
- 轉換器 §2.3 ê「愛 → ài」仝款是對照表，毋是講輸出著寫「愛」，這點佇 3.3 已經講過。

### 4.5 詞彙庫證據欄著修ê所在

- REG-001～009 ê證據欄寫「補充prompt_2026-2-26.md」，實際檔名是「prompt_2026-2-26.md」，著改做實際檔名。
- 三筆待確認ê狀態欄，照頂懸決議改做 Approved，證據欄補一句決議理由，免得後擺閣有人翻出來問仝款問題。

---

## 5. 下一步

**已經改好（2026-12-09 22:44，你同意以後隨改入去）：**

1. 詞彙庫 `02_CANONICAL_TERMS` ê三筆狀態攏改做 Approved，證據欄有加決議理由：FUNC-002、CONV-008、CONV-016。
2. REG-001～009 ê證據欄檔名攏改做實際檔名 `prompt_2026-2-26.md`，9 筆攏改好。
3. 改了閣驗過一遍：62 筆攏是 Approved，Needs Confirmation 剩 0 筆，「補充prompt」剩 0 筆，13 張表攏在，行數攏無變。改進前ê原本有備份佇 `backup/Taigi_Lexical_Database_muse_0_qiwq_2026-12-09_before-pending-fix.xlsx`。
4. 舊檔案 §4.3 表內底ê例，建議另外開一份修訂記錄，毋通直接改舊檔案，舊檔案留做歷史。
5. 這馬術語表無待確認ê筆數，會使直接開始試產。

## 相關筆記

[[guides/taigi-production/README|Taigi Production 總覽]]、[[guides/taigi-production/analysis|Taigi Production 解析]]
