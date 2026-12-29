---
name: paper-writing
description: "依可追溯的研究主張撰寫與修訂論文，從圖表、失敗案例與關鍵對照建立主線。適用於 /write-paper、摘要、introduction、method、experiments、conclusion、學術英文潤色、LaTeX 和 rebuttal。只有原始實驗、尚待找出反直覺發現時先用 result-analysis。"
license: MIT
compatibility: Works with Claude Code, ChatGPT/Codex CLI, and Gemini CLI.
metadata:
  author: research-skills
  version: "1.1.0"
---

# Paper Writing Skill

## 從證據建立主線

先問讀者在什麼條件下會因此改變判斷。找出系統成功或失敗的關鍵比較，讓讀者能從圖表自行檢查這個判斷。

| 收到的材料 | 寫作起點 |
|---|---|
| 原始結果、消融表，或「幫我從實驗找故事」 | 先用 [/analyze-results](../result-analysis/SKILL.md) 檢查全部可用結果。保留落敗、無差異、未完成的比較與事後挑選的切片。 |
| 已分析的實驗或論文草稿 | 讀[交接護照](../shared/handoff-schema.md)與[主張卡](../shared/claim-card.md)。若沒有卡，可依現有材料整理，缺證據處標待查，避免重跑已核實的分析。 |
| 研究構想、預期結果或未完成實驗 | 寫研究問題、條件式預測與分析計畫。將未跑的比較留在草稿註解，交回 [experiment-design](../experiment-design/SKILL.md)。 |
| 理論稿或局部文字潤色 | 理論稿對應定理、假設、反例與證明。局部修訂保留原意和證據範圍，遇到無依據的推論才提示缺口。 |

### 主張到圖表

起草前為每個核心主張做一行內部索引。例見[從反轉結果到論文段落](references/advanced-techniques.md)。

| ID | 讀者原有依據與預期 | 同約束最強基準 B*、觀察與來源 | 可排除與仍成立的解釋 | 反例、適用範圍、改變的決策 | 正文位置 |
|---|---|---|---|---|---|
| C1 | 文獻或事前紀錄，缺則註明 | 設定、差值、單位、不確定性、表格格位或 run | 哪個干預能區辨兩者 | 何時該改做法、何時保留基準 | 圖號、段落、結論句 |

主張卡的裁決與交接護照的驗證狀態分開記錄。只有 `supported` 且通過對應檢查（`VERIFIED`）的精確命題可寫成結論。`scope_limited` 要另立窄版主張再驗。`contradicted` 的原句須撤回，若要主張反向效果也要另行核對。未驗證或過時的材料留作草稿註解。

1. 先寫結果段及圖說，列出支持主張的比較與最強反例，再寫解釋。若機制仍待驗證，正文說明已觀察到的限制，將機制和可推翻它的測試放入討論。
2. 把讀者有理由預期的結果與實際觀察併列。研究者自己的預期要註明來源，事後發現保留探索性標記。無從核實既有預期時直接陳述發現。
3. 回到 Introduction 說明為何此差異改變既有選擇，再寫標題與摘要。標題、摘要、圖說與結論共享同一比較對象與適用條件。若證據不足以改變選擇，寫清楚仍未知之處。
4. 交給審稿時附索引、護照、Gate B 判定與最可能改變判斷的下一個實驗。索引與驗證標籤保留在工作文件，論文用自然語句表達限制。

---

## 寫作鐵律

以文章類型與投稿規定調整形式。以下檢查著重讀者能驗證什麼。

### 鐵律 1：30 秒法則

把 30 秒當作快速閱讀測試。只看標題、摘要、首圖和主表，讀者能否說出問題、關鍵比較、結論及限制？如果完整論文裡最大的反例會改變第一印象，就把它移到主結果旁。

詳見 `references/writing-philosophy.md`。

### 鐵律 2：禁用花俏詞

以具體差異和證據取代空泛的 novel、groundbreaking、dramatically 或 clearly。保留有明確技術意義的詞組，例如 novel view synthesis。

| 禁用 | 替代 |
|------|------|
| novel approach | we propose X, which differs from prior work in... |
| dramatically improves | improves by X% (from Y to Z) |
| clearly shows | Table 1 shows / as shown in Figure 2 |
| our groundbreaking method | our method / the proposed method |

### 鐵律 3：One Paragraph = One Message

