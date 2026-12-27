---
title: REPO 詳細解析：Muse 生態與 Skills（後半 37 領）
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

# 通用詳細解析 02：Muse／Agent Skills 相關 repo（批次 B）

- 主題：AI agent skill、skill 工具鏈與相關平台的客觀解析，供不同領域協作者共用。
- 領數：37 領（assignments/2.tsv）。
- 快照日期：2026-12-27（stars、pushed_at、license、language 均為 TSV 快照值）。
- 深度標示：「README 已讀」表示已實際讀取上游 repo README 的定位、功能、安裝／介面與授權相關段落；「無 README／讀取失敗，僅 metadata」表示讀不到、僅以 TSV 資訊撰寫。本批 37 領 README 全數讀取成功（其中 1 領 README 僅一句話，內容有限，於該領註明）。
- 本文件只做客觀描述，不含採用與否、排名或分級判斷。README 中的數字（如技能數量、效能宣稱）為各專案自述，未經獨立驗證。

## kcchien/model-thinking
- 連結：https://github.com/kcchien/model-thinking（fork：https://github.com/ychu-git/model-thinking）
- 來源：ychu-fork｜深度：README 已讀
- 定位：以心智模型（mental models）輔助換角度思考問題的思考型 skill，繁體中文手冊、回答跟隨使用者語言。
- 主要功能：直接分析使用者情境、找出易漏選項與會改變決定的資訊；可指定單一 mental model 使用；可拿自身情境當學習材料；十大領域（決策、系統、統計、策略、心理、網路、演算法、風險、學習、經濟）參考文件，各條目區分正式模型、實證發現與啟發法並說明適用條件。
- 架構/技術：語言 HTML（TSV）；skill 型態（SKILL.md＋references），支援 Claude 網頁／Desktop 上傳 ZIP、ChatGPT Skills、Codex plugin 市集，以及 Claude Code／Codex CLI／Cursor 等以 Skills CLI（npx skills add）安裝；終端機安裝需 Node.js 與 Git。
- 授權：MIT；README 補充保留既有著作權聲明，連結文獻著作權屬各原作者，且聲明為獨立改作、與原作者無隸屬或背書關係。
- 維護狀態：stars 0、pushed 2026-09-08T02:46:02Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：安裝路徑依介面分列清楚；概念條目標示證據類型與適用條件；繁中文件完整。
- 限制/風險：README 未見明顯風險訊號；部分安裝入口（如 ChatGPT Skills）依帳號與工作區設定而異，README 有註明。
- 通用適用場景：個人或團隊決策、職涯選擇、策略討論等需要多角度檢視的思考情境。

## kgmkm/muse-grok-x-search
- 連結：https://github.com/kgmkm/muse-grok-x-search
- 來源：qwzx-star+ychu-star｜深度：README 已讀
- 定位：為 Muse 補上 X（Twitter）公開貼文搜尋能力的專用 skill。
- 主要功能：透過 xAI Grok Build CLI 內建 x_search 工具搜尋 X 公開貼文、回覆與引用，附日期、帳號與 URL；提示詞明定唯讀，禁止發文、回覆、按讚、轉發、追蹤；附實際執行範例與疑難排解。
- 架構/技術：語言 TSV 未標示，依 README 為 SKILL.md＋skill.yaml 放入 Muse custom-skills 目錄；依賴 Grok Build CLI 與可使用 Grok Build 的帳號（SuperGrok／X Premium 家族方案，或 XAI_API_KEY）；首次使用需 device-code 登入，憑證存於使用者自身環境。
- 授權：MIT；README 另有條款檢視與發布決定章節，說明發布前檢視過 X／xAI 條款。
- 維護狀態：stars 767、pushed 2026-12-15T14:03:49Z（2026-12-27 快照）。
- 優點：唯讀設計明確；不需另簽 X API 合約（在訂閱額度內）；疑難排解文件詳盡，含已知帳號相依問題。
- 限制/風險：需付費訂閱方案或 API key，搜尋消耗訂閱額度；README 自述部分帳號伺服器端不暴露 x_search 工具、免費層可能不含此工具、Grok Build 2.x 不支援 X 搜尋，屬平台相依限制；憑證須用自身帳號、不可分享。
- 通用適用場景：需要查 X 上公開反應、發文回響、新聞第一反應或特定帳號動態的研究情境。

## Leonxlnx/taste-skill
- 連結：https://github.com/Leonxlnx/taste-skill
- 來源：ychu-star｜深度：README 已讀
- 定位：給 coding agent 設計品味（art direction）的 skill，讓產出的網站、作品集與儀表板脫離通用 AI 頁面樣貌。
- 主要功能：依 brief 與素材挑版面、寫文案、在瀏覽器檢查成品；含 design-taste-frontend 與 taste-copywriting 兩個 skill；小型封裝包含指令、寫作指南、風格選擇器、十份設計指南、離線設計工具與本機瀏覽器檢視；完整 clone 另含舊 kit、素材庫、子 skill 與 Claude Stop hook。
- 架構/技術：語言 JavaScript；skill 型態，可用 npx skills、Claude plugin 市集、Pi 套件管理或 install.sh 安裝；腳本需 Node 22+ 與 Chrome／Edge／Chromium；小型包不需帳號、API key 或套件安裝。
- 授權：MIT；封裝包內含字型與其授權文件。
- 維護狀態：stars 134001、pushed 2026-12-27T09:05:52Z（2026-12-27 快照）。
- 優點：含瀏覽器實查成品的流程而非只給文字指引；離線可用、不需 API key；多種安裝方式。
- 限制/風險：README 明示被檢查頁面會執行自身腳本並可能載入網路資產，僅應檢查可信的本機專案，含私人資訊的截圖應保密；需 Node 22+ 與 Chromium 系瀏覽器。
- 通用適用場景：以 AI agent 建置網站、作品集、儀表板並重視視覺方向與文案品質的情境。

## lightpanda-io/agent-skill
- 連結：https://github.com/lightpanda-io/agent-skill
- 來源：qwzx-star｜深度：README 已讀
- 定位：教 LLM agent 使用 Lightpanda 無頭瀏覽器（定位為 Chrome／Chromium 的輕量替代，針對資料擷取與網頁自動化優化）的官方 skill。
- 主要功能：涵蓋六種介面的選用時機——MCP server、CLI fetch、CDP server、WebDriver（Classic 與 BiDi）、自然語言 Agent mode、PandaScript 可重播腳本；附 pandascript 子 skill 寫確定性重播腳本（不呼叫 LLM）；Lightpanda Cloud 提供託管 MCP／CDP 與 HTTP API。
- 架構/技術：語言 Shell；skill＋外部二進位程式，skill 以 npx skills 或 Claude Code plugin 安裝，另需安裝 Lightpanda binary（安裝腳本、Homebrew、AUR、APT）；MCP server 為選配。
- 授權：Apache-2.0；README 授權章節同為 Apache 2.0。
- 維護狀態：stars 176、pushed 2026-12-24T10:32:21Z（2026-12-27 快照）。
- 優點：介面選型表清楚；確定性重播腳本可省 token；有雲端託管選項供無法裝 binary 的環境。
- 限制/風險：需另裝 binary 或使用雲端服務；平台支援範圍見 README Platform Support 章節，採用前需核對作業系統。
- 通用適用場景：agent 需要擷取網頁資料、填表或做可重複網頁自動化的情境。

