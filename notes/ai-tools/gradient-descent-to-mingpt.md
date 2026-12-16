---
title: 從梯度下降到 minGPT：讀原始碼學 Transformer
type: method
aliases: []
categories: [ai-tech, ai-tools, method]
sources:
  - title: minGPT README
    url: https://raw.githubusercontent.com/karpathy/minGPT/master/README.md
    accessed: 2026-12-16
    type: other
  - title: karpathy/minGPT
    url: https://github.com/karpathy/minGPT
    accessed: 2026-12-16
    type: other
  - title: karpathy/micrograd
    url: https://github.com/karpathy/micrograd
    accessed: 2026-12-16
    type: other
  - title: Neural Networks Zero to Hero
    url: https://karpathy.ai/zero-to-hero.html
    accessed: 2026-12-16
    type: other
  - title: karpathy/nanoGPT
    url: https://github.com/karpathy/nanoGPT
    accessed: 2026-12-16
    type: other
reviewed:
  by: AI 團隊交叉查核（Claude、ChatGPT）
  at: 2026-12-16
status: active
stale_after: 2027-12-16
lang: zh-TW
---

# 從梯度下降到 minGPT：讀原始碼學 Transformer

這頁教一條路：先懂梯度如何算，再讀懂最小 GPT 如何被訓練。minGPT 是教學標本，不是生產實作；骨架不變、配方已變。讀 repo 方法見 [[ai-github-handbook]]，工具脈絡見 [[mcp-skill-tools-summary]]。

## 第一段：梯度下降與反傳遞

訓練把「模型多錯」壓成一個純量 loss；梯度 ∇θL 指向 loss 上升最快的方向，更新式 θ ← θ − η·∇θL，η 是學習率。精確表述要加條件：梯度只是方向與敏感度，步長由學習率與 optimizer 決定，Adam 還會逐參數重縮放；mini-batch 梯度是噪聲估計，**不保證每一步 loss 都下降**；非凸問題只保證在條件下往下坡走，不保證全域最佳。

反傳遞不是另一套數學，而是有系統地套用連鎖律：前向算 loss 並快取中間值，反向由 dL/dL=1 出發，依反拓撲順序把上游梯度乘上本地導數；同一變數被多處使用時，各路徑貢獻**相加**。它就是反向模式自動微分：對單一純量目標，反向模式一次遍歷算出大量參數梯度，成本與前向同階、取決於計算圖運算量，而非逐參數各跑一趟。代價是快取 activation 吃記憶體，這是訓練比推論耗資源的主因之一。

誤解先拆：loss 下降不等於學會（可能過擬合，要看驗證集）；梯度消失／爆炸多半是架構與初始化的數學後果，靠殘差、normalization、初始化尺度處理。落點實驗：跑 micrograd（作者以約 100 行描述的標量 autograd 教學實作，行數隨版本與計法而異），親手看 grad 如何相加。PyTorch autograd 是同一件事的放大版，訓練迴圈清零→前向→loss→backward→step 逐步對應本段，讀懂對應，trainer 就不是黑箱。

## 第二段：minGPT 閱讀路徑

minGPT 是 Karpathy 的 PyTorch GPT 教學重實作，作者以約 300 行描述其核心模型程式（行數綁定版本與計法，不作精確宣稱），三檔分工：`model.py`、`bpe.py`（文字與整數互轉）、`trainer.py`，MIT 授權。順序 model→trainer→bpe：先看形狀如何流動（embedding→blocks→attention／MLP→norm→head，causal mask 與 next-token cross-entropy），再看 loss 與 optimizer 如何接。每段用小實驗驗證：跑 chargpt 看 loss 下降、改 block_size、印 attention 形狀、把學習率調到發散。fork 的意義在改參數，不是收藏連結。

## 現況對照（2026-12-16 查證，一年回訪）

minGPT 自 2023-01 起 semi-archived，作者明言新發展看重寫版 nanoGPT；nanoGPT 的 README 已於 2025-11 更新標示 **deprecated，後繼為 nanochat**。今天要訓練或讀新碼，入口已換，但 minGPT「最小可讀」的教學價值不變。

現代差距的修正歸納（2026 年常見配方對照，非統一標準配置，各模型家族取捨不同）：learned 位置編碼換 RoPE、LayerNorm 換 RMSNorm、GELU 換 SwiGLU 類閘門 FFN、頭共享走向 GQA 以縮小 KV cache；MoE 是大模型常見選擇而非通則，MLA 是特定家族特徵。工程層另有混合精度、FlashAttention 與推論引擎。對照表加查證日期欄，配方會再變；上列是 2026 年的常見取向，不是所有模型都採用的標準配置。

## 附錄：顧問知識

Claude 分級：概念層（RoPE、閘門 FFN、頭共享動機）必須補學；工程層知道存在即可。ChatGPT 卡點拆解：形狀問題印形狀驗證、weight tying 用參數計數、初始化看 activation 分布；反向傳播講「逐節點追責」，比「誤差像水流回去」不易誤導。

## 出處與回訪

- minGPT 定位、半封存狀態與授權：repo README 原文（查證 2026-12-16）。
- micrograd 與 Zero to Hero：Karpathy 公開材料，課程由反傳遞一路建到 GPT。
- nanoGPT deprecated 與後繼 nanochat：nanoGPT README 原文確認（2025-11 更新）。
- 回訪（2027-12-16 前）：只複核現況對照段（後繼 repo 狀態、2026 年現代配方對照）；方法段耐久。
