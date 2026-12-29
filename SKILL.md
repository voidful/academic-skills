---
name: academic-research
description: "Route academic research tasks across reading, literature review, brainstorming, experiment design, analysis of existing results, proofs, paper writing, peer review and advisor fit. 從實驗、消融與失敗紀錄找 novelty、反直覺結論、系統成功的原因與可驗證的論文主線。支援繁中研究討論、英文論文與正式審稿。"
license: MIT
compatibility: Works with Claude Code, ChatGPT/Codex CLI, and Gemini CLI.
metadata:
  author: research-skills
  version: "1.1.0"
---

# Academic Research Skills Suite

一套完整的學術研究 Skill 套件，涵蓋從論文閱讀到撰寫、審稿的完整研究流程。支援 Claude Code、ChatGPT/Codex CLI、Gemini CLI。

---

## Skill 路由表

根據使用者的意圖，載入對應的子 Skill：

| 觸發條件 | 子 Skill | 路徑 | 說明 |
|----------|---------|------|------|
| `/read-paper`、讀論文、解釋論文、paper reading、看不懂這篇 | Paper Reading | [paper-reading/SKILL.md](paper-reading/SKILL.md) | 太奶角色論文導讀（繁中） |
| `/lit-review`、文獻回顧、survey、systematic review、related work、這 idea 有人做過嗎 | Literature Review | [literature-review/SKILL.md](literature-review/SKILL.md) | 系統性文獻回顧（可追溯、引用核實） |
| `/brainstorm`、想 idea、brainstorm、研究方向、下一步做什麼 | Idea Generation | [idea-generation/SKILL.md](idea-generation/SKILL.md) | 發散→搜索→收斂三階段構思 |
| `/experiment`、實驗設計、ablation、baseline、跑什麼實驗 | Experiment Design | [experiment-design/SKILL.md](experiment-design/SKILL.md) | 實驗設計與規劃 |
| `/analyze-results`、已有實驗找 novelty、分析消融、系統為何成功、反直覺結果、結果怎麼講成故事 | Result Analysis | [result-analysis/SKILL.md](result-analysis/SKILL.md) | 重算關鍵比較、拆解成功原因、挑選可辯護的主線 |
| `/prove`、數學證明、prove、theorem、推導 | Proof Writer | [proof-writer/SKILL.md](proof-writer/SKILL.md) | 理論推導與數學證明 |
| `/write-paper`、寫論文、paper writing、improve my paper、LaTeX | Paper Writing | [paper-writing/SKILL.md](paper-writing/SKILL.md) | 論文撰寫（頂會標準） |
| `/review`、review、審稿、reviewer 會怎麼說、這篇能上嗎 | Paper Review | [paper-review/SKILL.md](paper-review/SKILL.md) | 4 步驟學術審稿 |
| `/prof-fit`、教授分析、professor fit、professor-fit-analyzer、選指導教授、cold email、申請策略 | Professor Fit Analyser | [professor-fit-analyser/SKILL.md](professor-fit-analyser/SKILL.md) | 教授適配度分析與申請策略 |

斜線指令是本套件的路由提示，也接受自然語言。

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

## 決策清單

每個子 Skill 交付時，都附一份清單，列出使用者沒有指定、由你代為決定的事。影響結論最大的排最前面。每項編號，備選方案標字母，並標出採用的選項，使用者回「1b、3a」就能改。清單也包含你自行補上的定義、範圍和邊界條件。

選哪個子 Skill 也算一項，例如 `1 入口：a 先分析既有結果（採用）／b 直接設計新實驗`。各領域的例子見子 Skill。必須由研究者定案的事，仍依[人機協作檢查點](shared/human-in-the-loop.md)停下來問，不用清單代替。

## 語言慣例

- **預設語言**: 繁體中文（分析、解釋、討論）
- **英文場景**: LaTeX 生成、正式審稿輸出、數學符號與定理名稱
- **學術詞彙**: 參考 [shared/chinese-academic-glossary.md](shared/chinese-academic-glossary.md) 確保一致性

---

## 共享資源

- [shared/chinese-academic-glossary.md](shared/chinese-academic-glossary.md) — 中英學術詞彙對照
- [shared/conference-standards.md](shared/conference-standards.md) — 各頂會格式標準
- [shared/researcher-philosophies.md](shared/researcher-philosophies.md) — 研究者哲學與寫作風格
- [shared/human-academic-writing.md](shared/human-academic-writing.md) — 去除 LLM 痕跡與模板化寫法檢查
- [shared/research-pedagogy-playbook.md](shared/research-pedagogy-playbook.md) — Roadmap-first、black-box-first、概念圖與 benchmark 懷疑論
- [shared/research-integrity-checklist.md](shared/research-integrity-checklist.md) — 八種 AI 研究失敗模式與誠信攔截點（Gate A/B/C）
- [shared/rhetorical-robustness.md](shared/rhetorical-robustness.md) — AI 審稿修辭敏感性防護：六個修辭維度與 reviewer/writer 清單（arXiv:2608.08975）
- [shared/handoff-schema.md](shared/handoff-schema.md) — skill 間傳遞的研究交接護照
- [shared/human-in-the-loop.md](shared/human-in-the-loop.md) — 人機協作檢查點與協作深度量表

---

## 安裝與範例

將整個套件放在同一目錄以保留跨技能相對路徑，見 [README](README.md)。欲練習分析結果，使用[合成的串流辨識案例](result-analysis/references/worked-example.md)。
