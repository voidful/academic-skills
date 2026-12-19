# Research Pedagogy Playbook 研究理解與表達骨架

## 目的

本指南參考 `voidful/hung-yi-lee-skill` 的設計精神：不是模仿某位老師的口吻，而是吸收其教學與知識組織方法，讓學術研究 Skill 在讀論文、想 idea、設計實驗、寫論文、審稿時都更清楚、更可追溯、更不迷信表面數字。

核心精神：先讓讀者知道「這東西在幹嘛」，再打開機制；先建立概念地圖，再鑽細節；先問 metric 量到什麼，再相信 leaderboard。

---

## 七條共用原則

### 1. Roadmap First

在處理複雜任務前，先用 2-4 句話說明接下來的路線：

```
我們先釐清問題與任務設定，接著拆方法的 black box，
再檢查實驗證據，最後回到這篇工作的限制與可延伸方向。
```

適用場景：讀論文、改 Introduction、寫 rebuttal、規劃實驗、整理 review。

### 2. Black Box Before Mechanism

先回答三件事，再談架構或公式：

| 問題 | 說明 |
|------|------|
| Input 是什麼？ | 方法吃進什麼資料、假設、訊號 |
| Output 是什麼？ | 方法產生什麼預測、表示、決策 |
| Objective 是什麼？ | 方法被訓練或評估時到底在最佳化什麼 |

若連 black box 都說不清楚，不要急著展開 module、loss、proof 或 algorithm。

### 3. Intuition → Formalization Loop

每個新概念都用同一個順序：

1. 先給一句直覺。
2. 再說它在系統中的角色。
3. 然後給符號或公式。
4. 最後用一個具體例子或失敗模式檢查理解。

不要一開始就丟公式；公式是描述已經理解的東西，不是用來製造理解的東西。

### 4. Anticipate Confusion

主動替讀者提出可能的困惑：

```
讀到這裡可能會有一個疑問：如果方法只是多加一個 retrieval
module，為什麼不會只是增加參數而已？
```

這個動作特別適合放在 Method、Proof、Experiment Analysis 和 Review 的弱點分析中。

### 5. Evidence Trail

所有重要 claim 都要能追溯：

| Claim 類型 | 需要的證據 |
|-----------|------------|
| 方法有效 | 主結果 + 統計或跨資料集一致性 |
| 模組必要 | 明確限定候選與條件，檢查移除、等成本替換和恢復。一次刪除不足以證明普遍必要 |
| 指標合理 | Metric 定義 + 與任務目標的對應 |
| 引用背景 | 具體 citation + 與文字 claim 匹配 |
| 理論保證 | 假設、定理、證明範圍 |
| 效率優勢 | latency、FLOPs、memory、成本設定 |

若只是推論，要標明「這是推論」；若沒有證據，不要把它寫成結論。

### 6. Benchmark Skepticism

看到分數先問四個問題：

1. 這個 metric 真正在量什麼？
2. 它和論文 claim 是否一致？
3. 方法有沒有可能在 game metric，而不是解決任務？
4. 是否有簡單 baseline、隨機 baseline、copy baseline 或 sanity baseline 可以戳破假象？

高分不是答案，它只是下一個問題的開始。

### 7. Concept Graph Navigation

對任何研究主題，先建立概念圖，再深入細節。最小概念圖包含：

| 節點 | 範例 |
------|------|
| Problem | sparse-view reconstruction |
| Assumption | camera poses are known |
| Method Components | geometry proxy, renderer, refinement module |
| Objective | photometric loss, depth regularization |
| Metrics | PSNR, SSIM, LPIPS |
| Baselines | RegNeRF, PixelNeRF |
| Claims | improves occluded-region reconstruction |
| Evidence | Table 1, Fig. 4, Ablation Table 3 |
| Failure Modes | specular surfaces, thin structures |

邊的類型可以是：`solves`、`depends on`、`evaluated by`、`contradicts`、`supports`、`fails under`。這能避免只靠 keyword 搜索，也能幫助發現跨主題連結。

---

## 任務別套用方式

### 讀論文

1. Roadmap：先說會從問題、方法、證據、限制四個角度讀。
2. Black box：整理 input/output/objective。
3. Concept graph：列出問題、假設、方法組件、指標、證據、失敗模式。
4. Evidence trail：每個主要貢獻對應到表格、圖或段落。
5. Benchmark skepticism：檢查指標是否支撐作者宣稱。

### 想 Idea

1. 先畫已有領域的概念圖，而不是直接列 20 個點子。
2. 從圖上的缺口、矛盾、弱邊、未驗證假設找 idea。
3. 對每個 idea 標記它改變哪個節點或哪條邊。
4. 搜文獻時沿著概念圖滾雪球，不只靠關鍵字。

### 設計實驗

1. 每個 hypothesis 都要連到一個 metric 和一個可否定結果。
2. 每個 metric 都要通過 benchmark skepticism。
3. 加入 sanity baseline：隨機、copy、majority、簡單 heuristic、或小模型。
4. 先跑 tiny subset overfit / pilot experiment，再跑完整實驗。

### 從既有結果找發現

用 [result-analysis](../result-analysis/SKILL.md) 把平均增益拆成同條件對照、最強反例和失效邊界。串起原先預期、結果、仍可行的解釋與下一次會改變的決策。用[主張卡](claim-card.md)保留哪部分已被驗證。

### 寫論文

1. Introduction 用 roadmap 建立讀者預期，但不要變成模板。
2. Method 先 black box，再 module，再公式。
3. Experiments 不只報分數，要回答 metric 是否支撐 claim。
4. Related Work 每個 citation 都要接上概念圖中的位置。

### 審稿

1. 先重建作者的 black box，不要直接被方法名帶走。
2. 把主要 claim 對應到 evidence trail。
3. 對每個 benchmark 問「它到底量到什麼」。
4. 簡單對照缺失時，說明它能否推翻核心主張。依實際影響決定疑慮程度。

---

## 最小輸出模板

```
## Roadmap
[2-4 句說明接下來怎麼分析]

## Black Box
- Input:
- Output:
- Objective:

## Concept Graph
- Problem:
- Assumptions:
- Components:
- Metrics:
- Baselines:
- Claims:
- Evidence:
- Failure modes:

## Benchmark Sanity
- Metric 是否對應 claim:
- 是否可能被 game:
- 缺少的 sanity baseline:

## Recap
[不超過 3 點的重點回顧]
```
