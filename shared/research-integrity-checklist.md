# Research Integrity Checklist 研究誠信與防幻覺檢查表

## 目的

當 AI 深度參與研究流程（跑實驗、整理數據、寫方法、補引用）時，最危險的不是「明顯出錯」，而是**錯誤看起來像正確的工作**：捏造的結果和真實結果讀起來一模一樣，捏造的引用格式完全正確，被 bug 污染的數字也很「合理」。Reviewer 與作者都很難用肉眼分辨。

本檢查表把八種失敗模式轉成**人機協作流程中的攔截點（integrity gate）**：模式 1–7 改編自對「自主 AI 研究系統」失敗模式的分析，模式 8 依據對 AI 審稿修辭敏感性的受控實證研究（arXiv:2608.08975）新增。核心原則：**凡是 AI 無法從手上證據確認的 claim，就不能寫成結論**。這條原則和 `research-pedagogy-playbook.md` 的 Evidence Trail、`human-academic-writing.md` 的「每個強 claim 必須有證據」是同一件事的不同切面。

---

## 八種失敗模式

| # | 失敗模式 | 表現 | 偵測方式 |
|---|---------|------|---------|
| 1 | **實作 bug 通過 AI 自審** | off-by-one、型別轉換、靜默崩潰產生「數值合理但錯誤」的結果 | 抽查原始輸出並重算指標，核對資料切分、快取與退出狀態。成功退出只表示程式完成 |
| 2 | **捏造引用** | 引用不存在、或張冠李戴 | 對每筆 citation 用 Semantic Scholar / arXiv / DBLP 核實標題、作者、年份、場次是否存在且匹配 |
| 3 | **捏造實驗結果** | 宣稱「提升 X%」卻沒有對應的實驗紀錄 | 核對原始數字、CSV 或執行紀錄與實際 seed 數。缺件保留未知，不據此指控捏造 |
| 4 | **捷徑依賴（shortcut）** | 結果其實靠 spurious feature，而非預期的學習（如 MNIST 顏色偏差） | 要求移除可疑捷徑的 ablation；確認 baseline 有競爭力而非被故意削弱 |
| 5 | **bug 被包裝成「新洞見」** | bug 產生的異常結果，被敘事階段寫成「surprising / unexpected」的發現 | 對「surprisingly」「unexpectedly」高度警覺；查文獻是否有先例；嘗試獨立重現 |
| 6 | **方法論虛構** | Method 描述的實驗其實沒跑、或設定與實際不符 | 把每個超參（lr、batch size、epoch、preprocessing）逐一對照實際 run config；確認前處理程式碼存在 |
| 7 | **早期 frame-lock** | 早期對研究框架/方法的承諾鎖死下游，導致整條線走向錯方向 | 問：如果重來一次，研究問題會不會改變？對「為了自圓其說而回填的動機」保持警覺 |
| 8 | **修辭報酬駭客（rhetorical reward hacking）** | 在不改變科學內容下，以修辭改寫（誇大 novelty stance、放寬 scope、強化 evidence framing）推高 AI/人類審稿分數；分數上升被誤當成論文變好 | 中和修辭後逐 claim 對照證據；比較性敘述回表格重算；檢查 scope 主張是否超出 evaluated settings；警覺「內容沒變但每輪潤色分數上升」；詳見 `rhetorical-robustness.md` |

> 模式 2、4、7 在一般流程中已有部分覆蓋（引用核實、ablation、概念圖）；本檢查表特別補足 **模式 1、3、5、6** ——也就是「數字與方法層面的幻覺」，這是輕量單檔 skill 最容易漏掉的一塊。模式 8 由 `rhetorical-robustness.md` 提供完整維度定義與防護清單。

---

## 三種判定狀態

對每個失敗模式，依手上證據判定為：

| 狀態 | 含義 | 後續行動 |
|------|------|---------|
| **CLEAR** | 有證據排除此模式 | 通過 |
| **SUSPECTED** | 出現可疑徵兆 | **攔截**，需釐清後才能繼續 |
| **INSUFFICIENT** | 缺少判定所需的證據（通常是缺 log / 原始數字） | 先找可讀取的來源，標明缺件與受影響的主張 |

**逐主張判定**。只評估適用項，不適用時註明理由。適用項有 SUSPECTED 或 INSUFFICIENT 時，對應命題不可作為已驗證結論。可繼續分析、報告可見事實、設計補驗或縮小主張後重查。若上游結果失效，沿[主張卡](claim-card.md)的依賴關係標記受影響者，保留不依賴它的發現。

---

## Integrity Gate：流程中的攔截點

本套件沒有編號階段，攔截點對應到 **skill 邊界**。每個 gate 產出一段簡短的誠信判定，寫進交接護照（見 `handoff-schema.md` 的 `verification_status` 與 `open_questions`）。

### Gate A — 實驗後誠信閘（result-analysis → paper-writing）

