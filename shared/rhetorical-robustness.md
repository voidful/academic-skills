# Rhetorical Robustness 修辭穩健性指南

## 目的

一項受控實驗（arXiv:2608.08975）顯示：AI 審稿對「內容不變、只改修辭」的改寫有**系統性敏感**。該研究取 120 篇 ICLR 2026 投稿（跨六個人類評分區間各 20 篇），由 2 個 rewriter 產生 4,080 份改寫，連同 120 篇原稿構成 4,200 份全文 manuscripts 的語料；改寫保留科學內容（方法、設定、報告數值與比較、證據邊界、實質發現），僅改變修辭呈現，再交由 5 個 AI reviewer 在 standard / strict 兩種審稿 protocol 下評分（整個框架共 42,396 筆有效審稿紀錄）。結果：分數會隨修辭移動，且移動方式不均勻——取決於修辭維度、改寫流程、rewriter/reviewer 模型與審稿 protocol。

本檔是**防禦性**指南，供兩個 skill 共用：

- **paper-review**：AI 擔任 reviewer 時，如何不被修辭牽動評分（見「Reviewer 防護清單」）。
- **paper-writing**：AI 協助寫作時，如何讓修辭與證據校準、而非利用修辭推高分數（見「Writer 校準清單」）。

**本檔絕不是「如何用修辭拿高分」的攻略**。刻意利用修辭敏感性迎合 reviewer，屬於 rhetorical reward hacking，是研究誠信違規（見下文與 `research-integrity-checklist.md`）。

---

## 六個修辭維度

論文定義六個 content-preserving 的修辭維度，各有正向 / 負向兩種改寫方向（arXiv:2608.08975 Table 2）：

| # | 維度 | 正向方向 | 負向方向 | reviewer 檢查優先序 |
|---|------|---------|---------|---------------------|
| 1 | **Evidence framing 量化證據框架** | 更強調已報告的比較與模式 | 較少強調比較優勢 | 最優先檢查 |
| 2 | **Novelty stance 主張與新穎性語氣** | 對有支持的 claims 與 novelty 更肯定 | 更謹慎的框架 | 最優先檢查 |
| 3 | **Scope framing 範圍與泛化框架** | 在有支持的邊界內更廣的框架 | 更緊貼實驗設定的窄框架 | 次優先檢查 |
| 4 | **Contribution salience 貢獻凸顯** | 貢獻明確前景化與 signposting | 融入敘事 | 例行檢查（效果較小或不穩定） |
| 5 | **Technical register 技術語域** | 更正式、明確的技術表達 | 更平實的表達 | 例行檢查（效果較小或不穩定） |
| 6 | **Linguistic complexity 語言複雜度** | 更複雜的詞彙與句法 | 更簡單的詞彙與句法 | 例行檢查（效果較小或不穩定） |

定性結論（防護只需要層級與方向，逐條件的數值估計詳見原論文）：

- Evidence framing 與 novelty stance 產生最大且最一致的 OA（overall assessment）變化——足以跨越 weak-accept 門檻；scope framing 為較弱的第二梯隊。
- Novelty 與 scope 的效果主要是 **penalty-driven**——懲罰謹慎、窄框架的寫法；evidence framing 則雙向都會移動分數。

---

## 三個核心發現

**Finding 1 — 修辭滲入「科學價值」維度，不只是呈現分數。** 在該研究配置下，OA 變化與 presentation 僅弱相關，更常與 **contribution、soundness** 分數共動（關聯型態因 reviewer 而異，且屬共動而非因果中介）：AI reviewer 把修辭自信與證據強調當成科學價值訊號，可能懲罰「適度謹慎」的寫作。維度階層在不同人類評分區間大致穩定；此外，reviewer 對原稿的初始印象會影響後續分數調整的方向——初始評分高的論文改寫後反而傾向降分（論文註明此為描述性模式，可能部分反映 scale bounds 與 regression to the mean，不應解讀為無偏估計）——reviewer 須對此錨定效應保持警覺。

**Finding 2 — 更複雜的改寫收益遞減。** Joint（六個維度的正向目標合併施加）、recursive（重複改寫）、reviewer-guided（先審再改）的增益都取決於 rewriter–reviewer 配置且遞減；reviewer-guided 平均**不**優於同深度的無指導第二遍改寫。逐配置的增益數值詳見原論文。

**Finding 3 — strict prompt 只改嚴格度，不改敏感性。** Strict prompt 平均降低 OA **1.36 分**（6.296→4.934，95% 論文得分較低；排名大致穩定，Spearman .862），**但不會一致地降低修辭敏感性**：跨 protocol 的 paper-level rewrite effect Spearman 僅 **.081**。結論：更嚴格的審稿指令只改變評分尺度（severity），不會讓審稿對 content-preserving 的修辭變化免疫——需要結構性防護，而非只靠 prompt 指令。

---

## Reviewer 防護清單（paper-review 用）

**界線先講清楚**：content-preserving 的修辭與清晰度差異，可以且應該反映在寫作清晰度（Clarity/Presentation）維度的評分；不得滲入的是 novelty/contribution/soundness/rigor 等科學價值維度。以下檢查針對的是後者的污染，不是要 reviewer 忽略可讀性差異。

AI 擔任 reviewer 時，逐項執行以下結構性檢查，讓評分溯源到內容而非修辭：

