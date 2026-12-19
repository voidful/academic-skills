# Experiments 實驗撰寫指南

## 核心原則

每個實證主張對應到能支持或推翻它的比較。可以依 Setup → Main Results → Ablation Study → Analysis 組織，若核心是反轉或失效條件，把對照與反例一起放在主結果。

每段先寫可回答的問題。交代比較條件與資料來源，接著報告效應量、方向及不確定性，最後說明這排除了哪種解釋、還剩哪種解釋。逐段回查[主張卡](../../shared/claim-card.md)。圖表安排範例見[檢索案例](advanced-techniques.md)。以下 LaTeX、數字與引用鍵一律為寫法示例，不是可引用的研究結果。

Experiments 也要避免模板化寫法。不要用大量 bullet 和粗體堆出「看起來很完整」的實驗章節；每段文字都應該解釋一個趨勢、回答一個實驗問題，或承認一個限制。主結果若推翻原先的 motivation，誠實交代原預測、觀察與後續探索，回頭修正 Introduction。

---

## 四段式結構

### 第 1 段：Experimental Setup

#### 必須包含的資訊

```latex
\subsection{Experimental Setup}
\label{sec:setup}

\paragraph{Datasets.}
% 列出所有使用的資料集，每個都要說明：
% - 資料集名稱與引用
% - 規模（圖片數、場景數等）
% - 訓練/驗證/測試分割方式
% - 為什麼選這個資料集
We evaluate on three standard benchmarks:
(1)~\textbf{DTU}~\cite{dtu} (124 scenes, ...),
(2)~\textbf{BlendedMVS}~\cite{blendedmvs} (113 scenes, ...),
and (3)~\textbf{Tanks\&Temples}~\cite{tnt} (21 scenes, ...).
We follow the standard training/test split of [ref].

\paragraph{Baselines.}
% 列出所有比較的 baseline
% - 每個 baseline 的引用
% - 簡述方法類型
% - 結果來源（原論文 or 自己跑的）
We compare against X recent methods spanning two families:
regression-based approaches (PixelNeRF~\cite{pixelnerf},
MVSNeRF~\cite{mvsnerf}, ...) and generative approaches
(SparseFusion~\cite{sparsefusion}, ...).
All baseline results are reproduced using official code
with default hyperparameters, except [X] where we report
numbers from the original paper.

\paragraph{Metrics.}
% 列出所有使用的指標
% - 指標的全名與縮寫
% - 每個指標衡量什麼
We report PSNR, SSIM~\cite{ssim}, and
LPIPS~\cite{lpips} for image quality evaluation.
Higher is better for PSNR and SSIM; lower is better
for LPIPS.

\paragraph{Implementation Details.}
% 可重現性的關鍵
% - 框架（PyTorch版本）
% - 優化器、學習率、排程
% - 訓練 epoch 數
% - batch size
% - 硬體環境
% - 訓練時間
Our method is implemented in PyTorch 2.0. We train for
100K iterations using Adam~\cite{adam} with a learning
rate of $5 \times 10^{-4}$, decayed by 0.5 every 25K
iterations. Training takes approximately 8 hours on a
single NVIDIA A100 GPU. Detailed hyperparameters are
provided in the supplementary material.
```

#### 常見遺漏

| 遺漏項目 | Reviewer 反應 |
|---------|-------------|
| 資料集分割方式 | "How was the data split?" |
| Baseline 結果來源 | "Were baselines re-run or taken from papers?" |
| 訓練超參數 | "Cannot reproduce" |
| 硬體資訊 | "What is the computational cost?" |
| 隨機種子 | "How many runs? What is the variance?" |

### 第 2 段：Main Results

#### 表格設計原則

主結果表格是 Experiments 的核心。設計原則如下：

**格式規範**：
- 使用 `booktabs` 套件（`\toprule`, `\midrule`, `\bottomrule`）
- 同列報告最強已測同約束基準 B*、相關成本與關鍵比較，標記未調校、未完成及不可直接比較的結果。
- 若用粗體與底線標記名次，在 caption 說明規則，勿將點估計排序視為差異顯著。
- 方法名稱按年份排列或按類別分組
- 你的方法放在表格最後一行
- 用 `\midrule` 將你的方法與 baseline 分隔