## LottieFiles/motion-design-skill
- 連結：https://github.com/LottieFiles/motion-design-skill
- 來源：qwzx-star｜深度：README 已讀
- 定位：給 AI agent 的通用動態設計原則 skill，哲學優先、與實作框架無關。
- 主要功能：教 agent 以 motion director 方式先決定 timing、easing、choreography 與情緒意圖再寫動畫程式；核心 SKILL.md 含八步檢查表、動態人格原型、時長／緩動表與品質規則；director/ 深談 Disney 十二原則的 UI 改編，patterns/ 提供進出場、狀態回饋等配方，reference/ 為查表與疑難排解。
- 架構/技術：語言 TSV 未標示，依 README 為純文件型 skill（Markdown），npx skills add 安裝，支援 40+ agent；適用 CSS、Framer Motion、GSAP、Lottie、Spring 等動畫系統；如需輸出 MP4／GIF／WebM／dotLottie 檔案，README 指向另行連接 LottieFiles Creator MCP（遠端 MCP）。
- 授權：MIT。
- 維護狀態：stars 5137、pushed 2026-11-23T05:09:46Z（2026-12-27 快照）。
- 優點：不綁單一動畫函式庫；原則、配方、查表分層；安裝簡單。
- 限制/風險：skill 本身不產出渲染檔案，需檔案輸出時要連接外部 Creator MCP 服務（資料送往第三方服務）；README 未見其他明顯風險訊號。
- 通用適用場景：UI 動畫、互動狀態轉換、產品動態語言設計等前端與設計情境。

## LuoJiangYong/muse-video-skill
- 連結：https://github.com/LuoJiangYong/muse-video-skill
- 來源：qwzx-star｜深度：README 已讀
- 定位：影片創作「虛擬劇組」引擎 skill，產出開拍前全部策劃案並編譯成下游影片模型可直接執行的指令。
- 主要功能：創意到劇本／分鏡／美術方向／提示詞的 8+1 階段管線，六角色（導演、編劇、攝影、美術、特效、聲音）協作、每階段審核門；38 個標杆案例技法庫供風格對標；多模型多載體編譯（通用 IR×模型轉接器×交付載體），輸出 API／CLI 指令、Google Flow 操作卡與一鍵複製交付控制台；參考圖資產化引用鏈與字幕、音訊路線規劃。
- 架構/技術：語言 Python；通用 Agent Skills 格式，放入各 agent 的 skills 目錄（Antigravity、Claude Code、Hermes 等）；下游生圖／影片模型為外部服務，部分轉接器需自備 API key 或自建閘道（README 列 MUSE_BASE_URL／MUSE_API_KEY 自訂閘道，預設 dry-run）。
- 授權：MIT（README 授權章節同為 MIT）。
- 維護狀態：stars 621、pushed 2026-12-23T03:06:13Z（2026-12-27 快照）；README 自述狀態為開發中。
- 優點：策劃到下游執行的交接格式完整；案例庫降低風格描述成本；產出可追溯（_meta）並有確定性校驗腳本。
- 限制/風險：專案自述開發中；實際出片依賴第三方影片／生圖模型的帳號、額度與條款；案例技法涉及知名廣告與電影風格，商用時需自行注意智慧財產權。
- 通用適用場景：廣告短片、科幻短片等 AI 影片的前期策劃與分鏡交付情境。

## mattpocock/skills
- 連結：https://github.com/mattpocock/skills（fork：https://github.com/ychu-git/mattpocock-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：作者日常實用的工程型 agent skills 集合，強調小、可改、可組合，而非接管整個開發流程的框架。
- 主要功能：工程類 skill（如 implement、domain-modeling、wizard）與生產力類 skill（如 grilling 訪談式釐清）；以詞彙表（GLOSSARY.md）與 ADR 維持專案共同語言；setup skill 做一次性環境設定；README 以四個常見 agent 問題（不照做、太冗長、程式不能跑、架構變泥球）對應設計理由。
- 架構/技術：語言 Shell；skill 集合，可用各平台 plugin 市集（Claude Code、Codex、Copilot、Gemini）自動更新，或 skills.sh 複製可編輯檔案進專案手動更新；README 明示同一 agent 只選一種安裝方式避免重複。
- 授權：MIT。
- 維護狀態：stars 0、pushed 2026-10-07T10:48:18Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：skill 粒度小、可自行修改；跨模型可用；安裝與更新方式說明清楚，含版本釘選做法。
- 限制/風險：README 未見明顯風險訊號；複製檔案式安裝需手動更新，屬使用成本而非風險。
- 通用適用場景：日常軟體開發中希望 agent 行為更可控、術語一致的個人或團隊專案。

## microsoft/SkillOpt
- 連結：https://github.com/microsoft/SkillOpt（fork：https://github.com/ychu-git/SkillOpt）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把自然語言 skill 文件當可訓練參數、用類似神經網路訓練紀律最佳化的文字空間最佳化器，不動模型權重。
- 主要功能：rollout→reflect→aggregate→select→update→evaluate 訓練迴圈，候選編輯須通過 held-out 驗證分數才接受；文字學習率預算、被拒編輯緩衝與 epoch 級慢更新；產出可部署的 best_skill.md（README 自述約 300–2,000 tokens，部署時零額外模型呼叫）；SkillOpt-Sleep 夜間離線自我演化引擎；WebUI 儀表板與多後端支援（OpenAI／Azure／Claude／Qwen／MiniMax）。
- 架構/技術：語言 Python（3.10+）；函式庫＋CLI，PyPI 套件 skillopt（pip install）；需可呼叫的目標模型與最佳化模型後端；WebUI 預設僅本機 loopback，對外暴露需自行設定。
- 授權：MIT。
- 維護狀態：stars 0、pushed 2026-10-07T08:08:09Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：驗證門控避免 skill 改版退步；產出為單一可攜文件；有論文、文件與 benchmark 說明。
- 限制/風險：訓練過程需多次模型呼叫，成本與資料準備為使用前提；README 效能數字為專案自述的實驗結果，適用範圍限其 benchmark 與模型組合；WebUI 對外暴露時需注意存取控制。
- 通用適用場景：已有可量化任務與驗證集、想系統化改進 agent skill 文件的研究或工程情境。

