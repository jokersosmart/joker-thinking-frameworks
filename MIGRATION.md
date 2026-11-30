# 來源與遷移紀錄

本儲存庫由五個既有 repo 整合而成，整合日 2026-11-30。原始檔案全部保留，只修正會因搬移而失效的相對路徑。

## 對照表

| 來源 repo | Commit | 最後提交 | 整合至 | 角色 |
|---|---|---|---|---|
| [four-step-analysis-framework](https://github.com/jokersosmart/four-step-analysis-framework) | `ce08dab` | 2026-10-26 | `01_four_step_analysis/` | 廣度引擎 |
| [recursive-analysis-engine-skill](https://github.com/jokersosmart/recursive-analysis-engine-skill) | `5775e6b` | 2026-02-27 | `02_recursive_engine/` | 深度引擎 |
| [xiang-qing-chu-analysis](https://github.com/jokersosmart/xiang-qing-chu-analysis) | `93dcc49` | 2026-08-27 | `03_xiang_qing_chu/` | 調度層 |
| [joker-decision-archive](https://github.com/jokersosmart/joker-decision-archive) | `c6805ab` | 2026-11-03 | `04_decision_cases/` | 校準層 |
| [fermi-estimation-practice](https://github.com/jokersosmart/fermi-estimation-practice) | `0859c23` | 2026-05-15 | `05_fermi_practice/` | 數量感層 |

## 檔案變動

| 原始路徑 | 新路徑 | 變動 |
|---|---|---|
| `four-step-analysis-framework/guide.md` | `01_four_step_analysis/guide.md` | 原樣 |
| `four-step-analysis-framework/README.md` | `01_four_step_analysis/README.md` | 修正 `/guide.md`、`/skills/four-step-analysis/` 連結；加上來源註記與定位說明 |
| `four-step-analysis-framework/skills/four-step-analysis/SKILL.md` | `01_four_step_analysis/skill/SKILL.md` | 原樣（目錄改名） |
| `recursive-analysis-engine-skill/SKILL.md` | `02_recursive_engine/SKILL.md` | 將 `/home/ubuntu/skills/...` 絕對路徑改為相對路徑；加上定位說明 |
| `recursive-analysis-engine-skill/references/master-prompt-template.md` | `02_recursive_engine/references/master-prompt-template.md` | 原樣 |
| `xiang-qing-chu-analysis/**` | `03_xiang_qing_chu/**` | 原樣（含 LICENSE、CHANGELOG、examples、scripts） |
| `joker-decision-archive/**` | `04_decision_cases/**` | 原樣 |
| `fermi-estimation-practice/**` | `05_fermi_practice/**` | 原樣 |

## 新增檔案

`README.md`、`ROUTER.md`、`BOOK.md`、`READING_CHECKLIST.md`、`MIGRATION.md`、`CHANGELOG.md`、`LICENSE`、`skills/thinking-frameworks/`、`scripts/build_book.py`。

## 同步規則

1. 本儲存庫自整合日起為**唯一真實來源**，新修訂直接在此提交。
2. 原五個 repo 保留為歷史封存，不再雙向同步，避免同一份規則出現兩個版本。
3. 若要廢止某個原始 repo，先確認本儲存庫的對應模組已包含其全部內容（見上表「檔案變動」），再在該 repo 的 README 標註「已整合至 joker-thinking-frameworks」。
4. 模組內容若有變更，需同步更新 `BOOK.md`（執行 `python3 scripts/build_book.py`）與 `CHANGELOG.md`。

## 未納入範圍

思考習慣清單本體（76 條）與其分類研究不在本儲存庫，權威來源為 [`thought`](https://github.com/jokersosmart/thought)，分類研究在 `thinking-habits-taxonomy`。本儲存庫只處理「方法層」。