```latex
\begin{table}[t]
  \centering
  \caption{Quantitative comparison on DTU~\cite{dtu} with
    3 input views. \textbf{Bold}: best result.
    \underline{Underline}: second best.
    $\dagger$: results from original papers.}
  \label{tab:main_dtu}
  \begin{tabular}{lccc}
    \toprule
    Method & PSNR$\uparrow$ & SSIM$\uparrow$ & LPIPS$\downarrow$ \\
    \midrule
    PixelNeRF~\cite{pixelnerf} & 19.31 & 0.789 & 0.382 \\
    MVSNeRF~\cite{mvsnerf} & 21.18 & 0.843 & 0.264 \\
    SparseNeRF~\cite{sparsenerf}$^\dagger$ & 22.45 & 0.871 & 0.218 \\
    RegNeRF~\cite{regnerf} & \underline{23.12} & \underline{0.889} & \underline{0.195} \\
    \midrule
    Ours & \textbf{25.41} & \textbf{0.912} & \textbf{0.163} \\
    \bottomrule
  \end{tabular}
\end{table}
```

**箭頭標註**：在指標名稱旁加上 $\uparrow$（越高越好）或 $\downarrow$（越低越好），幫助讀者快速判讀。

#### 文字描述

表格本身只呈現數字，文字需要幫助讀者**解讀**這些數字：

```latex
% ✅ 好的結果描述
\cref{tab:main_dtu} presents the quantitative comparison
on DTU. At three input views, the measured PSNR was
25.41 dB for our model and 23.12 dB for RegNeRF,
a difference of 2.29 dB. The two systems differ in
several components. We next vary the geometry proxy
within our model (\cref{tab:ablation}).

% ❌ 壞的結果描述（只重複表格數字）
As shown in Table 1, our PSNR is 25.41, SSIM is 0.912,
and LPIPS is 0.163. PixelNeRF achieves 19.31, MVSNeRF
achieves 21.18, SparseNeRF achieves 22.45, RegNeRF
achieves 23.12.
```

**要點**：
- 不要逐行重複表格數字
- 聚焦於**趨勢**和**洞察**
- 分開敘述系統間差異和系統內干預。前者無法單獨證明某個元件是成功原因。
- 同時呈現優勢、消失與反轉的條件。事後切片要揭露搜索範圍與選擇規則。
- 不要把結果寫成 bullet 清單；若結果之間有遞進或因果關係，改成段落推理

#### 多資料集呈現

如果在多個資料集上實驗：
- 每個資料集一張表格，或合併成一張大表
- 保留各資料集的方向與異質性。報整體平均要註明權重，避免平均值掩蓋反轉。
- 若只知道結果不同，將原因寫成待驗證的解釋，避免事後合理化。

### 第 3 段：Ablation Study

消融回答「固定其他條件時，換掉或移除這一項會發生什麼」。區分訓練後停用與移除後重訓，交代重調參、參數量、推論成本與資料存取權是否改變。

#### 設計原則

- 移除 A 後下降，只支持此配置依賴 A。若等成本的簡單替代 A′ 能恢復，A 的特定設計仍未獲支持。
- 主張 A 與 B 互補時，同列兩者皆無、僅 A、僅 B、兩者皆有。比較 A 在有無 B 下的效果差與不確定性，不能只靠完整模型排名第一。
- 若替代解釋是額外算力、資料或資訊洩漏，優先補能分離該因素的等預算對照或負對照。未完成就明列缺口。

#### 表格範例

```latex
\begin{table}[t]
  \centering
  \caption{Ablation study on DTU with 3 input views.
    Each row removes or replaces one component from
    the full model.}
  \label{tab:ablation}
  \begin{tabular}{lccc}
    \toprule
    Configuration & PSNR & SSIM & LPIPS \\
    \midrule
    Full model & \textbf{25.41} & \textbf{0.912} & \textbf{0.163} \\
    \midrule
    w/o geometry proxy & 23.05 & 0.878 & 0.214 \\
    w/o feature conditioning & 24.18 & 0.895 & 0.188 \\
    w/o depth supervision & 24.72 & 0.903 & 0.175 \\
    Replace cost volume $\to$ monocular depth & 24.33 & 0.891 & 0.192 \\
    \bottomrule
  \end{tabular}
\end{table}
```

#### 文字描述

```latex
In \cref{tab:ablation}, PSNR fell from 25.41 to 23.05 dB
when we removed the geometry proxy. Replacing the cost
volume with monocular depth yielded 24.33 dB. The smaller
drop under replacement leaves open whether a simpler proxy
could recover the remaining 1.08 dB at the same cost.
```

**避免 AI 味**：
- 不要用粗體標示每個 ablation 名稱；表格已經提供結構。
- 不要把每個消融結果寫成獨立 bullet，除非它們是平行回答同一個實驗問題。
- 不要把微小提升寫成核心發現；小提升應用數字克制描述。

### 第 4 段：Analysis

超越數字的深入分析，展示你對方法的理解：

#### 常見分析類型