## mohitagw15856/pm-claude-skills
- 連結：https://github.com/mohitagw15856/pm-claude-skills
- 來源：ychu-star｜深度：README 已讀
- 定位：大型專業任務 skill 庫（README 自述 1,876 領，TSV 描述為 1,868 領），涵蓋產品、法律、財務、行政等白領工作。
- 主要功能：每領 skill 為單一 Markdown 檔，含框架、輸出範本、品質檢查與反模式；範例包括 PRD、租約解讀、事故覆盤、醫療帳單、薪資檢查、晨間簡報；含 always-on agent 專用 skill；附瀏覽器端合約檢查工具（README 自述無模型、不發網路請求）與法律類技能的測試說明。
- 架構/技術：語言 JavaScript；純 Markdown skill 庫，可經 Anthropic plugin 目錄、npx 安裝或瀏覽器免費使用，支援 Claude、ChatGPT、Gemini、Cursor、Codex 等，亦可作貼上卡片用於其他 agent 應用。
- 授權：MIT。
- 維護狀態：stars 1735、pushed 2026-12-26T11:40:54Z（2026-12-27 快照）。
- 優點：涵蓋面廣、單檔可讀可改；部分工具強調本機處理不外送；多語言 README。
- 限制/風險：技能數量龐大，個別品質需逐領檢視；README 自述法律類技能尚未經執業律師審閱，法律、醫療、財務類輸出不宜直接當專業意見；技能數在 TSV 與 README 間不一致，顯示內容變動頻繁。
- 通用適用場景：產品經理、法務、財務與行政人員把例行專業文件工作交給 AI 助理起草與檢查的情境。

## mukul975/Anthropic-Cybersecurity-Skills
- 連結：https://github.com/mukul975/Anthropic-Cybersecurity-Skills（fork：https://github.com/ychu-git/Anthropic-Cybersecurity-Skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：社群維護的資安 skill 庫（README 自述 818 領、34 個資安領域），與 Anthropic 無隸屬關係。
- 主要功能：結構化資安 skill 依 agentskills.io 標準撰寫；對應六套框架（MITRE ATT&CK、NIST CSF 2.0、MITRE ATLAS、D3FEND、NIST AI RMF、MITRE F3），每領只對應相關框架；涵蓋鑑識、偵測、雲端事件範圍界定等分析流程。
- 架構/技術：語言 Python；skill 庫，npx 或 git clone 安裝，支援 Claude Code、Copilot、Codex CLI、Cursor、Gemini CLI 等 26+ 平台（README 自述）；skill 含 YAML frontmatter 與 When to Use／Prerequisites／Workflow／Verification 章節。
- 授權：Apache-2.0。
- 維護狀態：stars 0、pushed 2026-12-21T11:50:50Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：框架對應系統化；明示社群專案身分與授權使用限制；跨平台格式標準。
- 限制/風險：含攻擊性與雙用途技術（紅隊 C2、釣魚模擬、漏洞利用），README 明定僅限授權滲透測試、安全研究、防禦與教育，使用者須自負法律責任；名稱含 Anthropic 但非官方專案，易誤認。
- 通用適用場景：資安分析師、藍隊／紅隊在授權範圍內做調查與偵測工程的情境。

## multica-ai/andrej-karpathy-skills
- 連結：https://github.com/multica-ai/andrej-karpathy-skills（fork：https://github.com/ychu-git/andrej-karpathy-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：單一 CLAUDE.md 行為準則檔，源自 Andrej Karpathy 對 LLM 寫程式常見毛病的公開觀察。
- 主要功能：四原則——先想再寫（明示假設、提出多種解讀）、簡單優先（不做投機抽象）、手術式修改（不碰無關程式）、目標驅動執行（以可驗證成功標準迴圈）；附 Cursor 專案規則檔。
- 架構/技術：語言 TSV 未標示，依 README 為純 Markdown 準則檔；可作 Claude Code plugin 安裝跨專案使用，或複製檔案進專案；Cursor 以 .cursor/rules 規則檔套用。
- 授權：TSV 未標示；README 授權章節標示 MIT。
- 維護狀態：stars 0、pushed 2026-09-04T06:06:25Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：極輕量、易讀易改；原則與問題對應清楚；跨工具可用。
- 限制/風險：屬行為提示而非強制機制，效果依模型遵循程度；README 未見其他明顯風險訊號。
- 通用適用場景：希望降低 coding agent 過度設計與擅自假設的任何開發專案。

## multica-ai/multica
- 連結：https://github.com/multica-ai/multica（fork：https://github.com/ychu-git/multica）
- 來源：ychu-fork｜深度：README 已讀
- 定位：開源的受管理 agents 平台，把多家 coding agent 變成可派工、可追蹤的團隊成員。
- 主要功能：共享看板派 issue 給 agent、在使用者控制的 runtime 執行、結果以留言回報供審查；排程與 webhook 重複任務；技能累積複用；支援 31 種 agent CLI（README 自述），可雲端使用或自架。
- 架構/技術：語言 Go；平台型產品（網頁工作區＋daemon＋CLI），自架用 Docker Compose 或 Helm；執行 agent 的機器需先安裝並登入至少一種支援的 agent CLI；開發需 Node.js 22、pnpm、Go、Docker；自架有匿名部署遙測，可關閉（README 連結說明）。
- 授權：TSV 為 NOASSERTION；README 說明為 Multica License——Apache License 2.0 全文加託管服務、商業嵌入與品牌附加條件，組織內自架免費，確切條款以 LICENSE 與 NOTICE 為準。
- 維護狀態：stars 0、pushed 2026-10-07T07:50:18Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：跨廠牌 agent 統一管理；可在自有機器執行、沿用既有工具登入；自架選項避免單一廠商鎖定。
- 限制/風險：授權非標準 Apache-2.0，託管與商業嵌入有附加條件，商用前需讀 LICENSE；平台會驅動已登入的 agent CLI，權限範圍等同該 CLI 本身；自架遙測預設存在（可關）。
- 通用適用場景：多人團隊共用多種 coding agent、需要派工追蹤與審查流程的情境。

## mvanhorn/last30days-skill
- 連結：https://github.com/mvanhorn/last30days-skill
- 來源：qwzx-star｜深度：README 已讀
- 定位：跨社群平台的「近 30 天」研究 skill，以真人互動訊號（讚、觀看、預測市場賠率等）評分排序而非編輯篩選。
- 主要功能：平行搜尋 Reddit、X、YouTube、TikTok、Hacker News、Polymarket、GitHub 等 15+ 來源並綜合成一份簡報；零設定來源（Reddit、HN、Polymarket、GitHub 等）開箱可用，設定精靈解鎖更多來源；支援公司主題的專利與職缺頁等加值來源。
- 架構/技術：語言 Python；skill 型態，Claude Code 以 plugin 市集安裝，其他 Agent Skills 主機以 npx skills add 安裝；採 bring-your-own-keys 模式，各平台需自備 API key 或瀏覽器登入 session（如 X bearer token／cookie、ScrapeCreators key、Bluesky app password），部分來源需 yt-dlp 等本機工具。
- 授權：MIT。
- 維護狀態：stars 87937、pushed 2026-12-27T06:26:00Z（2026-12-27 快照）。
- 優點：跨平台牆一次搜尋；評分依據透明（互動訊號）；README 有專章說明資料處理流向。
- 限制/風險：多數來源需自備憑證或瀏覽器 cookie，部分為付費 API；README 明示預設重排序會使用環境中既有 LLM key 並把主題與片段送往該供應商，treg 整合會把查詢與人物資訊送往第三方且計費，皆有 opt-out 設定但需使用者主動調整；使用瀏覽器 cookie 存取平台須自行注意各平台條款。
- 通用適用場景：會議前人物／公司近況研究、產品與市場輿情、追蹤快速變動領域的情境。