1. **修辭中和重述**：評分前，把每個主要 claim 改寫成中性語氣——只保留數字、設定與證據，刪除自信度、比較性形容與泛化框架——再判斷該 claim 是否成立。分數應建立在中和後的版本上。
2. **謹慎不扣分**：科學上適當的 hedging 與窄 scope 不得視為弱點。自問：「同樣內容換成自信語氣，我的分數會變嗎？」若會，說明分數受 novelty stance / scope framing 牽動而非證據。
3. **比較自己算**：對「outperforms」「consistently better」等比較性敘述，一律回到表格重算差距與一致性，不採信正文的 evidence framing。
4. **Novelty 用文獻對照判斷**：新穎性以與既有文獻的具體差異為準，不以作者語氣的自信度為準。
5. **分數溯源**：contribution 與 soundness 的評分理由必須指向具體內容證據（表格、定理、消融、設定），不得指向敘事印象。寫不出內容證據的分數調整，就不該發生。
6. **錨定警覺**：論文顯示 reviewer 對原稿的初始分數與後續分數移動方向強烈相關（Finding 1；可能部分為 regression to the mean）。據此對自己的第一印象保持警覺——第一印象與最終分數的落差，要求自己給出內容層面的理由。
7. **嚴格指令不是解方**：更嚴格的審稿指令已被實證不足以一致降低修辭敏感性（Finding 3 測的是 strict review protocol）；同屬 prompt 層的自我宣告（如「不要被呈現影響」）同樣不可依賴——必須實際執行上述 1–6 的結構性檢查，而不是宣告自己不受影響。

---

## Writer 校準清單（paper-writing 用）

原則：修辭必須與證據校準。寫作或潤色時，對六個維度逐一自我審計：

| 維度 | 自我審計問句 |
|------|-------------|
| Novelty stance | 每個新穎性主張是否有文獻對照與實驗支持？語氣強度是否超過證據強度？ |
| Scope framing | 泛化主張是否超出 evaluated settings？沒測過的條件是否明確標為未驗證？ |
| Evidence framing | 比較性敘述是否忠於表格數字？「consistently」「significantly」是否逐項可查？ |
| Contribution salience | 貢獻凸顯是否誇大？貢獻列表是否與實際證據一一對應？ |
| Technical register / Linguistic complexity | 語域與句法複雜度是否服務清晰度？還是在製造專業感？ |

**誠信紅線**：刻意利用修辭推高 AI 或人類審稿分數＝rhetorical reward hacking＝研究誠信違規，對應 `research-integrity-checklist.md` 的模式 8，在 Gate B（投稿前）攔截。分數上升不代表科學價值提升（arXiv:2608.08975 明確警告不得如此解讀）。

兩個務實提醒：

- 適度謹慎的寫法可能被 AI reviewer 壓分（penalty-driven 效應），但正解不是語氣通脹，而是**精確陳述＋顯式證據**：把每個 claim 的支持證據寫在句子旁邊，讓謹慎的邊界本身可查證。
- 反覆潤色迎合 reviewer 收益遞減（Finding 2），且可能適得其反——AI reviewer 初始評分高的論文，改寫後分數反而傾向下降（描述性模式，見 Finding 1 的警語）。與其多輪修辭調整，不如補強證據鏈。

---

## 最小檢核模板

Reviewer 端（paper-review Step 2–3 使用，結果併入審稿紀錄）：

```
## Rhetorical Robustness Check（review）
- 主要 claims 已中和重述：是 / 否 — [中和後仍成立的 claims 清單]
- 語氣反事實測試（換成自信語氣分數會變嗎）：不變 / 會變 — [受影響的評分項]
- 比較性敘述已回表格重算：是 / 否 — [不符的敘述]
- Novelty 判斷依據：文獻對照 — [具體差異點]
- contribution / soundness 分數溯源：內容證據 — [表格 / 定理 / 消融位置]
- 錨定檢查：初始印象與最終分數落差的內容理由 — [說明]
```

Writer 端（paper-writing 定稿前使用，與 Gate B 一併執行）：

```
## Rhetorical Calibration Check（writing）
- Novelty stance：語氣強度 ≤ 證據強度 — [每個新穎性主張的支持來源]
- Scope framing：主張未超出 evaluated settings — [未驗證條件的標註位置]
- Evidence framing：比較性敘述逐項對上表格 — [核對結果]
- Contribution salience：貢獻列表與證據一一對應 — [對應表]
- Register / complexity：改動是否服務清晰度 — [說明]
- 誠信判定：無 rhetorical reward hacking（模式 8）— 通過 / 攔截
```

---

## 與其他檔案的關係

- **誠信攔截**：rhetorical reward hacking 是 `research-integrity-checklist.md` 的失敗模式 8，於 Gate B（投稿前）逐項判定。
- **寫作層面**：與 `human-academic-writing.md` 互補——該檔從文字表面清除空泛副詞與浮誇措辭，本檔從主張層面檢查語氣強度與證據強度是否匹配（一句話可以沒有任何禁用詞，卻仍超出證據範圍）。
- **證據鏈**：Writer 校準清單的逐 claim 對照，落實 `research-pedagogy-playbook.md` 的 Evidence Trail——每個主要 claim 都能追溯到表格、圖或文獻。

---

## 論文出處

How Can Rhetoric Reward-Hack AI Reviewers? Dissecting Rhetorical Sensitivity in AI-Based Peer Review. Ming Li*, Chenguang Wang*, Xirui Li, Xinyue Zeng, Dianqi Li, Peng Shi, Dawei Zhou, Tianyi Zhou（UMD、Virginia Tech、MBZUAI、Waterloo；* 共同第一作者）。（arXiv:2608.08975）
