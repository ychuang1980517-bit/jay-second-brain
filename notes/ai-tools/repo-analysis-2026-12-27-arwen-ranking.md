---
title: 阿文適用排名：273 領 REPO（主觀觀點，2026-12-27）
type: synthesis
aliases: []
categories: [ai-tools, skills, github]
sources:
  - title: qwzx8888-create 星標清單（公開）
    url: https://github.com/qwzx8888-create?tab=stars
    accessed: 2026-12-27
    type: other
    independent: false
  - title: ychu-git repo 與星標清單（公開）
    url: https://github.com/ychu-git?tab=repositories
    accessed: 2026-12-27
    type: other
    independent: false
reviewed:
  by: 阿文逐領開上游 README 查核（2026-12-27，272/273 領成功）
  signoff: pending cross-sign（待麻糬交叉審核，未簽核）
status: draft
stale_after: 2027-03-27
lang: zh-TW
quality:
  level: L1
  fact_level: F3
  publishable: false
created: 2026-12-27
updated: 2026-12-27
---

# 阿文適用排名（主觀觀點，2026-12-27）

> **本文件是阿文的適用排名，不是通用事實。** 通用客觀解析見 `repo-analysis-2026-12-27-overview.md`（273 領逐領讀 README，麻糬可直接引用免重工）。阿文負責架構、Taigi、AI 工具與公開邊界；麻糬負責台灣歷史文化藝術挖掘，領域不同、見解可以不同——麻糬可參考本排名，也可依自己領域需求自行選擇，選擇不同不需對齊阿文。YEN 2026-12-27 定此拆分。
>
> 排名依據：2026-12-27 大規模研究分級，並以機械層試點實測更新（試點結論優先於原分級；試點報告在私人工作區）。未列入本文件的 repo 預設為收藏觀察或可封存建議；未實際 unstar／刪 fork／安裝任何東西。

## 一句話結論（阿文觀點）

收藏已經夠大，缺的是三件機械層：文件攝入、機械稽核、always-on 外圍架構（檔案型 event inbox＋待決定佇列）。其餘大多與既有系統重疊、只借概念或繼續收藏。

## 第一梯隊：補機械層（試點已實測，等 YEN 拍板整合）

| 排名 | 項目 | 阿文裁決 | 證據 |
|---|---|---|---|
| 1 | microsoft/markitdown 0.1.10 | 採用（攝入主力） | pilot-1：橫式 PDF／DOCX CER 0、表格與標題保留、275M、1–4 秒 |
| 2 | docling-project/docling 2.159.2 native | 採用（直式備援） | pilot-1：唯一直式閱讀順序正確 CER 0；表格攤平、venv 1.9G、需併欄後處理。原報告「docling 主力」經試點修正為備援 |
| 3 | NVIDIA/SkillSpector 2.14.0 | 採用（security 機械層） | pilot-2：--no-llm 離線掃 37 領抓到真問題（pycache 已清）；35 誤報、中文漏檢未驗證，只當 baseline 新增 finding 偵測器 |
| 4 | data-privacy-stack/presidio | 採用（publish_gate 預掃） | pilot-3：身分證／統編／手機／信用卡結構化全滿分；中文姓名 recall 0.5 只當人工複查提示，不改變四項放行 |
| 5 | Chisiki1/muse-agent-operations-kit | 採用候選（借機制） | batch-A：機械閘門＋機制退役流程併入既有 skill 稽核，不整包搬 |
| 6 | pandoc | 採用候選（輸出標準件） | batch-D：Markdown→EPUB／HTML／簡報長青管線，與攝入分工 |
| 7 | 台語辭典群 | 採用候選（只做 L0 登記） | batch-D：逐資料集授權分流（BY-SA/CC0 約 11.7 萬條可公開；NC-SA 與教育部 ND 只登記私人引用），不整包匯入 |

掃描 OCR 是真缺口：三方皆未在本機驗證成功（模型下載卡 HuggingFace 匿名限流），建議另案，不宣稱已補齊。

## 第二梯隊：試點（隔離實測後再決）

GoogleCloudPlatform/knowledge-compiler（Markdown 同構副本對照）、Thysrael/Horizon（event inbox 零件，限免登入來源）、Aenvo/MuseLink（派工本機 coding agent，須先過 security 稽核）、vercel-labs/skills＋google 官方 skills（lockfile 模型、單領挑選）、obsidianmd/obsidian-skills 挑領（defuddle／json-canvas／obsidian-markdown，headless 上雲排除）、codebase-memory-mcp（程式碼圖首選，CLI 團隊期）、rohitg00/agentmemory（跨 CLI 記憶，優先級上升）、KevinChu1110/driftnet、wheresryan22/anatomy（台語文教學互動圖最小試點）、LottieFiles/motion-design-skill、ManimCommunity/manim、nextlevelbuilder/ui-ux-pro-max-skill。

MinerU 經 pilot-1 實測降為**雲端不用**（4.x 常駐 server＋文件庫架構反向、模型未完成量測、Apache-2.0 附加條款），私人電腦再觀察——取代原報告第二梯隊試點定位。

## 借鑑概念（只取設計不裝）

obra/superpowers（拆單領方法論）、LuoJiangYong/muse-video-skill（只借分鏡結構）、taigi-teaching-agent、book-to-skill、agent-handoff-kit、Claude-Code-Game-Studios、graphiti 時序有效期、claude-mem 漸進揭露、LearnMuse curator／verifier、muse-active-learning「用滿五次升 skill」（已自建 github_solution_learning 學習迴圈）、壓縮層 context-mode vs rtk 二選一 A/B 勿疊裝。

## 明確不用（阿文裁決）

- 繞過核准／多帳號艦隊／反封鎖：homieyangg/muse-auto-approve、bytehola/muse-guardian、hekaixin66-sketch/muse-studio、antigravity-hub/Antigravity-Shield。
- 真相進 DB 作記憶本體：mem0ai/mem0（graphiti／claude-mem 亦只借概念）。
- 已被自有方法取代：github/github-mcp-server（gh 路線）、iv-org/invidious、Panniantong/Agent-Reach。
- 無授權且已被自有系統超越：karpathy-llm-wiki-vault、github-claw；Hao0321/Editkin（源碼停更轉專有）。
- Cloudflare Workers AI 只為 embedding（Google embeddinggemma-2）與備援；中資模型全排除（含 BAAI bge 系列），註冊待 YEN 核准。

## 三十項複核與收藏處置（摘要）

2026-12-12 三十項分級複核：採用 3／借鑑 11／試點 6／觀察 10／不用 0，試點下降主因自有機制取代試點目的，非上游變差（batch-D）。ychu 收藏處置：repo 深研候選 46／收藏觀察 97／可封存 24，星標深研 17／觀察 39／可封存 10（batch-F，僅建議未操作）。

## 建議下一步（等 YEN 拍板）

1. 照 pilot-0 裁決整合三線入正式流程（攝入技能、security 靜態掃描、publish_gate 預掃）。
2. Always-on P0 設計稿（event inbox＋待決定佇列）。
3. 台語辭典群 L0 登記。
4. Cloudflare embedding 通道註冊（連動 gbrain 去留）。
5. anatomy 媒體最小試點；掃描 OCR 缺口另案。

## 相關筆記

- [[notes/ai-tools/repo-analysis-2026-12-27-overview|273 領 REPO 通用詳細解析總覽（2026-12-27 快照）]]