用 topic sentence 說明讀者要判斷什麼，再提供該判斷需要的證據與限制。段落跨兩個獨立問題時拆分，銜接句留給讀者真的需要提示的轉折。

### 鐵律 4：Motivation-First Method

交代設計要解的問題。事後從實驗推測的原因留給結果或討論，不回填成當初的動機。

```
❌ We use a transformer encoder to process the input features.

✅ Since the input features exhibit long-range dependencies that
   convolutional architectures struggle to capture (Table 2),
   we adopt a transformer encoder to model global interactions.
```


### 鐵律 5：數字說話

實證比較交代同條件下的兩個數值、單位、方向與不確定性。例句 "At the same latency budget, mAP rose from 75.1% to 78.3% (+3.2 percentage points)." 相對增幅另列分母。若差異無法分辨，在表中標明不確定性，避免靠粗體暗示勝負。

### 鐵律 6：圖表自解釋

每張圖和每個表格必須有完整 caption（不看正文也能理解）、軸標籤清晰、顏色對色盲友善、列印成黑白後仍然可讀。

### 鐵律 7：去除 LLM 痕跡

論文不能有「模板化生成」的氣味：Introduction 不可一兩段硬切到方法；Method 不可用未定義符號和零碎公式堆砌；不要濫用 bullet、粗體、冗長模組名、不必要的演算法偽代碼、空泛副詞或過度宣稱；Related Work 的文字必須與 citation 精準匹配；Appendix 也要維持主文同等品質。

每次改稿都必須套用 `../shared/human-academic-writing.md` 的檢查清單。

### 鐵律 8：修辭與證據對齊

鐵律 2 管的是詞彙，本條管的是主張強度。每個 claim 的語氣強度必須與證據強度一致：novelty stance 有文獻對照與實驗支持才可肯定；scope 主張不得超出 evaluated settings；evidence framing 必須忠於表格數字；貢獻凸顯不得誇大。理由有二：

- **這是誠信底線**：受控實驗中的 AI reviewer 已被實證對 evidence framing 與 novelty stance 系統性敏感（arXiv:2608.08975），刻意利用這種敏感性推高分數＝rhetorical reward hacking＝誠信違規（見 `../shared/research-integrity-checklist.md` 模式 8）。
- **修辭通脹可能反噬**：同一研究顯示其影響是選擇性、配置相依、且有時適得其反（sometimes counterproductive）；AI reviewer 對原稿初始評分高的論文，改寫後分數傾向下降（論文註明此為描述性模式，可能部分反映 scale bounds 與 regression to the mean），反覆潤色的增益亦遞減——修辭不改變科學內容，只累積風險。

注意：AI reviewer 可能懲罰科學上適當的謹慎寫法。正解不是把語氣加強，而是「精確陳述＋把證據寫顯式」——把支持 claim 的比較與數字明確寫進正文。六維度自審清單見 `../shared/rhetorical-robustness.md`。

---

## 核心 4 步驟流程

全文改稿依序執行。單段潤稿可只回傳修訂文字及關鍵疑點。沒有初稿時，從主張索引檢查論證缺口。

### 步驟 1：批判性自審（繁體中文輸出）

以最嚴格的 reviewer 角度檢查草稿，輸出格式：

```
## 批判性自審報告

### 整體結構評估
- [ ] 故事線是否清晰連貫？
- [ ] 每個 section 之間的邏輯銜接是否自然？
- [ ] 貢獻是否在 Introduction 中清楚列出？

### 逐段檢查

#### [Section 名稱]
**段落 1（第 X-Y 行）**
- 📋 Topic sentence: [摘錄]
- ✅ 優點: [具體說明]
- ❌ 問題: [具體說明]
- 🔧 建議: [具體修改方向]

### 致命問題（可能導致直接拒稿）
1. [問題描述與所在位置]

### 重大問題（會被 reviewer 明確指出）
1. [問題描述與所在位置]

### 次要問題（影響閱讀體驗）
1. [問題描述與所在位置]
```

**自審檢查清單**：

結構層面：標題精確反映貢獻？Abstract 涵蓋問題、做法、發現與適用範圍（`references/abstract.md`）？Introduction 建立可查的預期與研究問題（`references/introduction.md`）？Related Work 按主題分組（`references/related-work.md`）？Method 包含 Overview → Details → Justification（`references/method.md`）？Experiments 包含 Setup → Main → Ablation → Analysis（`references/experiments.md`）？Conclusion 包含 Summary → Limitations → Future Work（`references/conclusion.md`）？

