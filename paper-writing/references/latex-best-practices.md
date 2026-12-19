# LaTeX 最佳實踐

## 文件結構範本

```latex
\documentclass{article}
% === Package imports ===
\usepackage{booktabs}       % Professional tables
\usepackage{amsmath,amssymb} % Math
\usepackage{graphicx}       % Figures
\usepackage{hyperref}       % Clickable references
\usepackage{cleveref}       % Smart cross-references
\usepackage{algorithm2e}    % Algorithms
\usepackage{subcaption}     % Sub-figures

% === Custom commands (define once, use everywhere) ===
\newcommand{\method}{OurMethod}  % Method name
\newcommand{\eg}{\textit{e.g.}}
\newcommand{\ie}{\textit{i.e.}}
\newcommand{\etal}{\textit{et al.}}

\begin{document}
\title{[Title]}
\author{Anonymous}
\maketitle
\begin{abstract}
  [Question, comparison, finding and scope]
\end{abstract}
\input{sections/introduction}
\input{sections/related_work}
\input{sections/method}
\input{sections/experiments}
\input{sections/conclusion}
\bibliography{references}
\bibliographystyle{plain}
\appendix
\input{sections/appendix}
\end{document}
```

## 表格範本

[合成檢索案例](advanced-techniques.md)的主表。用同一預算內的比較呈現方向改變。正式報告另列配對差值的不確定性及估計方式。

```latex
\begin{table}[t]
  \centering
  \caption{Results on the same 1,000 questions. Each row reports
    percentages for candidate recall (Cand.), visible evidence
    recall (Vis.) and answer exact match (EM). Budget counts
    document tokens. Rank-based allocation is exploratory.}
  \label{tab:main_results}
  \begin{tabular}{rlrrr}
    \toprule
    Budget & Documents & Cand. & Vis. & EM \\
    \midrule
    1,024 & 4, equal  & 77 & 74 & 62 \\
          & 12, equal & 90 & 66 & 57 \\
          & 12, rank  & 90 & 77 & 64 \\
    \midrule
    4,096 & 4, equal  & 77 & 77 & 64 \\
          & 12, equal & 90 & 88 & 67 \\
          & 12, rank  & 90 & 86 & 66 \\
    \bottomrule
  \end{tabular}
\end{table}
```

## 圖片範本

```latex
\begin{figure}[t]
  \centering
  \includegraphics[width=\linewidth]{figures/method_overview.pdf}
  \caption{Overview of our proposed method. Given an input $\mathbf{x}$,
    we first extract features using module A (Sec.~\ref{sec:module_a}),
    then refine them through module B (Sec.~\ref{sec:module_b}).
    The final output $\hat{\mathbf{y}}$ is produced by the decoder.}
  \label{fig:overview}
\end{figure}
```

## 演算法範本

```latex
\begin{algorithm}[t]
  \caption{Training procedure of \method{}}
  \label{alg:training}
  \KwIn{Training data $\mathcal{D}$, learning rate $\eta$}
  \KwOut{Trained model parameters $\theta^*$}
  Initialize $\theta$ randomly\;
  \For{epoch $= 1$ \KwTo $E$}{
    \For{mini-batch $(\mathbf{x}, \mathbf{y}) \sim \mathcal{D}$}{
      Compute loss $\mathcal{L}(\theta; \mathbf{x}, \mathbf{y})$\;
      Update $\theta \leftarrow \theta - \eta \nabla_\theta \mathcal{L}$\;
    }
  }
  \Return{$\theta^*$}\;
\end{algorithm}
```

## LaTeX 生成規則

1. 使用 `\section{}`, `\subsection{}` 等標準指令。
2. 數學公式使用 `equation` 或 `align` 環境，每個公式加 `\label{}`。
3. 引用使用 `\cite{}`，交叉引用使用 `\ref{}` 或 `\cref{}`。
4. 表格使用 `booktabs`（`\toprule`, `\midrule`, `\bottomrule`）。
5. 若用粗體或底線呈現名次，在圖說中註明意義。遇到比較條件不同或估計不精確時，保留原始數值。
6. 符號在首次出現時使用 inline math 定義。