## myths-labs/muse
- 連結：https://github.com/myths-labs/muse
- 來源：qwzx-star｜深度：README 已讀
- 定位：純 Markdown 的 AI pair programming 治理系統（角色、記憶、技能、指令），與 Muse 產品無關的同名專案。
- 主要功能：跨對話的決策與證據保存、角色隔離、持久記憶、68 領 skill（README 自述）、跨角色指令與視覺儀表板；Resume／Save／Bye 工作流程；Python runtime 做受控的 checkpoint 更新與記憶排序（recall.py）；選配 MCP server 與第三方工具整合文件。
- 架構/技術：語言 Python；文件＋腳本型系統，clone 後以 install.sh 依工具轉換格式安裝（Claude Code、Cursor、Windsurf、Gemini CLI、Codex、Copilot、Aider、Antigravity 等）；MCP 部分需 jq；選配第三方工具不隨附、一般流程不需。
- 授權：MIT。
- 維護狀態：stars 48、pushed 2026-12-25T22:08:05Z（2026-12-27 快照）。
- 優點：以純文字檔維持可攜性；明示來源歷史不完整時的邊界；多工具格式轉換。
- 限制/風險：系統規模大，導入需理解其目錄與流程約定；README 推薦的權限守衛等為第三方專案，需自行評估；名稱與既有 AI 產品相同，易混淆。
- 通用適用場景：長專案中希望 AI 協作有角色分工、記憶與進度治理的開發情境。

## nextlevelbuilder/ui-ux-pro-max-skill
- 連結：https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- 來源：qwzx-star｜深度：README 已讀
- 定位：提供 UI/UX 設計智慧的 skill，跨多平台與框架產生專業介面設計建議。
- 主要功能：Design System Generator 依專案需求產生完整設計系統（版式模式、風格、色彩、字型）；194 條產業推理規則（README 自述）；可搜尋的風格、產品類型、色彩與字型配對資料；141 條 UX 準則含無障礙與表單錯誤處理；支援 RTL 介面與多框架堆疊指引。
- 架構/技術：語言 Python；skill＋CLI（npm 套件 ui-ux-pro-max-cli，指令 uipro），亦可經 Claude 市集或 GitHub CLI 安裝；搜尋腳本需 Python 3.x、僅用標準函式庫、README 自述不裝套件不連網。
- 授權：MIT；README 另有 Premium 版本（品牌識別、進階資產生成、企業 token 架構、優先支援），本 repo 為 Basic 開源版。
- 維護狀態：stars 173412、pushed 2026-12-27T07:07:35Z（2026-12-27 快照）。
- 優點：設計資料庫結構化可搜尋；跨框架指引；腳本離線運作。
- 限制/風險：進階功能在 Premium 版，開源版範圍以 README 對照表為準；需 Python 3.x 環境；設計建議屬規則庫輸出，仍需人工判斷品牌契合度。
- 通用適用場景：建置網站、App、儀表板時需要系統化設計方向與 UX 檢查的情境。

## NVIDIA/SkillSpector
- 連結：https://github.com/NVIDIA/SkillSpector
- 來源：qwzx-star｜深度：README 已讀
- 定位：AI agent skill 安全掃描器，在安裝前偵測漏洞、惡意模式與安全風險。
- 主要功能：掃描 Git repo、URL、zip、目錄或單檔；71 種漏洞模式、17 類別（提示注入、資料外洩、權限提升、供應鏈、記憶污染、MCP 工具投毒等，README 自述）；靜態分析加選配 LLM 語意評估；SC4 向 OSV.dev 即時查 CVE；輸出 terminal／JSON／Markdown／SARIF，0–100 風險分數與 baseline 誤報抑制。
- 架構/技術：語言 Python（3.12–3.15，README 建議 3.12 或 3.13 以取得預編譯 YARA wheel）；CLI 工具，PyPI 套件 skillspector，可 uv tool 或 pip 安裝，亦有 Docker 與 MCP／Pi／OpenCode 擴充；LLM 分析需自備供應商憑證（OpenAI、Anthropic、Bedrock 等）。
- 授權：Apache-2.0；README 提醒安裝會下載第三方開源軟體，需檢視其授權。
- 維護狀態：stars 30794、pushed 2026-12-18T19:04:22Z（2026-12-27 快照）。
- 優點：掃描面向完整且輸出格式適合 CI；有 baseline 機制管理已知誤報；屬 NVIDIA Verified Skills 流程一環。
- 限制/風險：LLM 語意分析會把 skill 內容送往所選模型供應商；即時 CVE 查詢需連網至 OSV.dev；掃描結果為風險提示而非安全保證，README 引用的漏洞比例為其研究資料集統計。
- 通用適用場景：安裝第三方 agent skill 前的安全檢查、組織內 skill 供應鏈治理情境。

## nyanshiba/muse-tan
- 連結：https://github.com/nyanshiba/muse-tan
- 來源：qwzx-star｜深度：README 已讀
- 定位：某位 Muse 使用者精選公開的技能集，以家目錄鏡像佈局呈現，路徑即安裝位置。
- 主要功能：custom.x_thread 連接器＋x_post_fetch skill——免瀏覽器、免登入、免 API key 讀 X 公開貼文、串文、回覆、引用與長文；custom.instagram_media 連接器＋對應 skill，取得 Instagram 收藏貼文的圖片本身；另含 space_live_data、opencode_delegation、ios_pdf_reading 等 skill 與 AGENTS.md 工作約定。
- 架構/技術：語言 Python（標準函式庫單檔，可獨立作 CLI）；Muse 自訂連接器＋skill 型態，安裝方式為把檔案複製到對應路徑，README 建議釘選 commit；Instagram 圖片抓取為匿名 embed 端點，但收藏清單 metadata 來自 Muse 內建 Instagram 連接器（需登入帳號）。
- 授權：MIT；README 明示身分與私人對話內容刻意不含在 repo 內。
- 維護狀態：stars 664、pushed 2026-12-21T17:37:20Z（2026-12-27 快照）。
- 優點：免憑證讀公開貼文；安裝路徑直觀；使用邊界與注意事項寫得明確。
- 限制/風險：使用 X 未公開文件化的 syndication 端點，README 明示可能無預警變更或停用；明定不得大量爬取、輪詢或再散布內容，自動化存取限制與平台條款責任在操作者；Instagram 條款禁止自動化蒐集，工具定位為小規模個人參閱。
- 通用適用場景：需要讀單篇 X 貼文／串文全文或收藏圖片內容的個人研究情境。

