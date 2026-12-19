# Introduction 引言寫作指南

## 核心原則

Introduction 要讓讀者理解原先的判斷依據、尚待回答的問題和本文改變了什麼。下方數字、方法與引用鍵僅示範寫法。

Introduction 也最容易暴露模板化寫作痕跡。若只有一兩段就從大背景跳到方法，或為了強調某個局部需求而改變全文重心，reviewer 會覺得 motivation 是硬接上去的。每一段都應該回答上一段自然產生的問題，而不是照模板填空。

---

## 從發現切入

如果最有價值的結果是反轉、簡化或失效邊界，先呈現一個讀者真的會做的選擇。原預期來自文獻、數學假設或研究團隊的事前紀錄？若只知道事後解釋，直接提出問題，避開「大家原本都相信」的敘事。

沿用[合成檢索案例](advanced-techniques.md)，可以從具體決策和競爭解釋進入正文。

```latex
When choosing how many documents to retrieve, a developer can
measure how often the candidate set contains a supporting passage.
Each added document also reduces the space available to earlier
documents if the reader divides a fixed token budget equally.
Which effect matters more for answer accuracy?

We compare four and twelve documents at two token budgets.
The larger candidate set increased retrieval recall at both
budgets. Answer accuracy moved in opposite directions.
This pattern led us to examine which passages survived truncation.
```

末句點明後續分析來自觀察。若貢獻在於組件耦合，可改問「分開使用時都無效的兩個設計，在哪個條件下一起有用？」並指向能檢查交互作用的比較。

## 漏斗結構（Funnel Structure）

若主線是提出解法，可採用由寬到窄的漏斗結構：

```
┌─────────────────────────────────────────┐
│         大背景（寬）                       │
│    這個研究領域為什麼重要？                   │
├─────────────────────────────────────────┤
│       具體問題（中）                        │
│    在這個領域中，什麼問題尚未解決？             │
├─────────────────────────────────────────┤
│     現有方法的不足（窄）                     │
│    現有方法為什麼不夠好？                     │
├─────────────────────────────────────────┤
│      我們的方法（核心）                      │
│    我們怎麼解決這個問題？                     │
├─────────────────────────────────────────┤
│       貢獻列表                            │
│    列出可驗證的貢獻                      │
└─────────────────────────────────────────┘
```

### 第 1 段：大背景

- **目標**：建立共識——這個研究領域為什麼重要
- **長度**：3-5 句
- **技巧**：
  - 從應用或現實需求切入
  - 不要太寬泛（"Deep learning has achieved great success..."）
  - 也不要太窄（直接跳到你的具體問題）
  - 引用直接支持該預期或問題背景的工作

**範例**：
```latex
Understanding and generating 3D scenes from images is a
cornerstone of computer vision, with direct applications
in autonomous driving~\cite{ref1}, robotic
manipulation~\cite{ref2}, and augmented
reality~\cite{ref3}. Recent advances in neural scene
representations~\cite{nerf,instant_ngp} have demonstrated
remarkable quality in novel view synthesis, sparking
widespread interest in learning-based 3D reconstruction.
```

### 第 2 段：具體問題

- **目標**：從大背景聚焦到你要解決的具體問題
- **長度**：3-5 句
- **技巧**：
  - 明確定義問題的邊界
  - 說明這個問題為什麼特別困難
  - 用一句話概括問題的核心挑戰

**範例**：
```latex
Despite this progress, most existing methods require dense
multi-view inputs (typically 50--100 images) to achieve
high-quality reconstruction. In many practical scenarios,
however, only a sparse set of views (e.g., 3--5 images)
is available. Reconstructing from such sparse inputs is
fundamentally ill-posed, as large portions of the scene
remain unobserved.
```

### 第 3 段：現有方法的不足

- **目標**：指出現有方法的具體缺陷，為你的方法建立必要性
- **長度**：4-6 句
- **技巧**：
  - 分類介紹現有方法的主要流派
  - 說明各流派的能力與未涵蓋的條件
  - 缺陷必須是客觀的、可驗證的
  - **不要攻擊先前工作**，而是客觀分析其限制

**範例**：
```latex
Prior approaches to sparse-view reconstruction fall into
two categories. Regression-based methods~\cite{pixelnerf,mvsnerf}
directly predict radiance fields from input views but
struggle with unseen regions, producing blurry artifacts.
Generative approaches~\cite{sparsefusion,zero123} leverage
diffusion priors to hallucinate novel views, yet often
generate geometrically inconsistent content. Both families
lack an explicit mechanism to reason about scene geometry
at a global level, limiting their ability to produce
coherent reconstructions.
```

### 第 4 段：我們的方法

- **目標**：介紹你的核心 idea 和方法概覽
- **長度**：4-6 句
- **技巧**：
  - **Motivation-First**：先說為什麼這樣做，再說怎麼做
  - 用一句話概括核心 insight
  - 然後簡要描述方法的主要組件
  - 避免技術細節（留給 Method section）
  - 可以在這裡預覽關鍵結果

**範例**：
```latex
Our key observation is that even a coarse geometric
estimate---such as a rough depth map or voxel grid---provides
sufficient structural guidance to regularize the
reconstruction in unobserved regions. Building on this
insight, we present SparseRecon, a coarse-to-fine framework
that first constructs an approximate geometry proxy from
the available views using a lightweight stereo network,
then progressively refines the scene representation through
a geometry-conditioned neural implicit model. This design
decouples the problem into tractable sub-tasks: global
structure estimation and local detail refinement.
```

