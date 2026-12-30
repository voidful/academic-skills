# Academic Research Skills

這套研究技能協助你從實驗裡找出**哪個原先合理的判斷需要改變，以及哪一組證據足以改變它**。分析與討論預設使用繁體中文，LaTeX 和正式審稿使用英文。

[使用說明](SKILL.md) · [實驗設計](experiment-design) · [結果分析](result-analysis) · [測試](tests)

## 已經跑完一批實驗

在開啟本套件的對話中，指定實驗目錄或附上資料，即可用下列方式提問。

```text
/analyze-results 請讀 runs/ 的主表、消融、失敗紀錄與原始設定。
系統在哪些條件下成功？找出最違反原先預期、也最能改變設計的結果。
比較最強的替代解釋，選出今天能寫的主線，再指出只補一個實驗該做什麼。
```

[結果分析](result-analysis/SKILL.md)會先重算可比的差值，再用[主張卡](shared/claim-card.md)分開追蹤效果、原因與適用範圍。缺少事前紀錄時保留探索性質。若資料只支持工程改善、負結果或還沒有明確差異，直接說明證據上限。

**合成示例**　串流字幕系統升級後，平均字元錯誤率從 12.0% 降至 8.5%。拆開改字權限與候選重排器，才發現不能改字時，重排反而使錯誤率上升 0.4 個百分點。這會改變團隊在哪種介面使用重排器。它還無法回答重排究竟修復了哪些字。

[查看四格比較、替代解釋與補驗設計](result-analysis/references/worked-example.md)，或在倉庫根目錄用 Python 3 重算合成資料。

```bash
python3 result-analysis/scripts/paired_contrasts.py \
  result-analysis/examples/streaming-synthetic.csv \
  --baseline base --candidate rerank --direction lower \
  --interaction locked editable
```

另一個[逐題歸因案例](result-analysis/references/gain-attribution.md)示範為什麼救回比例較高的那群問題，反而拖累了整套系統。從救回與新增錯誤推算何時該啟用第二次查詢，再到[論文寫作案例](paper-writing/references/advanced-techniques.md)看如何讓同一組比較貫穿圖表、引言與討論。

工具只計算配對差值與描述統計，無須安裝第三方函式庫。測試指令為 `python3 -B -m unittest discover -s tests -v`。

## 選擇研究步驟

從手上的材料進入任一步驟。斜線指令是套件內的路由提示，也可以直接描述需求。

| 指令 | 最適合的問題 | 交付 |
|---|---|---|
| [/read-paper](paper-reading/SKILL.md) | 這篇論文在講什麼？ | 太奶導讀、證據與限制 |
| [/lit-review](literature-review/SKILL.md) | 有人觀察過相同或相反的結果嗎？ | 可追溯的文獻表、近似工作與反例 |
| [/brainstorm](idea-generation/SKILL.md) | 哪個矛盾值得追？ | 可推翻的預測與一頁提案 |
| [/experiment](experiment-design/SKILL.md) | 兩個解釋在哪個測試會得到不同結果？ | 關鍵對照、判讀規則與[計畫模板](experiment-design/templates/experiment-plan.md) |
| [/analyze-results](result-analysis/SKILL.md) | 為何成功、何時失效，什麼值得寫？ | 候選主張、證據邊界、下一項實驗 |
| [/prove](proof-writer/SKILL.md) | 哪些假設足以推出結論？ | 推導、證明與 LaTeX |
| [/write-paper](paper-writing/SKILL.md) | 哪張圖能讓讀者檢查這個結論？ | 主張、圖表與論文段落 |
| [/review](paper-review/SKILL.md) | 哪個質疑會改變審稿判斷？ | 四步審稿、可選的[同儕比較](paper-review/references/peer-comparison.md)和修稿重點 |
| [/prof-fit](professor-fit-analyser/SKILL.md) | 哪位指導教授適合我的題目與階段？ | 適配度分析與申請策略 |

實驗結果可回到設計階段，補足能區分原因的對照。純理論稿可直接從證明進入寫作。跨階段以[交接護照](shared/handoff-schema.md)保留主張編號與來源，依[誠信檢查表](shared/research-integrity-checklist.md)檢查實驗（A）、投稿前全文（B）和引用（C）。[人機協作檢查點](shared/human-in-the-loop.md)說明研究者需親自決定的事項。

## 安裝與使用

選擇一個環境，將整個倉庫放在同一目錄，以保留技能之間和 `shared/` 的相對連結。也可直接在工作區開啟本倉庫，請代理讀取[根入口](SKILL.md)、[Codex 調度器](AGENTS.md)或 [Claude Code 調度器](CLAUDE.md)。

```bash
# Codex
git clone https://github.com/voidful/academic-skills.git ~/.codex/skills/academic-research

# Claude Code
git clone https://github.com/voidful/academic-skills.git ~/.claude/skills/academic-research

# Gemini CLI
git clone https://github.com/voidful/academic-skills.git ~/.gemini/skills/academic-research
```

只在單一專案使用時，可把目的地改為該專案內對應的技能目錄。若介面沒有註冊斜線指令，直接指名根入口或子技能的 `SKILL.md`。

## 設計參考

- [P-Accept v4.1](https://github.com/mikutyan4/P-Accept/tree/76c3c35d7e3af03206a4de2fc0650980218cf9fc) 的事實萃取、科學價值與可信度分開評估、逐項裁決，延伸為從實驗規劃到修稿的主張追蹤。這套技能不會自動呼叫 P-Accept、上傳草稿或估算錄取機率。
- [Agent Skills 開放標準](https://agentskills.io/specification)
- [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs)
- [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)
- [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) 提供研究誠信、交接護照與協作深度量表的設計參考。

## License

[MIT](LICENSE)
