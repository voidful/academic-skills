---
name: literature-review
description: "系統性文獻回顧、survey、Related Work 和新穎性查核。適用於 /lit-review、這個 idea 有人做過嗎、查證反直覺結果是否已有先例、找同條件強基線及相反證據。"
license: MIT
compatibility: Works with Claude Code, ChatGPT/Codex CLI, and Gemini CLI.
metadata:
  author: research-skills
  version: "1.0.0"
---

# Literature Review Skill 系統性文獻回顧

## 概述

本技能提供一套**可追溯、可驗證**的文獻回顧流程。它不只是「列一堆論文」，而是從清楚的研究問題出發，系統化地檢索、篩選、萃取、綜合，最後產出一份每個結論都能對應到具體來源、每筆引用都經過核實的文獻地圖。

它補足 `idea-generation` 中「文獻搜索驗證」較輕量的部分，並為 `paper-writing` 的 Related Work 提供可靠地基。核心立場：**寧可少而可信，不要多而幻覺**——AI 不得生成未經核實的引用。

---

## 何時用本技能 vs. idea-generation

| 需求 | 用哪個 |
|------|--------|
| 快速發想研究方向、找 gap | `idea-generation`（輕量搜索） |
| 系統盤點某主題、寫 survey、確認新穎性、準備 Related Work | **本技能** |

兩者可串接：本技能產出的已核實文獻表（通過誠信檢查表的 Gate C），透過 `../shared/handoff-schema.md` 交給 idea-generation 或 paper-writing。

---

## 四種模式

| 模式 | 名稱 | 目的 | 規模 |
|------|------|------|------|
| A | 範圍掃描（Scoping Map） | 快速建立主題的概念地圖與主要派別 | 10–30 篇 |
| B | 系統性回顧（Systematic Review） | 嚴謹、可重現、有納入/排除準則的完整 SLR | 50+ 篇 |
| C | 新穎性查核（Novelty Check） | 判定某個 idea 是否已被做過、與最近工作的差異 | 聚焦 1 個 idea |
| D | Related Work 草稿 | 為論文產出按主題分組、做差異化比較的相關工作 | 依論文需求 |

依使用者目的選模式，篇數只作規劃參考。搜尋受限時記下實際查過的範圍。若使用者提供自己的結果想找主線，先用 [/analyze-results](../result-analysis/SKILL.md) 確定比較對象，再以模式 C 核查先例。

### 模式 C：先試著推翻新穎性

把[主張卡](../shared/claim-card.md)的句子改寫為「在哪個條件下，相對哪個基線，哪項量測朝什麼方向改變」。分清兩個時間點。

1. **原本可以預期什麼**。以實驗或發現日期為界，找先前的預測、實測、反例和互相矛盾的研究。只有團隊計畫時，預期歸給團隊。若發現日期不詳，不虛構歷史共識。
2. **到今天還剩什麼新資訊**。納入之後出現的同時期工作，搜尋不同名稱的相同機制、負結果、補充材料和最有競爭力的同約束方法。逐項對比觀察、解釋與適用邊界。較晚出現的工作可以影響目前定位，不能倒推當時的預期。

記錄最可能改變結論的來源及查詢缺口，使用[先例對照表](references/synthesis-matrix.md)。若先例已解釋同一現象，就明說還需要哪一個比較才可能增加知識。找不到相似工作只報告檢索範圍。

---

## 六步流程

```
範圍界定 → 檢索 → 篩選 → 萃取 → 綜合 → 引用核實 + 交接
```

每一步的產出是下一步的輸入，全程沿著概念圖導航（見 `../shared/research-pedagogy-playbook.md`），而非只靠關鍵字堆砌。

---

### 步驟一：範圍界定（Scope）

把模糊的「我想了解 X」轉成可操作的回顧問題。

- **核心問題**：要回答什麼？（如「sparse-view 3D 重建有哪些主流方法、各自假設與失敗模式？」）
- **邊界**：時間範圍、領域、語言、要/不要哪類工作（理論 vs. 應用、特定 benchmark）。
- **納入/排除準則**（模式 B 必備）：明確寫下哪些論文算數、哪些不算，讓回顧可重現。

> 輸出：一句話回顧問題 + 納入/排除準則表。

---

### 步驟二：檢索（Search）

多來源、沿概念圖檢索，而非單一關鍵字。詳見 [references/search-protocol.md](references/search-protocol.md)。

- **多平台**：Semantic Scholar、Google Scholar、arXiv、DBLP、ACL Anthology、各領域專用庫。
- **滾雪球**：找到關鍵論文後做前向（誰引用它）/ 後向（它引用誰）/ 作者追蹤。
- **概念圖導航**：從 problem node 找直接相關、從 baseline node 前後追、從 failure mode node 找反例與負結果。
- **記錄檢索軌跡**：用了哪些查詢字串、哪些平台、各得幾筆——模式 B 必須可重現。

> 輸出：候選論文池 + 檢索軌跡紀錄。

---

### 步驟三：篩選（Screen）

把候選池依準則篩到實際要讀的集合。詳見 [references/search-protocol.md](references/search-protocol.md)。

1. **標題/摘要初篩**：依納入/排除準則快速過濾。
2. **全文複篩**：確認真的相關、設定可比。
3. **記錄淘汰原因**：每篇被排除的論文標明理由（離題、重複、無法取得全文…）。

模式 B 建議報告類 PRISMA 的數量流：找到 N 篇 → 去重後 M 篇 → 初篩留 K 篇 → 全文後納入 J 篇。

> 輸出：納入清單 + 淘汰紀錄（含原因）。

---

### 步驟四：萃取（Extract）

