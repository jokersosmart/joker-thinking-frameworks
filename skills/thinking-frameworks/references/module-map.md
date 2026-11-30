# 模組對照表

| 模組 | 角色 | 進入檔案 | 深入檔案 |
|---|---|---|---|
| 01 四階分析 | 廣度引擎 | `01_four_step_analysis/guide.md` | `01_four_step_analysis/skill/SKILL.md` |
| 02 遞迴引擎 | 深度引擎 | `02_recursive_engine/SKILL.md` | `02_recursive_engine/references/master-prompt-template.md` |
| 03 想清楚分析 | 調度層 | `03_xiang_qing_chu/SKILL.md` | `references/workflow.md`、`references/output-spec.md`、`templates/` |
| 04 決策案例庫 | 校準層 | `04_decision_cases/README.md` | `conversation.md`、`sources.md` |
| 05 費米估算 | 數量感層 | `05_fermi_practice/README.md` | `01_hsr_passengers.md` 至 `09_dental_clinics.md`、`費估.md` |

## 依需求挑檔

- 只想快速掃一件事：`01_four_step_analysis/guide.md` 的「快速啟動的三個問題」。
- 要跟人協商：`01_four_step_analysis/guide.md` 的平行式段落。
- 要寫多層根因報告：`02_recursive_engine/SKILL.md` 全文。
- 要整理逐字稿：`03_xiang_qing_chu/references/workflow.md` 加 `templates/analysis-template.md`。
- 要檢查分析稿是否合格：`03_xiang_qing_chu/scripts/validate_analysis.py`。
- 要判斷決策類型：`03_xiang_qing_chu/templates/decision-record.md`。
- 要估算數量：`05_fermi_practice/README.md` 的常識資料庫與滾雪球機制。

## 安裝注意

技能只依賴相對路徑。若只複製 `skills/thinking-frameworks/` 到技能目錄，需同時把 `01_` 至 `05_` 模組資料夾放在可讀取的位置，或把 `SKILL.md` 內的相對路徑改為絕對路徑。