寫作層面（`references/writing-philosophy.md`、`references/flow-and-clarity.md`）：是否違反 30 秒法則？是否使用禁用詞彙？是否每段只有一個訊息？是否遵循 Motivation-First？

技術層面：數學符號是否一致（`references/notation-conventions.md`）？所有變數在首次出現時定義？實驗設定完整到可以重現？實證主張能追溯到實驗、理論主張能追溯到證明嗎？

LLM 痕跡層面（`../shared/human-academic-writing.md`）：是否有模板化 Introduction、零碎公式、不必要偽代碼、bullet/粗體濫用、冗長模組名、空泛副詞、Method 中過早比較 baseline、重心被局部需求帶偏、引用與文字不匹配、Appendix 品質下降？

修辭校準層面（`../shared/rhetorical-robustness.md`）：novelty stance 是否有文獻與實驗支持？scope 主張是否超出 evaluated settings？比較性敘述是否與表格數字一致？貢獻凸顯是否誇大？是否用修辭遮掩證據缺口？

理解骨架層面（`../shared/research-pedagogy-playbook.md`）：Method 是否先交代 black box？Experiments 是否檢查 metric 與 claim 對應？Related Work 是否能放進清楚概念圖？讀者可能的困惑是否被預先回答？

### 步驟 2：判斷主張能寫到哪裡（繁體中文輸出）

逐一分開回答下列問題。即使文筆與圖表非常完整，兩項判斷仍需各自的理由。

- **條件科學價值**。假設主張在宣告範圍內成立，與最接近的前作和同約束 B* 相比，讀者多知道什麼？是否改變某個方法的取捨、可行條件、評估方法或理論預測？
- **可信度**。哪個具體比較能排除最簡單的替代解釋？是否還有預算、選樣、未調校基準或指標錯置可以解釋結果？明列最可疑的一筆證據及推翻主張的條件。

| 判讀 | 寫作行動 |
|---|---|
| 有決策價值，證據充分 | 把關鍵差異與邊界放在摘要、首圖或主表，保留能翻案的例外。 |
| 有決策價值，證據不足 | 保留研究問題，只寫可核實的觀察。提出最能區分解釋的實驗，避免把推測當貢獻。 |
| 已驗證，對現有做法影響有限 | 準確描述重現、成本、工程收益或適用邊界。若同等調校消除優勢，刪除優越性宣稱。 |
| 兩者都弱或未知 | 交代未解問題、證據缺口與可寫段落，優先重查最接近的工作及量測。 |

只有在需要模擬審稿時才轉交 [paper-review](../paper-review/SKILL.md)。不要把文字修改換算成接收機率或獎項。

### 步驟 3：要點精煉（繁體中文輸出）

```
## 改進要點清單

### 🔴 必須修改（影響結論）
1. **[問題標題]**
   - 位置: Section X, 第 Y 段
   - 問題: [具體描述]
   - 修改前: "[引用原文]"
   - 修改後: "[建議文字]"

### 🟡 強烈建議（改善可驗證性）
1. **[問題標題]**
   - 位置: Section X, 第 Y 段
   - 修改方案: [具體步驟]

### 🟢 錦上添花（微幅提升）
1. **[問題標題]**: [具體描述]
```

### 步驟 4：LaTeX 生成（英文輸出）

輸出可直接插入目標檔案的英文 LaTeX。若需要交代修改，另附繁中變更紀錄，說明段落、主張 ID、前後差異及理由。保留既有引用鍵與交叉引用，核對圖表數字、分母和百分點。

依需求使用[通用](templates/general-skeleton.tex)、[ACL](templates/acl-skeleton.tex)、[ICLR](templates/iclr-skeleton.tex) 或 [NeurIPS](templates/neurips-skeleton.tex) 骨架，搭配[圖表與演算法寫法](references/latex-best-practices.md)。以目標年份官方格式為準，將主張索引留在工作檔，定稿前移除待填註記。

---

## 章節專項指南