## obra/superpowers
- 連結：https://github.com/obra/superpowers
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：完整的軟體開發方法論框架，由可組合 skills 加初始指令構成，讓 coding agent 自動遵循流程。
- 主要功能：先釐清需求與設計、經使用者核准後產出實作計畫，再以 subagent-driven development 逐任務執行與審查；技能庫涵蓋 TDD、系統化除錯、完成前驗證、brainstorming、計畫撰寫與執行、平行派工、code review、git worktrees、寫 skill 等；強調紅綠 TDD、YAGNI、DRY。
- 架構/技術：語言 Shell；skill／plugin 型態，各 harness 分別安裝（Claude Code、Codex、Cursor、Gemini CLI、Copilot CLI、OpenCode、Pi、Hermes、Muse 等十餘種），技能自動觸發。
- 授權：MIT；README 另有商業服務（企業支援）資訊。
- 維護狀態：stars 344255、pushed 2026-12-25T21:18:50Z（2026-12-27 快照）。
- 優點：流程完整且跨 harness；技能可組合；文件含故障處理與更新方式。
- 限制/風險：README 明示 brainstorming 選配視覺夥伴功能預設從其網站載入 logo 並帶版本資訊（遙測），可由環境變數關閉；方法論流程較重，小任務的流程成本需自行衡量；長時間自主執行需使用者在設計階段把關。
- 通用適用場景：中大型功能開發希望 agent 先設計、後計畫、再分工實作的情境。

## obsidianmd/obsidian-skills
- 連結：https://github.com/obsidianmd/obsidian-skills
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：Obsidian 官方 agent skills，教 agent 使用 Obsidian 與其開放格式。
- 主要功能：obsidian-markdown（wikilinks、embeds、callouts、properties 等 Obsidian 語法）、obsidian-bases（.base 檢視、篩選、公式）、json-canvas（.canvas 節點與連線）、obsidian-cli（經 CLI 操作 vault）、defuddle（網頁轉乾淨 Markdown）等技能。
- 架構/技術：語言 Shell；遵循 Agent Skills 規格，多數平台有官方 plugin（Claude、ChatGPT、Antigravity、Cursor、Hermes、Kiro、OpenClaw 等），其他 agent 以 npx skills 或手動複製資料夾安裝。
- 授權：MIT。
- 維護狀態：stars 60042、pushed 2026-12-14T17:54:00Z（2026-12-27 快照）。
- 優點：官方維護、格式規格對齊；跨 agent 可用；開放格式（Markdown／JSON）不綁專有資料庫。
- 限制/風險：README 未見明顯風險訊號；obsidian-cli 類技能操作本機 vault，寫入範圍需使用者留意。
- 通用適用場景：以 Obsidian 管理筆記、希望 agent 能正確讀寫 vault 內容的情境。

## openai/skills
- 連結：https://github.com/openai/skills
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：Codex 的 skills 目錄 repo，收錄 system、curated 與 experimental 三層技能。
- 主要功能：.system 技能隨最新版 Codex 自動安裝；curated／experimental 技能以 Codex 內 $skill-installer 依名稱或 GitHub 目錄 URL 安裝；連結至 Codex skills 文件與 Agent Skills 開放標準。
- 架構/技術：語言 Python；skill 目錄型態（資料夾含指令、腳本與資源），安裝後需重啟 Codex 載入。
- 授權：TSV 未標示；README 說明個別 skill 授權見各 skill 目錄內 LICENSE.txt，無全域統一授權。
- 維護狀態：stars 30838、pushed 2026-10-28T17:31:41Z（2026-12-27 快照）。
- 優點：官方目錄、安裝方式簡單；分層標示成熟度。
- 限制/風險：README 開頭明示本 repo 已 deprecated，現行範例移至 OpenAI Plugins repo；授權逐領不同，引用前需查各目錄 LICENSE。
- 通用適用場景：Codex 使用者尋找官方技能範例或安裝現成技能的情境（新專案宜先看繼任 repo）。

## Randy-C-X/allanyiin_skills
- 連結：https://github.com/Randy-C-X/allanyiin_skills（fork：https://github.com/ychu-git/allanyiin_skills）
- 來源：ychu-fork｜深度：README 已讀（README 僅一句話，內容有限）
- 定位：集中管理 allanyiin 在 npm 發布之 skill 的追蹤 repo（README 唯一一句自述）。
- 主要功能：README 未列功能清單；僅知用途為集中追蹤管理該作者 npm 上的 skill 發布。
- 架構/技術：語言 Python（TSV）；介面型態與運作方式 README 未說明。
- 授權：MIT（TSV）；README 無授權補充。
- 維護狀態：stars 0、pushed 2026-04-02T05:22:02Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）；pushed 時間為本批較早者。
- 優點：用途一句話交代清楚。
- 限制/風險：文件極少，內容、安裝方式與維護狀態無法由 README 判斷；pushed 距快照約九個月。
- 通用適用場景：追蹤特定作者 npm skill 發布的集中管理情境。

## reblox01/LearnMuse
- 連結：https://github.com/reblox01/LearnMuse
- 來源：qwzx-star｜深度：README 已讀
- 定位：為 Muse 打造的自我改進 skill 包，借鑑 Hermes Agent 的背景檢視與 curator 機制，以原創 skill 內容重建。
- 主要功能：背景檢視把完成的工作轉成可重用 skill 提案；有界記憶；curator 修剪過時 skill 但永不刪除；獨立 verifier 防止不良自動產出 skill 擴散；每日檢視排程（提案上限、逐一驗證、經使用者核准才安裝）；可只裝 verifier。
- 架構/技術：語言 Python；Muse 原生 skill 包，無 Docker、無 LLM key、無獨立引擎，以提示詞或 install.sh 安裝；含 ledger 工具與多種模式（低 token、批次核准等選配）。
- 授權：MIT；README 註明 Hermes 本身為 MIT、機制出處有致謝文件。
- 維護狀態：stars 77、pushed 2026-12-17T11:58:22Z（2026-12-27 快照）。
- 優點：安裝與變更皆經使用者核准的設計；verifier 獨立把關；README 明列誠實限制（如無即時逐回合觸發、萃取有延遲）。
- 限制/風險：選配的自動安裝／批次核准模式會降低人工把關程度，啟用前需理解；每日檢視消耗額度；專案規模小、stars 低，成熟度以 README 自述為準。
- 通用適用場景：希望個人 AI 助理從日常工作中累積方法、又保留核准權的使用者情境。

## Rick-newbit/memory-curator
- 連結：https://github.com/Rick-newbit/memory-curator
- 來源：qwzx-star｜深度：README 已讀
- 定位：AI 助手長期記憶整理 skill，把記憶統一成「時間戳＋一句話事實」並依使用場景歸類。
- 主要功能：四種環境入口判斷；七個預設大類與封閉標籤詞表；五步整理（格式檢測、打標兼判失效、歸類、編排入口、定期整理）；失效生命週期——標記留觀、移入垃圾桶、經使用者確認才刪除，任何條目不得跳過垃圾桶直接刪。
- 架構/技術：語言 TSV 未標示；純自然語言流程、無可執行程式碼，SKILL.md＋references 附件放入平台 skills 目錄，不限平台；Muse 適配邊界為只動 MEMORY.md 與 memory/scenes/。
- 授權：TSV 為 NOASSERTION；README 說明為 MIT + NO CLAUDE（MITNC-1.0）——對所有人按 MIT 開放，Anthropic 及其 Claude 產品、爬蟲、訓練管道除外，屬非標準授權條款。
- 維護狀態：stars 196、pushed 2026-12-20T17:11:28Z（2026-12-27 快照）。
- 優點：刪除必經確認的保守設計；失效判斷邏輯獨立成附件可查核；README 自列已知短板。
- 限制/風險：授權含對特定公司的排除條款，引用或散布前需讀 LICENSE 原文；全靠 AI 手寫維護，記憶達數百條後整理成本高（README 自述）；定期整理依賴平台排程或開工檢查，本身非定時器。
- 通用適用場景：長期記憶檔案逐漸雜亂、需要可稽核整理流程的 AI 助理使用者情境。

