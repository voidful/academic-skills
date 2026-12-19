# 從反轉結果到論文段落

## 當系統比預期好，先確認成功來自哪裡

把方法名稱換成操作，然後嘗試用一個更簡單的做法重述成功原因。若兩種解釋都能預測現有數字，文章可以主張系統在特定條件下有效，機制仍留在討論。若最強對照已複製收益，重寫貢獻，明確指出哪些設計可能省去。

以下全為**合成教學資料**。假設各列來自同一批 1,000 題、同一檢索排序和固定生成器，兩種預算均只計文件 token。每題有一段標註支持文字。候選召回計算檢索後包含該段的題數，可見召回計算送進模型後仍完整包含該段的題數。EM 為答案完全吻合題數。各列皆以 1,000 題為分母。

| 文件預算 | 候選數與配置 | 候選召回 | 可見召回 | EM |
|---|---|---:|---:|---:|
| 1,024 | 前 4 篇均分 | 770 | 740 | 620 |
| 1,024 | 前 12 篇均分 | 900 | 660 | 570 |
| 1,024 | 前 12 篇按名次分配 | 900 | 770 | 640 |
| 4,096 | 前 4 篇均分 | 770 | 770 | 640 |
| 4,096 | 前 12 篇均分 | 900 | 880 | 670 |
| 4,096 | 前 12 篇按名次分配 | 900 | 860 | 660 |

假定團隊的設計筆記預期，增加候選覆蓋會改善答案。該預期未被證實是領域共識。名次分配是看到短預算下的失敗後才試的做法。表內沒有逐題配對檔、跨模型測試或獨立驗證，因此只示範描述性寫作，不能直接作為真實論文的證據。

### 把兩種故事放到相同對照下

- **候選故事 A**。按名次分配使短預算 EM 從 57% 升到 64%。這 7 個百分點來自兩種配置的差距。若問題是實際部署要不要改用這個設計，還要比較最強已測替代方案。短預算下，前 4 篇均分達 62%，差距剩 2 個百分點。長預算下，前 12 篇均分達 67%，名次分配反而少 1 個百分點。去掉「普遍更好」。
- **候選故事 B**。均分時多取文件的候選召回一律增加 13 個百分點，EM 在短預算下少 5 個百分點，在長預算下多 3 個百分點。兩個差值相差 8 個百分點。讀者若只用候選召回選擇文件數，會在短預算選錯。這個判斷即使拿掉新方法名稱仍然成立。
- **仍待驗證的解釋**。可見召回與 EM 同向，與支持文字被截斷的解釋相容。更多干擾文字也可能造成同樣結果。逐題記錄答案轉換，固定文件數、位置與 token 數，比較補回被截斷的支持文字與等長無關替換。若兩組恢復幅度相似，便削弱截斷解釋。這是診斷用干預，使用標註的版本須與可部署基準分開。

### 讓同一主張穿過各章

| 主張 | 圖表與段落 | 界線 |
|---|---|---|
| C1，均分時文件數的取捨隨預算改變 | 圖一呈現各預算下從 4 到 12 篇的 EM，旁列候選與可見召回。結果首段報兩個差值 | 僅描述這批題目和兩個預算，無法定位臨界值。正式推論須從逐題配對結果估計差值之差的不確定性。 |
| C2，名次分配可能緩解短預算下的損失 | 主表保留六列，次段先與固定 12 篇均分比較，再對照各預算的最佳已測替代方案 | 探索性方案。下一輪先鎖定分配規則及比較方案，再於獨立資料確認。 |
| C3，截斷是否解釋差異 | 討論段交代共變、競爭解釋、區辨實驗 | 尚無干預。摘要不寫成已確認的因果機制。 |

```latex
% Synthetic writing example only.
\title{Document Budgets Change the Trade-off Between Retrieval Depth and Answer Accuracy}

% Introduction
A retrieval system can find a supporting passage and discard it
when fitting documents into the reader's input. We asked whether
retrieving more documents improves answers under a fixed token budget.

% Results
With equal token allocation, increasing retrieval depth from 4 to 12
raised candidate recall from 77\% to 90\%. Exact match fell from
62\% to 57\% at 1,024 tokens and rose from 64\% to 67\% at 4,096
tokens. The direction of each change matched the change in the
fraction of questions whose supporting passage reached the reader.

% Exploratory follow-up
After observing the decrease at 1,024 tokens, we tested a rank-based
allocation. Its exact match of 64\% exceeded the four-document
baseline by two percentage points. At 4,096 tokens it scored 66\%,
one point below equal allocation across twelve documents.

% Discussion
Candidate recall alone would have selected twelve documents at
both budgets. For this reader, evaluating retrieval depth together
with token allocation exposed a cost of deeper retrieval at the
smaller budget. The comparison leaves open how much of that cost
arises from truncation and how much from distracting context.
```

### 回應審稿人的下一步

| 質疑 | 先查什麼 | 修稿或追加實驗 |
|---|---|---|
| Incremental | 最接近的工作已指出同一反轉嗎？ | 已知現象就說明新條件或重現價值。找不到新的可驗證差異就縮小貢獻。 |
| Limited novelty | 把方法名稱拿掉後，哪個常用判斷會出錯？ | 並列原預期與改變決策的反例，標出使原預期重新成立的條件。 |
| Insufficient experiments | 哪個缺失對照會讓兩種解釋得出相反預測？ | 優先補該對照、配對不確定性或獨立確認。分列已完成與計畫中的工作。 |
| Unclear | 只讀圖說能否重建比較？ | 加入分母、條件、指標方向、重複單位與例外。核對摘要和結論沒有外推。 |

[回到寫作流程](../SKILL.md) · [檢查主張卡](../../shared/claim-card.md) · [分析現有結果](../../result-analysis/SKILL.md)