| 章節 | Reference File | 核心原則 |
|------|---------------|---------|
| Abstract | `references/abstract.md` | 問題、做法、關鍵比較、適用範圍 |
| Introduction | `references/introduction.md` | 可信預期、研究問題、比較與貢獻 |
| Related Work | `references/related-work.md` | 按主題分組，做差異化比較 |
| Method | `references/method.md` | Overview → Details → Justification |
| Experiments | `references/experiments.md` | Setup → Main → Ablation → Analysis |
| Conclusion | `references/conclusion.md` | Summary → Limitations → Future Work |
| 寫作哲學 | `references/writing-philosophy.md` | 鐵律、禁忌、段落結構 |
| 邏輯與清晰度 | `references/flow-and-clarity.md` | 邏輯驗證、連貫性、轉換 |
| 去除 LLM 痕跡 | `../shared/human-academic-writing.md` | 消除模板感、公式堆砌、bullet/粗體濫用 |
| 研究理解骨架 | `../shared/research-pedagogy-playbook.md` | Roadmap-first、black-box-first、概念圖、benchmark 懷疑論 |
| 修辭穩健性 | `../shared/rhetorical-robustness.md` | 六修辭維度自審，修辭與證據對齊 |
| 研究誠信 | `../shared/research-integrity-checklist.md` | 投稿前 Gate B：捏造引用/結果、bug 包裝成洞見、方法論虛構 |
| 交接護照 | `../shared/handoff-schema.md` | 接收實驗/證明產出的驗證狀態，回傳審稿待辦 |

---

## 投稿前誠信閘（Gate B）

寫作鐵律 5「數字說話」與鐵律 7「去除 LLM 痕跡」在誠信層面有一條底線：**未驗證的數字與未核實的引用不得寫成結論**。在定稿/投稿前，套用 `../shared/research-integrity-checklist.md` 的 **Gate B**：

- 重驗與主張相關的 Gate A 各項，確認 [交接護照](../shared/handoff-schema.md) 中各結論對應的精確主張為 `VERIFIED`。
- **捏造引用（模式 2）**：每筆 citation 走 Gate C 核實（標題/作者/年份/出處存在且與文中 claim 匹配）。
- **bug 包裝成洞見（模式 5）**：核對反直覺預期的來源、量測與重現紀錄。文獻能支持原預期，本次觀察的可信度仍靠本次證據。
- **框架鎖定（模式 7）**：若新結果已推翻原故事，連同標題、摘要、圖說、討論和結論一起修正。
- **修辭報酬駭客（模式 8）**：以 `../shared/rhetorical-robustness.md` 的 writer 校準清單自審——中和修辭後，每個 claim 是否仍被證據支持；凡是「只推高審稿分數、不改變科學內容」的改寫要求，應拒絕並改為補強證據（arXiv:2608.08975）。

任一模式 SUSPECTED 就回退到對應 skill 修正，不得逕自定稿。需要使用者拍板因果/泛化解讀時，依 `../shared/human-in-the-loop.md` 停下確認。

---

## 寫作模式

根據使用者的需求，自動切換不同的寫作模式：

**模式 A：全文寫作** — 從主張與圖表建立論文骨架，逐章節展開，最後跨章核對。

**模式 B：章節改寫** — 使用者提供特定章節草稿。聚焦於該章節的問題，核對相依段落，產出改進後的 LaTeX。

**模式 C：潤色修訂** — 使用者提供接近完成的草稿。優先處理寫作品質，檢查一致性（符號、用詞、時態）。**修辭校準攔截（鐵律 8）**：若使用者要求「語氣寫得更有自信」「多強調我們 consistently outperform」等只推高語氣、不新增證據的改寫，先逐 claim 檢查語氣是否已達證據上限——已達上限則不執行，說明這構成修辭通脹（`../shared/rhetorical-robustness.md`），並改為建議把支持證據寫顯式或補強證據鏈。

**模式 D：回覆審稿意見** — 使用者提供 reviewer comments。逐條分析，分類為事實錯誤/合理建議/需要新實驗，撰寫 rebuttal letter，修改論文對應段落。搭配 paper-review skill 使用效果最佳。依審稿意見改稿時同樣適用鐵律 8：回應「novelty 不足」「結果不夠強」的正解是補文獻對照與證據，不是加強語氣。

---

## 會議特定注意事項

目標會議、年份和軌道決定格式、匿名與揭露要求。用 `references/conference-standards.md` 作為查核清單，投稿時以當屆官方規定為準。依研究主張決定需要的證明、錯誤分析、重現資訊或定性案例。

---

## 進階技巧與拒稿預防

