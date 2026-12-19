# Conclusion 結論寫作指南

## 核心原則

結論要回答研究結果改變了哪項判斷、在哪些條件下仍應沿用原做法，以及哪個實驗會使這個判斷改變。核對[主張卡](../../shared/claim-card.md)的原始範圍與裁決。以下方法和數字均為示意。

---

## 三段式結構

### 第 1 段：總結貢獻（Summary）

用 3-5 句話回顧論文的核心內容。注意：是**提煉重點**，不是**逐章複述**。

```latex
\section{Conclusion}
\label{sec:conclusion}

We presented SparseRecon, a coarse-to-fine framework for
high-quality 3D reconstruction from sparse input views.
On DTU with three input views, we measured a 2.29~dB PSNR
gain over RegNeRF. The largest decrease among the tested
component removals occurred when we disabled the geometry proxy.
The comparison leaves the role of proxy capacity unresolved.
```

**要點**：
- 第一句重述方法名稱和核心任務
- 第二句回顧核心 insight（不是技術細節）
- 最後一句用數字總結最重要的結果
- 不要引入任何新資訊

### 第 2 段：Limitations（限制）

**為什麼要寫 Limitations？**

1. **誠實性**：reviewer 會更尊重誠實面對限制的作者
2. **預防質疑**：主動承認限制比被 reviewer 指出要好得多
3. **範圍辨識**：指出資料、模型或預算改變時，哪些推論需要重新驗證

```latex
\paragraph{Limitations.}
Our method has several limitations.
First, the cost-volume-based geometry estimation assumes
approximate Lambertian reflectance, leading to degraded
performance on highly specular surfaces such as glass and
metal (\cref{fig:failure}a).
Second, our depth sampling strategy uses a fixed number
of hypotheses ($D = 128$), which may be insufficient for
scenes with large depth ranges.
Third, the stereo network
adds approximately 30\% overhead compared to direct
neural rendering methods.
```

**注意事項**：
- 限制必須是**真實的、具體的**
- 不要故意寫「假限制」來顯示你有想過
- 不要寫你已經解決的問題（"A limitation is X, but we address it by..."）
- 每個限制最好附帶一個可能的解決方向

### 第 3 段：Future Work（未來工作）

**好的 future work** 從 limitations 自然延伸出來：

```latex
\paragraph{Future Work.}
Several promising directions emerge from this work.
Integrating material-aware rendering~\cite{ref} could
address the specular surface limitation.
Adaptive depth sampling strategies~\cite{ref2} may
improve efficiency and quality for scenes with varying
depth complexity.
Beyond reconstruction, our coarse-to-fine geometric
reasoning framework may benefit other sparse-view tasks
such as semantic segmentation and object detection,
which we plan to explore in future work.
```

**注意事項**：
- 要具體，不要寫 "We will improve our method in the future"
- 每個方向最好引用一篇相關論文，表示可行性
- 優先說明哪個對照最能區分目前仍成立的解釋。

---

## 不要引入新資訊

結論中最常見的錯誤是引入前文沒有的新資訊：

```latex
% ❌ 引入了新的實驗結果
In conclusion, our method also works well on
indoor scenes (achieving 28.1 dB on ScanNet).

% ❌ 引入了新的方法細節
We note that adding a discriminator loss further
improves the visual quality.

% ❌ 引入了新的 claim
Our framework can be easily extended to video
reconstruction, achieving real-time performance.

% ✅ 只總結前文已有的內容
In the three-view DTU comparison, removing the geometry
proxy reduced PSNR by 2.36~dB.
```

**黃金法則**：結論中的每一句話都應該能在前文找到對應的內容。

---

## 長度建議

| 會議 | 結論建議長度 | 備註 |
|------|-----------|------|
| NeurIPS/ICML/ICLR | 0.3-0.5 頁 | 簡潔為上 |
| CVPR/ECCV | 0.3-0.5 頁 | 可以稍短 |
| ACL/EMNLP | 0.3-0.5 頁 | 通常包含 ethical considerations |
| AAAI | 0.25-0.3 頁 | 版面緊張，盡量精簡 |

**通用建議**：結論不應超過半頁。如果你寫了超過半頁，幾乎一定包含了不必要的重複或新資訊。

---

## Broader Impact（社會影響）

部分會議（如 NeurIPS）要求或鼓勵討論 broader impact：

```latex
\paragraph{Broader Impact.}
Our work on sparse-view 3D reconstruction has potential
applications in reducing the data acquisition cost for
3D content creation, making 3D capture more accessible.
However, improved reconstruction technology could also
be misused for unauthorized 3D scanning of private
spaces or for creating deepfake 3D content. We encourage
the community to develop appropriate safeguards alongside
technical advances.
```

**位置**：通常放在 Conclusion 最後，或作為獨立的 section。

---

## 完整範例

沿用[合成檢索案例](advanced-techniques.md)，保留選擇規則、反例與下一個區辨實驗。

```latex
\section{Conclusion}
\label{sec:conclusion}

For the reader we tested, the best of the two retrieval depths
under equal allocation depended on the token budget. Retrieving
twelve documents increased exact match by three percentage points
at 4,096 tokens and reduced it by five at 1,024 tokens. A developer
selecting retrieval depth by candidate recall alone would have
chosen twelve in both cases.

\paragraph{Limitations.}
The comparison covers one reader and two budgets. It cannot
locate the budget at which the ordering changes. The association
between visible evidence and answer accuracy also leaves the
role of distracting passages unresolved.

\paragraph{Future Work.}
A controlled test could replace equal spans of context with
either the missing evidence or an unrelated passage of the same
length. Similar recovery in both conditions would weaken the
explanation based on lost evidence.
```

---

## 自我檢查清單

```
□ 是否用 3-5 句話總結了核心貢獻？
□ 是否提到了最重要的數字結果？
□ 是否交代足以改變決策的限制？
□ Limitations 是否具體而非籠統？
□ 下一個實驗能否推翻目前的解釋？
□ Future work 是否從 limitations 自然延伸？
□ 是否沒有引入新資訊？
□ 總長度是否控制在半頁以內？
□ 是否需要 broader impact 段落？
```

---

*回到主文件 → `../SKILL.md`*