對每篇納入論文，抽取結構化資訊填入萃取矩陣。詳見 [references/synthesis-matrix.md](references/synthesis-matrix.md)。

最小欄位：問題設定、方法核心、關鍵假設、資料集/benchmark、主要結果、宣稱貢獻、明示限制、與其他工作的關係。

> 規則：萃取只記論文**實際寫了什麼**，不腦補。已查全文仍無記載才標「未提及」。附件缺失或只有摘要時標「不可見」，不要用合理猜測填空。

> 輸出：萃取矩陣（一列一篇）。

---

### 步驟五：綜合（Synthesize）

從矩陣中提煉出**跨論文的結構**，而不是逐篇流水帳。詳見 [references/synthesis-matrix.md](references/synthesis-matrix.md)。

- **分群**：按方法族、問題設定或假設把論文分組。
- **比較**：群與群之間、群內代表作之間做差異化比較（共識點、分歧點、trade-off）。
- **趨勢與轉折**：方法如何演進？哪個工作改變了賽道？
- **研究空白**：哪些 claim 證據薄弱、哪些設定沒人覆蓋、哪些矛盾未解——這些直接餵給 `idea-generation`。
- **Benchmark 懷疑論**：留意大家是否都在刷同一個可能被 game 的指標（見 pedagogy playbook）。

> 輸出：綜合敘事 + 分群表 + 研究空白清單。

---

### 步驟六：引用核實 + 交接（Verify & Handoff）

這是本技能最重要、最不可省的一步。

- **逐筆核實**：每筆 citation 用 Semantic Scholar / arXiv / DBLP 確認標題、作者、年份與出處，再回原文核對實際主張、條件、版本及頁碼或圖表位置。這就是 `../shared/research-integrity-checklist.md` 的 **Gate C**。
- **無法核實就標待查**：絕不把未核實的引用寫成定稿。
- **附交接護照**：依 `../shared/handoff-schema.md` 產出護照，分列 Gate C 通過與待核實項，把研究空白寫進 `open_questions`，交給下游 skill。

> 輸出：已核實文獻表 + 交接護照。

---

## 輸出格式

```
## 回顧問題與範圍
- 問題：
- 邊界 / 納入排除準則：

## 檢索與篩選
- 平台與查詢字串：
- 數量流：找到 N → 去重 M → 初篩 K → 納入 J
- 淘汰紀錄（摘要）：

## 概念圖
（problem / assumption / method / metric / baseline / claim / evidence / failure mode）

## 萃取矩陣
| 論文 | 問題設定 | 方法核心 | 假設 | 資料集 | 主要結果 | 限制 | 關係 |

## 綜合
- 分群與比較：
- 趨勢與轉折：
- 研究空白（→ idea-generation）：

## 先例對照（模式 C）
- ID、當時已有預期、相反先例、最新近似工作、同約束強基線、仍可主張的差異

## 已核實文獻表（Gate C 通過）
1. [作者] (年份). [標題]. [出處]. — 核實：✅ — 對應 claim：

## 🔖 Handoff Passport
（見 ../shared/handoff-schema.md）
```

---

## 誠信與人機協作

- **不捏造引用**：對應誠信檢查表模式 2，所有 citation 走 Gate C。
- **不腦補論文內容**：萃取只記論文實際所寫；讀不到就留白。
- **Checkpoint**：當使用者要把本回顧當成「定論」往下推時，提醒哪些空白仍是推論而非結論（見 `../shared/human-in-the-loop.md`）。

---

## 決策清單

交付回顧時附一份清單，列出使用者沒有指定、由你代為決定的事，讓使用者在往下做之前先核對。

- 影響結果最大的決定排最前面。每項編號，備選方案標字母，並標出這次採用哪一個。
- 除了風格和形式，也要列出你自行補上的定義、計算方式、範圍和邊界條件。
- 使用者回「1b、3a」時，只改那幾項和受影響的內容，再說明改了什麼。
- 不影響結果的選擇不列。沒有代為決定的事，就不附清單。

例如：

- `1 納入準則：a 只收同儕審查論文（採用）／b 加上預印本`
- `2 時間範圍：a 2022 年起（採用）／b 不限年份`

使用者改了準則或範圍，就重跑受影響的檢索與篩選，並更新數量流。

---

## 品質檢查清單

- [ ] 回顧問題具體、邊界清楚
- [ ] （模式 B）有可重現的納入/排除準則與數量流
- [ ] 至少使用 2 個檢索平台 + 滾雪球
- [ ] 萃取矩陣每欄都來自論文實際內容，區分「未提及」與「不可見」
- [ ] 綜合呈現跨論文結構，而非逐篇流水帳
- [ ] 研究空白清單可餵給 idea-generation
- [ ] 每筆引用通過 Gate C 核實，未核實者標待查
- [ ] 附上交接護照

---

## 參考資源

- [檢索與篩選協定](references/search-protocol.md)
- [萃取與綜合矩陣](references/synthesis-matrix.md)
- [研究誠信檢查表（Gate C）](../shared/research-integrity-checklist.md)
- [交接護照](../shared/handoff-schema.md)
- [人機協作檢查點](../shared/human-in-the-loop.md)
- [研究理解骨架（概念圖、benchmark 懷疑論）](../shared/research-pedagogy-playbook.md)

---

## 與其他技能的協作

| 技能 | 協作方式 |
|------|---------|
| idea-generation | 提供已核實文獻表與研究空白，強化新穎性判定 |
| paper-reading | 對回顧中的關鍵論文做深度導讀 |
| paper-writing | 模式 D 的綜合直接作為 Related Work 地基 |
| experiment-design | 研究空白與既有 baseline 設定，指引實驗規劃 |
| result-analysis | 回傳事前預期來源、最新相反先例與仍可辯護的定位 |
