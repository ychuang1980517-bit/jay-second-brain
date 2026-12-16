---
title: 蘇格拉底式 AI 家教：從 GPT-4o 示範到家教協定
type: method
aliases: []
categories: [ai-tools, method]
sources:
  - title: Should Chatbots Tutor? Dissecting That Viral AI Demo With Sal Khan and His Son
    url: https://www.edsurge.com/news/2024-06-04-should-chatbots-tutor-dissecting-that-viral-ai-demo-with-sal-khan-and-his-son
    accessed: 2026-12-16
    type: article
  - title: Retiring GPT-4o and other ChatGPT models
    url: https://help.openai.com/en/articles/20001051-retiring-gpt-4o-and-other-chatgpt-models
    accessed: 2026-12-16
    type: other
  - title: Introducing study mode in ChatGPT
    url: https://openai.com/index/chatgpt-study-mode/
    accessed: 2026-12-16
    type: article
reviewed:
  by: AI 團隊交叉查核（Claude、ChatGPT）
  at: 2026-12-16
status: active
stale_after: 2027-03-16
lang: zh-TW
---

# 蘇格拉底式 AI 家教：從 GPT-4o 示範到家教協定

2024 年廣傳的示範影片裡，Khan Academy 創辦人 Sal Khan 讓兒子用語音 AI 學三角函數，父親先下指令：不要給答案，用提問引導。這頁把示範當歷史案例，萃取可遷移的家教方法；產品現況段查證日期 2026-12-16，三個月回訪。AI 工具分工背景見 [[ai-team-free-record]]。

## 先講清三件事

**GPT-4o 已自 ChatGPT 退役，範圍要講精確。** [OpenAI Help 官方頁](https://help.openai.com/en/articles/20001051-retiring-gpt-4o-and-other-chatgpt-models)（查證 2026-12-16）載明：GPT-4o 於 2026-02-13 自 ChatGPT 退役；API 不在此退役範圍，官方稱該等模型繼續在 API 提供，未來 API 退役會另行預告；Custom GPTs 僅 ChatGPT Business、Enterprise 與 Edu 客戶保留 GPT-4o 至 2026-04-03，其後在所有方案全面退役（指 ChatGPT 內）。Voice 使用的是相近但不同的模型，不受此次退役影響。原示範無法以同一模型在 ChatGPT 原樣重現，只能用現行語音與學習模式執行同樣的引導流程。

**示範情境要連同自述一起看。** EdSurge 訪談中 Sal Khan 自述：兒子七年級已修過微積分、知道斜邊是什麼，並說讓他表現得像不知道斜邊，會讓示範更好，因為 AI 因此有機會糾正他；EdSurge 亦註明當時該功能層級尚未開放一般使用者。批評者指出示範題是單一圖形、單一數值的操作型問題，概念型問題與低動機學生才是難題。

**成效證據要分級。** 示範影片證明「介面能這樣互動」，不證明學習成效；產品宣稱次之；同儕審查的隨機對照研究才是成效證據，且結論通常附條件（題型、學生程度、是否有教師在場）。引用任何「AI 家教有效」說法前，先問它屬於哪一級。

## 方法：蘇格拉底式家教協定

耐久原則不綁模型：不直接給答案、一次問一個問題、答錯時指出哪一步錯並給最小提示、最後由學生自己說出結論。可直接用的開場指令是：「你不要給我答案；一次問我一個問題；我答錯時指出哪一步錯、給提示就好；最後要我自己講出結論，並出一題同型題讓我獨立做。」

家長／教師檢查清單（以下五步是本頁建議，非來源結論）：

1. 開始前確認題型適合引導（操作型與概念型分開；概念型先給教材段落再提問）。
2. AI 給錯提示時，要求它引用教材或逐步驗算，不接受「相信我」。
3. AI 直接洩答案時，重下指令並換一題同型題，不讓學生抄結論交差。
4. 結束時學生口頭複述解法；複述不出來，視為未學會。
5. 動機與專注由人在場負責，AI 是助教不是替代教師。

風險邊界放在主文先講：蘇格拉底式連續提問對有基礎、願意回答的學生較合適；對概念全然陌生（零基礎）或低動機學生，連續被反問可能變成挫折來源，應先講解、給範例，再進入引導提問，動機與專注仍需人在場負責。

OpenAI 的 Study Mode 把同一原則產品化：蘇格拉底式提問、鷹架式回應、依程度個人化，官方同時承認行為可能不一致、會犯錯。入口名稱與方案範圍會變，寫操作前查官方現行頁；協定本身換任何模型都成立。

## 附錄：顧問知識

Claude 顧問的邊界提醒已併入主文風險段。耐久的是提問結構與檢查清單，依賴模型行為的部分（如學習模式的系統指令強度）會隨改版變動，公開頁應把兩者分開標示。ChatGPT 顧問建議現況段與方法段用不同回訪節奏：現況約一個月、方法約半年；本頁整體以三個月為準，兼顧兩者。

看 AI 示範的批判清單也值得留：學生背景與示範情境是否揭露、題型是否挑過、功能是否已開放、剪輯是否隱藏失敗與延遲。四問過不了，示範只能當廣告看。

## 出處與回訪

- 示範身分、Khan 訪談自述與批評：[EdSurge 報導](https://www.edsurge.com/news/2024-06-04-should-chatbots-tutor-dissecting-that-viral-ai-demo-with-sal-khan-and-his-son)（2024-06-04）。
- GPT-4o 退役日期與範圍（ChatGPT、API 例外、Custom GPTs 工作區範圍）：[OpenAI Help Center 官方頁](https://help.openai.com/en/articles/20001051-retiring-gpt-4o-and-other-chatgpt-models)（查證 2026-12-16）。
- Study Mode 設計原則：OpenAI 官方介紹。
- 回訪（2027-03-16 前）：現行語音與學習模式入口、方案範圍、模型名稱；家教協定不需隨產品改版重寫。
