# Handoff Schema 研究交接護照

跨技能交付時，以一段 Markdown 記錄版本、來源、適用的檢查與未解問題。若已有[主張卡](claim-card.md)，用 C1、C2 等編號連回原卡，避免下游重新解讀或遺失反例。

## 護照欄位

### 必填

| 欄位 | 型別 | 說明 |
|------|------|------|
| `origin_skill` | string | 產出來源 skill（如 `experiment-design`、`paper-writing`） |
| `origin_date` | string | ISO 8601 日期（如 `2026-06-15`） |
| `artifact` | string | 這份產出是什麼（如 `experiment-plan`、`related-work-draft`、`review`） |
| `verification_status` | enum | `VERIFIED` / `UNVERIFIED` / `STALE` |
| `version` | string | 版本標籤（如 `v1`、`draft_v2`） |

### 選填（依需要附上）

| 欄位 | 型別 | 說明 |
|------|------|------|
| `upstream` | list | 本產出依賴的上游護照（skill + version） |
| `key_claims` | list | 主要 claim，逐 ID 標 `[VERIFIED]`、`[UNVERIFIED]` 或 `[STALE]` |
| `claim_cards` | list | 主張 ID、命題版本、依賴 ID、證據裁決及卡片位置 |
| `evidence_pointers` | list | 每個 claim 對應的證據出處（表格、log 路徑、citation） |
| `integrity_gate` | string | 通過的 gate 與判定（如 `Gate A: 通過`，見誠信檢查表） |
| `open_questions` | list | 傳給下游、尚未解決的疑問或待補證據 |
| `repro_notes` | string | 重現所需的關鍵設定（seed、版本、config 路徑） |

> `verification_status` 語意：`VERIFIED` = 已通過對應 integrity gate；`UNVERIFIED` = 尚未驗證或缺證據；`STALE` = 上游已更新，本產出需重做。下游 skill 看到 `UNVERIFIED` / `STALE` 時，**不可把它當成既定事實**直接往下推。

---

## 多個主張的處理

護照頂層描述整份產出。若核心命題仍待驗，整份標 `UNVERIFIED`，上游變更影響核心命題時優先標 `STALE`。逐項保留已核實的獨立結果，不能靠整份的標籤升級任一假說。證據裁決描述命題與材料是否相符，gate 另查材料可信度。稿件可見的表格支持某句話，也可能未經原始紀錄核實。

例如，C1 的配對比較已通過 Gate A，C2 依賴 C1 但缺機制對照。可交接 `C1 [VERIFIED] supported` 與 `C2 [UNVERIFIED] unsupported`。只把 C1 寫成結果，將 C2 列入討論與補驗。若 C1 的評估程式更正，兩張卡及依賴它們的草稿先標 `STALE`。

## 護照模板

```
## 🔖 Handoff Passport
- origin_skill: experiment-design
- origin_date: 2026-06-15
- artifact: experiment-plan
- verification_status: UNVERIFIED   # 實驗尚未實際執行
- version: v1
- upstream:
  - idea-generation v2 (1-page proposal)
- key_claims:
  - C1 [UNVERIFIED] 跨注意力可在 SQuAD 2.0 上提升 F1 ≥ 2 點（待實驗驗證）
- evidence_pointers:
  - C1 / 假設 H1 → 主實驗表（待產出），消融 A → 實驗計畫（待執行）
- integrity_gate: 尚未觸發（實驗前）
- open_questions:
  - baseline 的超參是否需重新調校？
  - 是否需要 sanity baseline（copy/majority）？
- repro_notes: seeds=[13,42,2024]；env 待鎖定
```

---

## 各 skill 的交接重點

| 上游 → 下游 | 護照應強調 |
|------------|-----------|
| paper-reading → idea-generation | concept graph、弱邊/矛盾邊、failure mode 節點 |
| idea-generation → experiment-design | 1-page 提案、可證偽假設、初步 baseline 想法 |
| literature-review → idea-generation / result-analysis / paper-writing | 已核實的文獻表（Gate C 通過）、研究空白、SLR lineage |
| experiment-design → result-analysis | 事前預測與計畫版本、試過的條件、全部相關紀錄、未跑與失敗的項目 |
| result-analysis → experiment-design | 尚未區分的解釋、方向相反的預測、保留資料與翻案條件 |
| result-analysis → paper-writing | 主張卡、來源、Gate A 各項、可寫的精確範圍與待查先例 |
| proof-writer → paper-writing | 定理、假設範圍、證明完整性、未證的部分標 UNVERIFIED |
| paper-writing → paper-review | 草稿、`integrity_gate: Gate B`、key_claims 的驗證狀態 |
| paper-review → paper-writing | major/minor concerns 作為下一輪 open_questions（revision cycle） |

---

## 使用規則

1. 跨技能交接時附上護照。簡短回答可內嵌摘要，正式論文或審稿正文另附工作紀錄。
2. 先讀已有護照。若缺護照就從可見材料建檔，不因缺格式中斷工作。
3. 核對版本和 gate 的依據。舊標籤不能凌駕新反證，過期項目重驗後再更新。
4. 審稿的具體質疑寫入 `open_questions`，連到受影響的 ID。寫作可修正措辭，分析或補驗才可改變證據裁決。

見[人機協作檢查點](human-in-the-loop.md)。
