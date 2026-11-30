# 變更紀錄

## 2026-11-30 — v1.0.0（整合首版）

**整合**

- 將五個獨立儲存庫合併為單一結構：`four-step-analysis-framework`、`recursive-analysis-engine-skill`、`xiang-qing-chu-analysis`、`joker-decision-archive`、`fermi-estimation-practice`。來源 commit 與檔案對照見 `MIGRATION.md`。
- 模組依角色重新命名為 `01_four_step_analysis`（廣度）、`02_recursive_engine`（深度）、`03_xiang_qing_chu`（調度）、`04_decision_cases`（校準）、`05_fermi_practice`（數量感）。
- 原始內容全部保留，僅修正兩處會因搬移而失效的路徑：`01_four_step_analysis/README.md` 的內部連結、`02_recursive_engine/SKILL.md` 的絕對路徑。

**新增**

- `README.md`：五模組定位、分層關係圖、三種用法。
- `ROUTER.md`：三題定深度、情境路由表、三層停止條件、六個反模式、三個走查。
- `skills/thinking-frameworks/`：統一調度技能，只做路由與品質閘門，方法仍指向各模組，避免規則出現兩份。
- `BOOK.md` 與 `scripts/build_book.py`：把八個核心章節自動彙編成一份長文，連結自動改寫為根目錄相對路徑。
- `READING_CHECKLIST.md`：38 節的閱讀與內化檢核表，含整合練習。
- `MIGRATION.md`：來源對照、檔案變動、後續同步規則。

**決策**

- 原五個 repo 保留為歷史封存，不雙向同步；本儲存庫自即日起為唯一真實來源。
- 思考習慣清單本體（76 條）不納入，仍以 `thought` 為權威來源；本儲存庫只處理方法層。