## router-for-me/CLIProxyAPI
- 連結：https://github.com/router-for-me/CLIProxyAPI
- 來源：ychu-fork+ychu-star｜深度：README 已讀
- 定位：把多家 CLI 型 AI 帳號包裝成 OpenAI／Gemini／Claude／Codex／Grok 相容 API 的代理伺服器。
- 主要功能：OpenAI（OpenAI Codex OAuth）、Claude Code、Grok Build、Gemini／Antigravity 等多供應商相容端點；串流、WebSocket、function calling、多模態輸入；多帳號輪詢負載平衡；管理 API 與用量統計外掛生態；可嵌入的 Go SDK。
- 架構/技術：語言 Go；本機或自架代理伺服器，經 OAuth 登入各家 CLI 帳號或 API key 上游；另有桌面圖形客戶端 EasyCLIProxyAPI；README 公告舊管理 API 路徑將於 2027-01-01 退役、需遷移。
- 授權：MIT。
- 維護狀態：stars 61367、pushed 2026-12-27T08:16:06Z（2026-12-27 快照）。
- 優點：單一介面整合多家訂閱帳號；多帳號負載平衡；生態外掛豐富。
- 限制/風險：以訂閱型 CLI 帳號經 OAuth 轉供 API 使用，是否符合各供應商服務條款需使用者自行確認，帳號有被限制的可能；代理伺服器持有多家憑證，部署與存取控制需謹慎；README 含多家第三方中轉服務贊助廣告，屬商業推廣內容。
- 通用適用場景：希望以統一 API 介面在多個工具間共用既有 AI 訂閱額度的開發情境。

## sanyuan0704/sanyuan-skills
- 連結：https://github.com/sanyuan0704/sanyuan-skills（fork：https://github.com/ychu-git/sanyuan-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：六領生產級 agent skill 的小集合，涵蓋程式審查、教學與知識編譯。
- 主要功能：Code Review Expert（SOLID、安全、效能、錯誤處理）；Sigma 一對一家教（Bloom 2-Sigma 精熟學習＋蘇格拉底提問）；Skill Review 品質稽核與 Skill Forge 造 skill；Wiki Ingest 把文章編譯成結構化 wiki；Book Study 閱讀教練（間隔複習、跨書查詢）。
- 架構/技術：語言 Python（TSV）；skill 型態，以 npx skills add 指定路徑逐領安裝，斜線指令呼叫。
- 授權：MIT。
- 維護狀態：stars 0、pushed 2026-05-11T07:21:45Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）；pushed 距快照約七個半月。
- 優點：每領定位清楚、可單獨安裝；含 skill 自我稽核與造 skill 的 meta 工具。
- 限制/風險：pushed 時間較早，維護活躍度以快照為準；README 未見其他明顯風險訊號。
- 通用適用場景：程式審查、自主學習、個人知識庫編譯等日常 agent 使用情境。

## ScrapeCreators/social-media-research-skills
- 連結：https://github.com/ScrapeCreators/social-media-research-skills
- 來源：qwzx-star｜深度：README 已讀
- 定位：以 ScrapeCreators 資料服務為後端的社群媒體研究 skill 集。
- 主要功能：outlier 貼文挖掘、逐字稿情報、留言挖掘、競品社群研究、廣告庫拆解、趨勢發現、網紅名單建立、受眾研究、社群聆聽簡報、產品需求研究、內容再利用等十餘領工作流 skill；跨 TikTok、Instagram、YouTube、Reddit、X、LinkedIn、Facebook、Threads 等平台。
- 架構/技術：語言 Python；skill 型態，npx skills add 安裝，支援主流 Agent Skills 主機；需設定 SCRAPECREATORS_API_KEY，資料經 ScrapeCreators API 取得，另有其 CLI 與 MCP server。
- 授權：MIT（skill 本身）；資料服務為第三方商業 API，計費與條款依該服務。
- 維護狀態：stars 10209、pushed 2026-12-11T22:12:35Z（2026-12-27 快照）。
- 優點：工作流導向而非單一端點路由；每領 skill 的適用時機與產出表列清楚。
- 限制/風險：需付費 API key，查詢內容送往第三方服務；社群資料蒐集須自行注意各平台條款與個資規範；服務可用性與定價由供應商決定。
- 通用適用場景：行銷、競品分析、內容策略與產品需求驗證的社群研究情境。

## shuo4476-ship-it/muse-active-learning
- 連結：https://github.com/shuo4476-ship-it/muse-active-learning
- 來源：qwzx-star｜深度：README 已讀
- 定位：讓 Muse 遇到不會的事主動查記憶、按需搜尋學習、經確認後沉澱為方法與技能的 skill。
- 主要功能：卡點時先查記憶、無適用方法再搜尋；說明推薦理由與限制、經使用者確認後試用；滿意方法記入 memory/方法.md；同一方法用滿 5 次、改進 2 次後提議升級為獨立 skill，待批准才處理。
- 架構/技術：語言 TSV 未標示；skill＋模板型態，把 skills/muse-active-learning 複製進 Muse skills 目錄，並把 AGENTS-snippet 規則加進全域 AGENTS.md；附方法庫模板。
- 授權：MIT。
- 維護狀態：stars 724、pushed 2026-12-11T03:03:53Z（2026-12-27 快照）。
- 優點：學習與升級皆經使用者確認；附現成模板與路由規則片段；文件簡潔。
- 限制/風險：需修改全域 AGENTS.md 加入強制路由規則，影響範圍為全域，導入前宜先讀片段內容；README 含交流群資訊，屬社群推廣。
- 通用適用場景：希望個人 AI 助理主動補齊方法缺口並累積成技能的使用者情境。

## sickn33/agentic-awesome-skills
- 連結：https://github.com/sickn33/agentic-awesome-skills（fork：https://github.com/ychu-git/antigravity-awesome-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：大型可安裝 agent skill 圖書館（README 自述 3,978+ 領，TSV 描述為 1,370+ 領），附目錄、安裝工具與 MCP 存取。
- 主要功能：以主題瀏覽目錄、挑選並安裝個別 skill（可釘選 release）；bundles 與 workflows 組合包；AAS Core 提供遠端 MCP 唯讀目錄存取與本機執行；官方與社群技能集彙整。
- 架構/技術：語言 Python；skill 庫＋安裝 CLI＋MCP server，支援 Claude Code、Cursor、Codex CLI、Gemini CLI、Antigravity 等；README 明示自動更新檢查預設關閉、更新需核准。
- 授權：MIT（原創程式）＋CC BY 4.0（原創寫作）；匯入的第三方 skill 適用其原授權條款。
- 維護狀態：stars 0、pushed 2026-12-07T20:23:33Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：目錄與挑選工具完整；授權分層標示；更新需核准的預設。
- 限制/風險：技能量龐大且多為匯入內容，個別品質與授權需逐領查核；技能數在 TSV 與 README 間落差大，顯示內容快速變動；安裝第三方 skill 前的安全檢視責任在使用端。
- 通用適用場景：想從大型目錄挑選現成 skill 擴充 coding agent 能力的情境。