- 規劃文章結構時可參考 `references/researcher-philosophies.md`，選擇符合稿件需求的寫法。
- 如何回應 "incremental" / "limited novelty" / "insufficient experiments" 質疑，見 `references/advanced-techniques.md`。
- Top 10 拒稿原因與提交前自我檢查問題，見 `references/rejection-prevention.md`。
- 符號規範、時態規範、用詞一致性，見 `references/notation-conventions.md`。
- 去除 LLM 痕跡與模板化寫法，見 `../shared/human-academic-writing.md`。

---

## 與其他技能的協作

| 技能 | 協作方式 |
|------|---------|
| paper-reading | 閱讀相關論文，提取寫作風格和結構參考 |
| literature-review | 查驗預期來源、最接近的前作與重複發現 |
| idea-generation | 把構想改寫成可驗證的問題與假說 |
| experiment-design | 核對預先計畫、實際執行與偏離項目 |
| result-analysis | 從完整結果找出可辯護的主張、反例與需補證據的解釋 |
| proof-writer | 核對定理的假設與證明狀態，再嵌入 Method 或 Appendix |
| paper-review | 模擬審稿 → 修改 → 再審的完整迭代週期 |

---

## 決策清單

交付改稿時附一份清單，列出使用者沒有指定、由你代為決定的事，讓使用者在往下做之前先核對。清單用繁體中文寫在回覆裡，不放進 LaTeX。

- 影響結果最大的決定排最前面。每項編號，備選方案標字母，並標出這次採用哪一個。
- 除了風格和形式，也要列出你自行補上的定義、計算方式、範圍和邊界條件。
- 使用者回「1b、3a」時，只改那幾項和受影響的內容，再說明改了什麼。
- 不影響結果的選擇不列。沒有代為決定的事，就不附清單。

例如：

- `1 主張強度：a 只寫三個資料集上的結果（採用）／b 寫成一般結論，尚缺跨領域證據`
- `2 主要 baseline：a 同延遲下最強的方法（採用）／b 前作使用的 baseline`

選項若會讓主張超出證據，要註明還缺什麼。缺的證據補齊之前，不改寫成那個選項。

---

## 輸出語言規範

| 步驟 | 語言 |
|------|------|
| 步驟 1-3（自審、主張判讀、要點）| 繁體中文 |
| 步驟 4（LaTeX 生成）| 英文 |
| 與使用者的討論 | 繁體中文 |

---

## 快速參考卡

### 投稿前最終檢查清單

```
□ 標題精確反映貢獻
□ Abstract 涵蓋問題、做法、發現與適用範圍
□ Introduction 清楚列出貢獻
□ Related Work 涵蓋所有重要方向
□ Method 每個選擇都有動機
□ 實證稿的關鍵比較、反例與必要消融已交代
□ Conclusion 包含 limitations
□ 所有圖表有完整 caption
□ 數學符號全文一致
□ 沒有靠修飾詞暗示新穎性或顯著性
□ 主張索引能反查每個實證結論的資料來源，以及理論結論的前提
□ 沒有 LLM 痕跡（模板化 introduction、零碎公式、濫用 bullet/粗體、不必要偽代碼）
□ Method 先交代 input/output/objective，再展開機制
□ Experiments 說明 metric 到底支撐哪個 claim
□ Related Work 的文字與 citation 逐條匹配
□ Appendix 品質不低於主文
□ 參考文獻格式正確
□ 每筆引用通過 Gate C 核實（真實存在且與 claim 匹配）
□ 所有寫入結論的數字來源為 VERIFIED（通過 Gate A/B）
□ 反直覺的預期有來源，探索性結果與獨立確認有區分
□ Novelty stance 與文獻對照一致（無語氣通脹）
□ Scope 主張不超出 evaluated settings
□ 比較性敘述與表格數字一一對應
□ 通過模式 8 修辭校準檢查（../shared/rhetorical-robustness.md）
□ 頁數符合限制
□ 匿名化完整
□ 程式碼/資料可提供
```

### 各 Section 篇幅建議（8 頁正文）

| Section | 建議頁數 | 佔比 |
|---------|---------|------|
| Introduction | 1.0-1.5 | ~15% |
| Related Work | 0.5-1.0 | ~10% |
| Method | 2.0-2.5 | ~30% |
| Experiments | 2.5-3.0 | ~35% |
| Conclusion | 0.3-0.5 | ~5% |
| Abstract | ~15 行 | N/A |