在[分析既有實驗](../result-analysis/SKILL.md)時，先查結果本身，再查它能否支持擬寫的命題。對反常結果提前檢查模式 5。逐項附可回查的紀錄。

```
## Integrity Gate A（主張 ID、版本與範圍）
- 模式 1 實作 bug：CLEAR / SUSPECTED / INSUFFICIENT — [依據：原始輸出抽查、獨立重算、資料切分與洩漏檢查]
- 模式 3 捏造結果：CLEAR / SUSPECTED / INSUFFICIENT — [依據：原始來源、獨立單位、排除項、配對及不確定性]
- 模式 4 捷徑依賴：CLEAR / SUSPECTED / INSUFFICIENT — [依據：同約束對照、替代解釋、實際目標與代理指標]
- 模式 5 異常解讀：CLEAR / SUSPECTED / INSUFFICIENT — [依據：評估器、反例、探索範圍、未參與挑選的確認資料]
- 模式 6 方法論虛構：CLEAR / SUSPECTED / INSUFFICIENT — [依據：實際設定、資料版本、程式與方法描述對照]
- 攔截判定：通過 / 攔截（原因）
- 尚缺的證據：[原始 CSV、wandb 連結、config 檔…]
```

可以驗證「某次探索性分析中觀察到差異」，不能因為數字可重算就標成獨立確認。若由眾多切片挑出反轉，列明選擇過程及失敗結果，凍結確認條件後再以未參與選擇的資料檢查。缺機制對照只攔截歸因，除非同一缺口也破壞效果比較。

### Gate B — 投稿前最終誠信閘（paper-writing → paper-review / 投稿）

重跑 Gate A 全部檢查，再加上引用與敘事層面：

```
## Integrity Gate B（投稿前）
- 重驗 Gate A 適用項與主張版本：…
- 模式 2 捏造引用：CLEAR / SUSPECTED / INSUFFICIENT — [依據：每筆 citation 的核實結果]
- 模式 5 bug 包裝成洞見：CLEAR / SUSPECTED / INSUFFICIENT — [依據：surprising claim 的文獻先例與重現]
- 模式 7 frame-lock：CLEAR / SUSPECTED / INSUFFICIENT — [依據：研究問題是否仍適配最終結果]
- 模式 8 修辭報酬駭客：CLEAR / SUSPECTED / INSUFFICIENT — [依據：修辭中和後 claim-證據對照、scope 與 evaluated settings 對照]
- 攔截判定：通過 / 攔截（原因）
```

> 定稿前移除、修正或補齊仍受攔截的結論。檢查標題、摘要、圖說和結論的範圍一致。審查外部稿件時，僅對可見證據作判斷。

### Gate C — 引用核實閘（literature-review / paper-writing 的 Related Work）

只要產出 citation，就逐筆核實：標題、作者、年份、出處是否真實存在且與文中 claim 匹配（呼應 `human-academic-writing.md` 第 9 條「引用與文字不匹配」）。**AI 不得在未核實的情況下生成參考文獻**。書目索引只能核對身分。要引述結論、方法或預期，另回查相應版本的原文段落、圖表或定理及其條件。只讀到摘要就限於摘要可支持的敘述。

---

## 與其他指南的關係

- **證據鏈**：本表的「INSUFFICIENT → 標為未驗證」直接落實 `research-pedagogy-playbook.md` 的 Evidence Trail。
- **寫作層面**：模式 2、5、6 在文字上的徵兆（浮誇副詞、引用不匹配、方法描述對不上）由 `human-academic-writing.md` 負責清除。
- **修辭層面**：模式 8 的六個修辭維度與 reviewer/writer 防護清單見 `rhetorical-robustness.md`（arXiv:2608.08975）。
- **交接**：每個 gate 的判定結果寫入 `handoff-schema.md` 的護照欄位，讓下游 skill 知道哪些 claim 已驗證、哪些待補。
- **人類角色**：gate 何時需要使用者介入、如何評估協作品質，見 `human-in-the-loop.md`。

---

## 最小判定模板

```
## Research Integrity Check
- 觸發 gate：A / B / C
- 模式 1 實作 bug：CLEAR / SUSPECTED / INSUFFICIENT — 依據：
- 模式 2 捏造引用：CLEAR / SUSPECTED / INSUFFICIENT — 依據：
- 模式 3 捏造結果：CLEAR / SUSPECTED / INSUFFICIENT — 依據：
- 模式 4 捷徑依賴：CLEAR / SUSPECTED / INSUFFICIENT — 依據：
- 模式 5 bug 包裝成洞見：CLEAR / SUSPECTED / INSUFFICIENT — 依據：
- 模式 6 方法論虛構：CLEAR / SUSPECTED / INSUFFICIENT — 依據：
- 模式 7 frame-lock：CLEAR / SUSPECTED / INSUFFICIENT — 依據：
- 模式 8 修辭報酬駭客：CLEAR / SUSPECTED / INSUFFICIENT — 依據：
- 整體：通過 / 攔截
- 待使用者補齊的證據：
```
