# Academic Research Skills — 調度器

本倉庫提供完整的學術研究 Skill 套件，涵蓋從論文閱讀到撰寫、審稿的完整研究流程。

本套件符合 [Agent Skills 開放標準](https://agentskills.io/specification)，同時支援 Claude Code、ChatGPT/Codex CLI、Gemini CLI。

## Skill 路由

| 指令 | Skill | 說明 |
|------|-------|------|
| `/read-paper` | `paper-reading/SKILL.md` | 太奶角色論文導讀（繁中） |
| `/lit-review` | `literature-review/SKILL.md` | 系統性文獻回顧、反例與新穎性查核 |
| `/brainstorm` | `idea-generation/SKILL.md` | 從矛盾或未解問題提出可推翻的預測 |
| `/experiment` | `experiment-design/SKILL.md` | 設計能區分解釋的實驗與對照 |
| `/analyze-results` | `result-analysis/SKILL.md` | 從既有結果找反直覺發現、成功條件、機制與論文主線 |
| `/prove` | `proof-writer/SKILL.md` | 理論推導與數學證明 |
| `/write-paper` | `paper-writing/SKILL.md` | 以證據組織正文、圖表與修訂 |
| `/review` | `paper-review/SKILL.md` | 四步審稿，分開審查科學價值與可信度 |
| `/prof-fit` | `professor-fit-analyser/SKILL.md` | 教授適配度分析 |

## Skill Pipeline

```
paper-reading → literature-review → idea-generation → experiment-design
實驗路徑    experiment-design ↔ result-analysis → paper-writing ↔ paper-review
理論路徑    proof-writer → paper-writing ↔ paper-review
獨立入口    professor-fit-analyser
```

依手上材料進入合適的階段，只載入需要的技能。已有實驗、消融、失敗紀錄，想找 novelty、成功原因、反直覺結論或故事時，先走 `/analyze-results`。已有明確要驗的假說就設計實驗，已有定稿主張且只需改文句就直接撰稿。審稿發現證據缺口時回到相關的分析、實驗、文獻或證明步驟。

用[主張卡](shared/claim-card.md)分開追蹤現象、機制與外推。先問若成立會改變什麼，再核對哪部分有證據。保留未如預期的結果，無法核實的反直覺解釋只列為假說。

技能之間用[交接護照](shared/handoff-schema.md)傳遞來源、驗證狀態與待辦。[誠信檢查](shared/research-integrity-checklist.md)涵蓋實驗後 Gate A、投稿前 Gate B、引用核實 Gate C。需人類決定處見[人機協作檢查點](shared/human-in-the-loop.md)。

## 語言慣例

- **預設語言**: 繁體中文（分析、解釋、討論）
- **英文場景**: LaTeX 生成、正式審稿輸出（Step 4）、數學符號與定理名稱
- **學術詞彙**: 參考 `shared/chinese-academic-glossary.md` 確保一致性

## 品質標準

- 每個 `SKILL.md` 必須包含符合 [agentskills.io 標準](https://agentskills.io/specification) 的 YAML frontmatter（name, description 為必填；license, compatibility, metadata 為選填）
- 每個 `SKILL.md` 建議 200–500 行
- Reference 檔案提供詳細指引，SKILL.md 透過相對路徑引用
- 所有模板使用 Markdown 或 LaTeX 格式

## Cross-Reference 規則

- Skill 之間可透過相對路徑互相引用：`../paper-writing/SKILL.md`
- 共享資源放在 `shared/` 目錄
- 每個 Skill 的 `references/` 僅存放該 Skill 專屬的參考資料

## 使用方式

1. 將本倉庫 clone 到工作目錄
2. 在 Claude Code 中開啟該目錄
3. 使用上方指令表中的 `/` 指令啟動對應 Skill
4. 依照現有材料和目標選擇 Skill Pipeline 的適用步驟