| 分析類型 | 內容 | 呈現方式 |
|---------|------|---------|
| 定性比較 | 視覺結果對比 | Figure（並排對比圖） |
| 失敗案例 | 方法失效的場景 | Figure + 分析文字 |
| 效率分析 | 推理時間、參數量、FLOPs | Table |
| Scaling 分析 | 隨視角數/資料量/模型大小的變化 | Line chart |
| 泛化性分析 | 在新資料集/新場景上的表現 | Table / Figure |
| 超參數敏感度 | 關鍵超參數的影響 | Line chart / Table |

#### 定性比較範例

```latex
\paragraph{Qualitative Comparison.}
\cref{fig:qualitative} presents visual comparisons on
challenging scenes from DTU. Our method produces sharper
textures and more coherent geometry in occluded regions
(highlighted in red boxes), whereas PixelNeRF generates
blurry results and RegNeRF exhibits floating artifacts.
```

#### 失敗案例分析

```latex
\paragraph{Failure Cases.}
\cref{fig:failure} shows representative failure cases.
Our method struggles with (1)~highly specular surfaces
where the Lambertian assumption of our cost volume
breaks down, and (2)~extremely thin structures that
fall between depth sampling planes. Addressing these
limitations is an important direction for future work.
```

---

## 超參數描述

### 在正文中

只提及最關鍵的超參數（影響方法設計的）：

```latex
We set the number of depth hypotheses to $D = 128$,
uniformly sampled in inverse depth space between the
near and far planes. The loss weights are set to
$\lambda_d = 0.1$ and $\lambda_r = 0.01$ based on
validation performance.
```

### 在附錄/補充材料中

提供完整的超參數表格：

```latex
\begin{table}[h]
  \centering
  \caption{Complete hyperparameter settings.}
  \begin{tabular}{lc}
    \toprule
    Hyperparameter & Value \\
    \midrule
    Learning rate & $5 \times 10^{-4}$ \\
    Batch size & 4 \\
    Optimizer & Adam ($\beta_1 = 0.9$, $\beta_2 = 0.999$) \\
    LR schedule & Step decay ($\times 0.5$ every 25K) \\
    Total iterations & 100K \\
    Depth hypotheses $D$ & 128 \\
    $\lambda_d$ & 0.1 \\
    $\lambda_r$ & 0.01 \\
    \bottomrule
  \end{tabular}
\end{table}
```

---

## 公平比較原則

Reviewer 非常在意比較的公平性：

1. **相同資料分割**：所有方法使用完全相同的訓練/測試集
2. **相同輸入**：相同的輸入圖片、相同的視角
3. **相同評估方式**：相同的指標計算方式（resolution、cropping 等）
4. **調校對等**：說明各方法的調參預算、驗證集選擇準則及可用標準技巧。只有官方預設值時註明限制，避免把它稱為最強對照
5. **版本說明**：如果使用官方程式碼，說明版本；如果自己實現，說明依據

```latex
% 公平性聲明
For fair comparison, all methods are evaluated at
$800 \times 600$ resolution. We use the official
implementations of all baselines with their recommended
hyperparameters. For methods that do not provide pretrained
models on our evaluation datasets, we retrain them
following the original training protocols.
```

---

## 統計顯著性

報告影響結論的比較時，先定義獨立單位、重複次數及不確定性的來源。區分不同訓練種子的變異與測試樣本的變異。共用測試樣本時保留配對關係，有群聚資料則按獨立群組估計。只有摘要平均值時，明說無法還原配對差異的區間。

```latex
% Fill only from a completed analysis.
Across [N] independent [units], the paired difference was
[estimate] [unit] ([level]\% interval [lower, upper],
[method]). We selected [setting] on [development split]
and evaluated the fixed configuration on [test split].
```

報告事後探索過的指標、切片與比較數，交代多重比較處理或獨立確認方式。若主張兩條件效果不同，報告差值之差及其不確定性。單邊顯著另一邊不顯著，不能單獨支持交互作用。宣稱等效須有合理界限與對應檢驗。

---

## 自我檢查清單

```
□ Experimental Setup 是否包含資料集、baseline、指標、實現細節？
□ 是否所有 Introduction 中的 claim 都有對應實驗？
□ 主表是否保留最強同約束對照、成本和最重要的反例？
□ 文字是否解讀趨勢（而非重複數字）？
□ 消融能否區分所提機制與較簡單的解釋？
□ 是否有定性比較（視覺結果）？
□ 是否有失敗案例分析？
□ 是否有效率比較？
□ 比較是否公平（相同設定）？
□ 超參數是否有完整記錄？
□ 是否交代重複單位、配對差異的不確定性、探索範圍與獨立驗證狀態？
```

---

*回到主文件 → `../SKILL.md`*
