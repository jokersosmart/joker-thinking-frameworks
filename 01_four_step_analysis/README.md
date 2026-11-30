# 四階分析框架 (Four-Step Analysis Framework)

**Author: Joker**

> 本模組原為獨立儲存庫 `four-step-analysis-framework`，現整合於 `joker-thinking-frameworks`。來源版本與檔案對照見上層 [MIGRATION.md](../MIGRATION.md)。

本倉庫是「四階分析」（或稱 4! 分析）思考框架的官方文件庫。它提供了一個結構化的方法，用於在啟動或執行任何任務之前進行全面的規劃與分析。

## 倉庫內容

*   **[guide.md](guide.md)**: 詳細說明四階分析的核心概念、序列式與平行式思考、快速／標準／深度的選擇方式、可直接使用的提問模板，以及完整範例。

*   **[skill/SKILL.md](skill/SKILL.md)**: 這是一個 Skill，它將四階分析框架封裝成一個可供直接使用的技能。您可以將此 Skill 加入您的技能庫，以便在需要時快速調用此分析框架。

## 如何使用

1.  **閱讀指南**: 建議先從 `guide.md` 開始，依任務風險與複雜度選擇快速、標準或深度分析。
2.  **安裝 Skill**: 將 `skill/` 目錄下的 `SKILL.md` 添加到您的技能庫中。
3.  **應用框架**: 在您的日常工作、專案規劃或決策過程中，應用此框架進行思考。

## 在上層框架中的位置

4! 是**廣度引擎**：負責把一件事攤成「兩面 × 三階段 × 四元素」的 12 格矩陣。它只負責看得全，不負責問得深；深度由 [`02_recursive_engine`](../02_recursive_engine/) 接手。完整調度順序見 [`ROUTER.md`](../ROUTER.md)。