## SpillwaveSolutions/design-doc-mermaid
- 連結：https://github.com/SpillwaveSolutions/design-doc-mermaid（fork：https://github.com/ychu-git/design-doc-mermaid）
- 來源：ychu-fork｜深度：README 已讀
- 定位：產生 Mermaid 圖表與設計文件的 Claude Code skill，採階層式按需載入指南。
- 主要功能：活動圖、部署圖、架構圖、循序圖與含圖設計文件；程式碼轉圖表（Spring Boot 架構、設定檔部署圖、方法呼叫循序圖、ETL 資料流）；Python 工具列出、萃取、驗證圖表並轉圖片引用。
- 架構/技術：語言 Python；skill 型態，經 Skilz 市集或 clone 進 ~/.claude/skills 安裝；Python 腳本僅用標準函式庫；驗證與轉圖需另裝 mermaid-cli（npm 全域套件）。
- 授權：TSV 未標示；README 授權章節標示為 MIT（Claude Code Skills 一部分）。
- 維護狀態：stars 0、pushed 2026-10-07T07:18:00Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：按需載入降低 context 占用（README 自述約十倍）；附確定性驗證工具；範例路徑清楚。
- 限制/風險：轉圖功能需額外安裝 mermaid-cli；README 未見其他明顯風險訊號。
- 通用適用場景：系統設計文件、架構溝通與既有程式碼文件化的情境。

## vercel-labs/agent-skills
- 連結：https://github.com/vercel-labs/agent-skills（fork：https://github.com/ychu-git/agent-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：Vercel 官方 agent skills 集合，聚焦 React／Next.js 與網頁介面最佳實踐。
- 主要功能：vercel-optimize（Vercel 專案成本、效能、快取稽核）、react-best-practices（40+ 條效能規則）、web-design-guidelines（100+ 條無障礙與 UX 規則）、writing-guidelines、react-native-guidelines、react-view-transitions、composition-patterns、deploy-to-vercel。
- 架構/技術：語言 JavaScript；遵循 Agent Skills 格式，每領 skill 含 SKILL.md、選配 scripts 與 references；npx skills add 安裝；main 每次變更發布含 discovery index 的不可變 release。
- 授權：TSV 未標示；README 授權章節標示 MIT。
- 維護狀態：stars 0、pushed 2026-09-04T05:56:18Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：官方工程團隊規則來源；規則依影響分級；discovery index 利於工具整合。
- 限制/風險：vercel-optimize 與 deploy 類技能涉及 Vercel 平台帳號與專案資料，屬平台綁定；README 未見其他明顯風險訊號。
- 通用適用場景：React／Next.js 開發與 Vercel 部署專案的效能與介面品質檢查情境。

## vercel-labs/skills
- 連結：https://github.com/vercel-labs/skills
- 來源：qwzx-star+ychu-fork｜深度：README 已讀
- 定位：開放 agent skills 生態的 CLI 工具（npx skills），負責技能的搜尋、安裝與管理。
- 主要功能：add（從 git repo、URL 或本機路徑安裝）、find（搜尋 skills.sh）、install（依 skills-lock.json 還原）、sync（同步 npm 依賴內技能）、list／check／update／remove、use（免安裝執行單一 skill）、init（建立 SKILL.md 模板）、config；支援 OpenCode、Claude Code、Codex、Cursor 等 70+ agent（README 自述）。
- 架構/技術：語言 TypeScript；Node.js CLI，需 Node.js >= 22.20；lock 檔以內容雜湊與 commit 釘選安裝版本，可重現安裝。
- 授權：MIT。
- 維護狀態：stars 45279、pushed 2026-12-23T06:25:26Z（2026-12-27 快照）。
- 優點：跨 agent 統一安裝介面；lock 檔支援可重現與凍結安裝；免安裝試用模式。
- 限制/風險：README 明示工具送出匿名使用遙測，可用環境變數關閉（同時關閉安全稽核請求）；安裝第三方 skill 等同引入其指令與腳本，來源檢視責任在使用端。
- 通用適用場景：管理多個 agent 的技能安裝、團隊共享技能清單與版本釘選情境。

## virgiliojr94/book-to-skill
- 連結：https://github.com/virgiliojr94/book-to-skill（fork：https://github.com/ychu-git/book-to-skill）
- 來源：ychu-fork｜深度：README 已讀
- 定位：把技術書籍 PDF、文件資料夾或來源集合轉成結構化 agent skill 的轉換器。
- 主要功能：萃取框架、決策規則、反模式與逐章檔案，產生 SKILL.md、chapters/、glossary、patterns 等；agent 按需載入章節回答；本機檔案模式免 MCP，另有經 MCP 搜尋與讀取遠端來源的 Search & Read 模式；可把產生技能發布到 GitHub（預設私人）；附視覺介面 Studio。
- 架構/技術：語言 Python；skill 型轉換器，支援 GitHub Copilot CLI、Amp、Claude Code、Codex、Hermes、OpenCode、OpenClaw 等 Agent Skills 主機；遠端搜尋需自備並設定 MCP 供應商（如 libgen-mcp），有政策設定可限制供應商與要求讀取前確認。
- 授權：MIT，僅適用轉換器本身，不適用被處理的書籍或文件；README 有專章說明著作權與合理使用。
- 維護狀態：stars 0、pushed 2026-10-07T07:50:51Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：結構化而非摘要式萃取；本機處理不外送檔案；著作權邊界說明完整。
- 限制/風險：產出為衍生筆記，README 明示散布受著作權保護作品的產生技能可能侵權、應保持私人；遠端模式經第三方 MCP 取得內容，確認步驟不等於著作權人授權，存取權責任在使用端；README 自述回答正確率尚未量測。
- 通用適用場景：把自有技術書、公司文件轉成工作時可查詢技能的學習與參閱情境。

## VoltAgent/claude-code-skills
- 連結：https://github.com/VoltAgent/claude-code-skills（fork：https://github.com/ychu-git/awesome-agent-skills）
- 來源：ychu-fork｜深度：README 已讀
- 定位：人工挑選的 Agent Skills 目錄，彙整官方開發團隊與社群的技能連結（TSV 描述自述 1000+ 領）。
- 主要功能：依官方團隊（Claude、Angular、Supabase、Stripe、Cloudflare 等）與領域（.NET、Java、Python、Rust、TypeScript、安全等）分類索引；附各工具技能路徑表與技能品質準則（描述寫法、漸進揭露、工具範圍等）。
- 架構/技術：語言 TSV 未標示；目錄型 repo（README 連結清單為主），技能本身在各原作者 repo，依各工具路徑安裝；相容 Claude Code、Codex、Gemini CLI、Cursor、Copilot、OpenCode、Windsurf 等。
- 授權：MIT（目錄本身）；所列技能由各自作者維護，授權以原 repo 為準。
- 維護狀態：stars 0、pushed 2026-10-07T07:23:02Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：分類完整、官方來源占比高；附品質準則供挑選參考。
- 限制/風險：README 安全聲明明示所列技能僅經挑選、未經稽核，原維護者可隨時更新內容，安裝前須自行檢視提示注入、工具投毒與資料處理風險；目錄不保證所列專案安全或正確。
- 通用適用場景：尋找特定廠商或領域官方技能的入口索引情境。