### 第 5 段：貢獻列表

- **目標**：對每一項貢獻指出哪個問題獲得新答案，以及正文何處能核實。
- 單一主張可用一句話，真正並列的貢獻再用清單。主張優先權前先核實最接近的前作及其適用範圍。

**範例**：
```latex
In summary, our contributions are as follows:
\begin{itemize}
  \item We propose SparseRecon, a coarse-to-fine framework
    for sparse-view 3D reconstruction that explicitly
    leverages geometric priors to guide neural scene
    representations.
  \item We introduce a geometry-conditioned refinement
    module that adaptively allocates representational
    capacity based on the local geometric complexity,
    enabling detailed reconstruction in complex regions
    while maintaining efficiency.
  \item At three input views on DTU, SparseRecon achieves
    25.41~dB PSNR compared with 23.12~dB for RegNeRF.
\end{itemize}
```

---

## 貢獻列表寫作要訣

### 好的貢獻 vs 壞的貢獻

```latex
% ❌ 太含糊、不可驗證
\item We propose a novel method for 3D reconstruction.

% ❌ 過度宣稱
\item We are the first to solve sparse-view reconstruction.

% ❌ 只是實作細節
\item We implement our method in PyTorch.

% ✅ 具體、可驗證
\item We propose a coarse-to-fine framework that decouples
  sparse-view reconstruction into geometry estimation and
  appearance refinement, reducing the problem complexity.

% ✅ 有比較條件與範圍
\item In an equal-allocation experiment with one reader,
  retrieving twelve documents instead of four increased
  exact match at 4,096 tokens and reduced it at 1,024 tokens.
```

### 貢獻的取捨

移除一條貢獻後，如果讀者的理解、預測和決策都不變，把它併入方法說明。單一深入驗證的發現可以獨立成篇。方法、理論與實驗若共同回答一個問題，就沿著該問題組織證據。

---

## 常見錯誤

### 錯誤 1：背景太長

```latex
% ❌ 整整一段都在講 deep learning 的歷史
Deep learning has achieved remarkable progress in the past
decade. Starting from AlexNet in 2012, convolutional neural
networks have dominated...

% ✅ 直接切入相關背景
3D scene understanding from images is fundamental to
robotics and AR applications.
```

### 錯誤 2：漏斗結構斷裂

問題描述和方法之間沒有邏輯銜接——reader 不知道為什麼你的方法能解決前面提到的問題。

**解法**：在描述方法前，用一句 "key observation" 或 "key insight" 連接問題和解法。

### 錯誤 2.5：Introduction 像 LLM 摘要

```latex
% ❌ 太短且硬轉
Sparse-view reconstruction is important for 3D vision.
Existing methods have limitations. Therefore, we propose
SparseRecon, an effective framework with three modules.
```

問題：背景、具體挑戰、現有方法分類、核心 insight 全部被壓成模板句，讀者無法判斷方法是否真的必要。

**解法**：逐段建立問題、限制、設計選擇和可驗證預測的關係。若某個需求只是局部工程限制，放到 Method 或 Experiments，不要提升成 Introduction 主軸。

### 錯誤 3：貢獻列表與正文不符

Introduction 宣稱的貢獻在後文找不到對應的章節或實驗。

**解法**：寫完全文後回來對照，確保每個貢獻都有實驗驗證。

### 錯誤 4：攻擊先前工作

```latex
% ❌ 攻擊性語言
Previous methods are fundamentally flawed because...
The naive approach of [Author] fails to...

% ✅ 客觀分析
While effective in dense-view settings, these methods
face challenges when the number of input views is
limited, as the lack of multi-view correspondence
leads to ambiguous reconstructions.
```

### 錯誤 5：Figure 1 與文字脫節

Introduction 通常包含一張 Figure 1（方法概覽或問題示意圖）。這張圖必須與 Introduction 的文字緊密配合。

**建議**：在 Introduction 中至少引用 Figure 1 一次，並用文字解釋圖中展示的核心觀點。

---

## 段落銜接範本

以下是各段之間的銜接句型：

### 大背景 → 具體問題
- "Despite this progress, ..."
- "However, a critical limitation remains: ..."
- "While promising, these advances rely on ..."

### 具體問題 → 現有方法不足
- "To address this challenge, prior work has explored ..."
- "Existing approaches to this problem can be categorized into ..."

### 現有方法不足 → 我們的方法
- "In this work, we take a different approach."
- "Our key insight is that ..."
- "Motivated by [observation], we propose ..."

### 我們的方法 → 貢獻列表
- "In summary, our contributions are as follows:"
- "Our main contributions include:"
- "To summarize, we make the following contributions:"

---

## 自我檢查清單

寫完 Introduction 後，回答以下問題：

```
□ 讀者能指出哪些人面臨什麼選擇？
□ 既有預期是否有來源，且沒有把作者預期冒充學界共識？
□ 引言是否保留了事前假設與事後探索的順序？
□ 關鍵反例或限制是否出現在相應主張旁？
□ 貢獻列表的每一條都是具體的、可驗證的嗎？
□ Figure 1 是否被引用並解釋？
□ 段落之間的邏輯銜接是否自然？
□ 是否避免了攻擊性語言？
□ 總長度是否控制在 1-1.5 頁？
```

---

*回到主文件 → `../SKILL.md`*
