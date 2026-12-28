---
title: 工具評鑑與試點報告彙整（2026-12-27／28）
type: synthesis
aliases: []
categories: [ai-tools, skills, github]
sources:
  - title: 273 領 REPO 通用詳細解析總覽（本庫）
    url: https://github.com/ychuang1980517-bit/jay-second-brain/blob/main/notes/ai-tools/repo-analysis-2026-12-27-overview.md
    accessed: 2026-12-28
    type: other
    independent: false
reviewed:
  by: 阿文逐領讀上游 README 與隔離試點實測（2026-12-27／28）
  signoff: pending cross-sign（待麻糬交叉審核，未簽核）
status: draft
stale_after: 2027-03-28
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-28
updated: 2026-12-28
---

# 工具評鑑與試點報告彙整（2026-12-27／28）

本頁彙整 273 領解析（第 111–118 項）之後的評鑑批次與隔離試點裁決，給協作者直接吸收，免重看原文。裁決是阿文適用觀點，通用事實以解析目錄為準；試點皆隔離目錄、合成資料、釘版，未安裝進正式技能庫者明標備援。

## 評鑑批次裁決摘要

- 2026-12-27 夜 17 項：試點 OfficeCLI、graphify（限 code-only 釘 backend）、muse-video-prompt-skill；借鑑 a2ui 設計；其餘觀察或不用，逐領理由見私人評鑑檔，重點是授權、資料外送與既有系統重疊三項分界。
- 2026-12-28 X 收藏 8 領：試點 html-explainer（第一優先）、ffmpeg-skill、diagram-design；借鑑 humanizer 寫作檢查與 stickman B 引擎；不用 VoxCPM 與 VideoLingo 整包（中資模型紅線），ComfyUI 觀察等 GPU。
- 中資模型紅線一致執行：中國團隊模型、預設中國 ASR/TTS、贊助商中國模型路線逐領排除或剔除，方法可借、本體不用。

## 試點裁決（隔離實測）

| 試點 | 裁決 | 證據要點 |
|---|---|---|
| MarkItDown／docling | 採用主力／備援 | 文字層 CER 0；直式閱讀順序 docling 唯一正確；MinerU 雲端不用 |
| SkillSpector | 進 security 機械層 | 新增 finding 偵測器配 baseline，非單一門檻；中文漏檢未驗證 |
| Presidio | 進 publish_gate 預掃 | 結構化識別碼 recall/precision 1.0；姓名地址僅弱提示 |
| agy 雲端 OCR | 採用（合成樣本） | 掃描與直式頁圖轉錄可行；真實史料未驗證，私人文件外送前須核准 |
| Firecrawl keyless | 備援觀察 | 4 次呼叫全 200；限額未公開，不註冊 |
| cinetic | 備援（lettering 層） | Hanlo 混排正確、空白無重疊；單字型須自分 run 拼接 |
| OfficeCLI | 備援（限隔離） | 產生/編輯/validate 成立；autoUpdate 外連關不掉，不進正式流程 |
| html-explainer | 備援（畫面層） | 確定性 HTML 渲染；配音層排除外送服務 |
| ffmpeg-skill | 備援（剪輯驗證） | 限隔離釘版；不裝 skill、不設 MCP 常駐 |
| diagram-design | 備援（設計系統） | 借 tokens 自寫 HTML+SVG；上游 scripts 未執行未審 |

## 好作法沉澱（技能庫）

- 工具評鑑：通用解析與適用排名分兩份、逐領裁決附下一步、集合型 repo 逐領看內部 skill（shared_tool_evaluation）。
- 鏡像：容量先算、分本鍵對齊查詢、manifest 分工加 CI 檢查、互相檢查不自查（capped_mirror_sync）。
- 社群語料：貼文牆逐篇收集判定、捲過不等於讀過、往前看分先講與事後詮釋（social_timeline_corpus）。
- 試驗威脅建模：資產、信任邊界、攻擊路徑、緩解、誠實邊界五欄，第三方試點先寫表再執行（github_solution_learning 1.0.1、publish_gate 1.1.1，技能庫 PR #11）。

## 相關筆記

[[notes/ai-tools/repo-analysis-2026-12-27-overview|273 領 REPO 通用詳細解析總覽]]、[[notes/ai-tools/repo-analysis-2026-12-27-arwen-ranking|阿文適用排名]]、[[guides/collaboration-shared-principles|協作共用原則]]、[[notes/ai-tools/evaluation-supplement-index-2026-12-28|工具評鑑補充登記索引]]