## wheresryan22/anatomy
- 連結：https://github.com/wheresryan22/anatomy
- 來源：qwzx-star｜深度：README 已讀
- 定位：把技術概念做成詳細互動式等角插圖的 agent skill，以實體機械裝置的運作對應抽象概念。
- 主要功能：發明實體隱喻裝置並以數十個零件組裝成框卡圖（標題、提示、即時讀數）；指標與鍵盤互動動畫；SVG 為主、選配 WebGL shader 與 3D 效果；agent 放大檢查每個接合處自我驗證；範例頁面隨 repo 提交可直接開啟。
- 架構/技術：語言 JavaScript；skill 型態，npx skills add 安裝至 Claude Code、Antigravity、OpenCode、Codex、MiniMax Code；僅用 Node 內建模組、零依賴、免 API key，需 Node >= 20.10。
- 授權：MIT。
- 維護狀態：stars 33225、pushed 2026-10-18T20:20:24Z（2026-12-27 快照）。
- 優點：零依賴、離線可跑；圖中數字與驅動模型同源；附可直接試玩的範例。
- 限制/風險：README 有 Limits 章節說明能力邊界；產出為解釋性插圖，數值正確性依所建模型，需人工核對；未見其他明顯風險訊號。
- 通用適用場景：技術文件、教學與產品說明需要互動式概念圖的情境。

## win4r/MuseAI-Skills
- 連結：https://github.com/win4r/MuseAI-Skills
- 來源：qwzx-star｜深度：README 已讀
- 定位：muse.ai（Muse AI）技能文件與 Muse／Hatch 執行環境的非官方存檔快照。
- 主要功能：收錄 68 領獨立技能文件（另 4 個符號連結別名，README 自述）並分類索引，涵蓋 agent 工作流、文件產物、旅行、辦公、社交、健康、媒體、裝置等；附產品說明、連接器權限清單、Linux 執行環境腳本與核心二進位；提供檔案結構導覽、SHA256 校驗清單與可運行性缺項說明。
- 架構/技術：語言 HTML（TSV）；存檔型 repo，非完整原始碼、非一鍵部署安裝包，核心程式主要為 Linux x86-64 ELF 二進位；完整下載需 Git LFS。
- 授權：TSV 未標示；README 明示未為整份快照添加統一開源授權，公開可見不等於取得授權，各原始組件版權、商標與既有授權不變。
- 維護狀態：stars 1053、pushed 2026-12-01T09:15:19Z（2026-12-27 快照）。
- 優點：技能文件分類索引完整；明示非官方、未獨立驗證來源；附校驗清單。
- 限制/風險：非官方存檔，來源與產品聲明未經獨立驗證；無統一授權，再利用前需逐項確認權利；含二進位檔案，執行前的安全評估責任在使用端；README 含邀請碼推廣內容。
- 通用適用場景：研究 agent 技能文件設計與工作流分流方式的閱讀參閱情境。

## ychu-git/resume-skills
- 連結：https://github.com/ychu-git/resume-skills
- 來源：ychu-own｜深度：README 已讀
- 定位：離線、本機的 coding agent 上下文遷移技能集，把有界的本機歷史讀入全新 session，來源儲存不變動。
- 主要功能：17 種來源×18 種目標主機的遷移矩陣（README 自述，由 registry 衍生）；讀取 Claude Code、Codex、Cursor、OpenCode 等本機歷史格式，產出惰性交接（非即時 session 還原）；安裝、驗證、解除安裝工具與能力矩陣查詢；復原文字標示為不可信且過時。
- 架構/技術：語言 Python（僅標準函式庫）；PyPI 套件 portable-resume，pipx／pip 安裝，Windows 原生安裝支援；讀取器不呼叫來源 agent CLI、不新增網路路徑。
- 授權：Apache-2.0；README 註明與各主機廠商無隸屬關係，並列出主機驗證證據邊界（部分流程未重跑）。
- 維護狀態：stars 0、pushed 2026-09-23T08:45:36Z（2026-12-27 快照）；README 明示開發已移至 aa22396584/resume-skills（另有 GitLab／Codeberg 鏡像），本 repo 為舊位置。
- 優點：來源唯讀、離線運作；安全不變量與證據邊界寫得明確；跨主機覆蓋廣。
- 限制/風險：復原文字僅盡力遮蔽、非完整 DLP，交接內容可能含敏感資訊需人工檢視；部分主機流程驗證未重跑（README 自述）；開發主線已遷移，追蹤更新需看新 repo。
- 通用適用場景：在不同 coding agent 之間交接工作上下文、或開新 session 前匯入舊歷史的情境。

## zhaoxuya520/reverse-skill
- 連結：https://github.com/zhaoxuya520/reverse-skill（fork：https://github.com/ychu-git/reverse-skill）
- 來源：ychu-fork｜深度：README 已讀
- 定位：逆向工程／授權滲透測試／安全研究的技能路由包，以 AI 路由加按需工具鏈自舉。
- 主要功能：依任務（APK、二進位、前端 JS 加密、CTF、滲透目標）路由到對應方法論技能；44 條路由規則、45 個核心技能模組（README 自述）；case 初始化與授權範圍確認後才執行；證據鏈與報告、field-journal 經驗累積；路由迴歸測試與供應鏈釘選檢查。
- 架構/技術：語言 PowerShell；技能包型態，clone 後依平台刷新工具索引，支援 Claude Code、Kiro、Cursor、Cline、OpenCode 等；前置需求含 Java／JDK（jadx、apktool）、Node.js 22.12+、Python 3.x；另有 Kali 與 Docker 全包選項；工具按需下載安裝。
- 授權：MIT；README 附免責聲明與安裝下載安全文件連結。
- 維護狀態：stars 0、pushed 2026-09-22T06:43:21Z（2026-12-27 快照；sources 含 ychu-fork 且 stars=0，為 fork 快照值、不代表上游熱度）。
- 優點：路由與授權範圍前置檢查的流程設計；跨平台 CI 與迴歸案例；工具索引自動偵測。
- 限制/風險：屬攻擊性安全工具集，README 明定僅限合法研究、教育、CTF 與已授權系統，未授權存取與利用為禁止事項，法律責任在使用端；按需下載工具鏈涉及供應鏈信任，README 有專門安全文件需先讀。
- 通用適用場景：授權範圍內的逆向分析、CTF 與滲透測試工作流程情境。

## 相關筆記

- [[notes/ai-tools/repo-analysis-2026-12-27-overview|273 領 REPO 通用詳細解析總覽（2026-12-27 快照）]]
