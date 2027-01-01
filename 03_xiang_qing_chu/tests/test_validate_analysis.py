"""Synthetic tests for the deep-output structural gate; never a truth test."""
from pathlib import Path
import importlib.util
import subprocess
import sys
import tempfile
import unittest

MODULE = Path(__file__).resolve().parents[1] / "scripts/validate_analysis.py"
SPEC = importlib.util.spec_from_file_location("validate_analysis", MODULE)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)
SAMPLE = """# 物流延遲分析

**4! 思考模式**：平行式；理由：同時比較供需。

## 一、分析任務與真正問題
初始狀態：測試資料顯示本週五件延遲。目標狀態：下週比較班次前後的延遲次數。
限制：只有七天記錄，不能推論長期效果。

## 二、本次使用的尺度
廣度尺度用來找出不同班次的共同限制，避免只看單一人員。

## 三、材料清理與主題地圖
從合成工單 A1 至 A10 取得事件順序、來源索引和時間。

## 四、一頁結論
增加交接確認可能減少漏件，但需先測量重複輸入造成的延遲。

## 五、逐章／逐段整理
第一段有一個未確認的交接點，記錄於合成工單 A3。

## 六、全面分析
【明示】A3 顯示交接缺資料。
【推論】缺資料可能使下一班重複查詢。
替代解釋：排班變更也可能增加等待。
可移植性：僅適用有交接記錄的流程。

## 七、4! 分析
### 自己
| 時間 | Input data | Input control | Library | Output |
|---|---|---|---|---|
| 現在 | 工單記錄 | 限制工時 | 記錄規範 | 交接指標 |
### 別人
過去、現在、未來分別由不同主管評估。Output 提供下一輪 Input data。

## 八、4!×五何法遞迴
## 循環 Loop 1：班次資料
收斂結果：欄位定義不一致，應補一個共同檢核。
### 停止條件
下一輪已無新增原因時停止。

## 九、固理分析
選擇型：主管可在 2 個排班方案中選擇。混合型：工時限制仍不可控。

## 十、思考習慣
主要習慣驗證每筆事件的來源，輔助習慣比較對照組。

## 十一、遷移方案
最小可逆實驗：兩組合成工單，分別增加與不增加交接確認。
成功標準：比較缺件數，若延遲增加即停止。

## 十二、待驗證事項與參考資料
【待驗證】交接確認是否真的降低延遲，需用另一週資料核對。
"""
def remove_summary(replacement=""):
    return SAMPLE.replace("## 四、一頁結論\n增加交接確認可能減少漏件，但需先測量重複輸入造成的延遲。\n", replacement)

class Validate(unittest.TestCase):
    def check(self, text, expected):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "合成.md"
            path.write_text(text, encoding="utf-8")
            result = validator.validate(path)
            self.assertEqual(result[0], expected, result)
            return result

    def test_positive(self):
        self.check(SAMPLE, True)

    def test_alias_heading_and_numbering(self):
        text = SAMPLE.replace("## 一、分析任務與真正問題", "## 1. 問題定義")
        text = text.replace("## 二、本次使用的尺度", "## 2) 尺度清單")
        text = text.replace("## 四、一頁結論", "## 4. 一頁總結")
        self.check(text, True)

    def test_explicit_waiver(self):
        text = SAMPLE.replace("選擇型：主管可在 2 個排班方案中選擇。混合型：工時限制仍不可控。", "不適用：本素材只有機器測試結果，未描述任何實際決策。")
        self.check(text, True)

    def test_bare_waiver(self):
        self.check(SAMPLE.replace("選擇型：主管可在 2 個排班方案中選擇。混合型：工時限制仍不可控。", "資料不足"), False)

    def test_raw_template(self):
        template = MODULE.parents[1] / "templates/analysis-template.md"
        self.check(template.read_text(encoding="utf-8"), False)

    def test_missing_summary(self):
        self.check(remove_summary(), False)

    def test_empty_summary(self):
        self.check(remove_summary("## 四、一頁結論\n"), False)

    def test_placeholder(self):
        self.check(remove_summary("## 四、一頁結論\n{{填寫結論}}\n"), False)

    def test_section_only_keywords(self):
        self.check(remove_summary("## 四、一頁結論\n一頁結論 一段結論 核心命題\n"), False)

    def test_table_header_only(self):
        self.check(remove_summary("## 四、一頁結論\n| 核心命題 | 依據 |\n|---|---|\n"), False)

    def test_toc_only(self):
        self.check(remove_summary("## 四、一頁結論\n- [結論](#一頁結論)\n"), False)

    def test_fenced_section(self):
        for fence in ("```", "~~~"):
            with self.subTest(fence=fence):
                self.check(remove_summary(fence+"markdown\n## 四、一頁結論\n增加交接可能減少漏件。\n"+fence+"\n"), False)

    def test_quoted_fenced_section(self):
        self.check(remove_summary("> ```md\n> ## 四、一頁結論\n> 偽裝的完整結論文字。\n> ```\n"), False)

    def test_comment_section(self):
        self.check(remove_summary("<!--\n## 四、一頁結論\n偽裝的完整結論文字。\n-->\n"), False)

    def test_fence_inside_comment_does_not_hide_real_sections(self):
        self.check(SAMPLE.replace("## 四、一頁結論", "<!--\n```md\n不應讓實際章節消失。\n-->\n## 四、一頁結論"), True)

    def test_comment_inside_fence_does_not_hide_real_sections(self):
        self.check(SAMPLE.replace("## 四、一頁結論", "~~~md\n<!--\n~~~\n## 四、一頁結論"), True)

    def test_unfilled_table_row_is_not_data(self):
        self.check(remove_summary("## 四、一頁結論\n| 核心命題 | 具體案例 |\n|---|---|\n| 待填資料 | {{輸入}} |\n"), False)

    def test_keyword_spam(self):
        self.check(" ".join(term[0] for groups in validator.REQUIRED_GROUPS.values() for term in groups) + " 平行式", False)

    def test_terms_in_wrong_section(self):
        text = SAMPLE.replace("初始狀態：", "目前：").replace("## 四、一頁結論", "## 四、一頁結論\n初始狀態：其他章節不可以代替問題定義。")
        self.check(text, False)

    def test_missing_evidence_marker(self):
        self.check(SAMPLE.replace("【推論】", "推論一詞："), False)

    def test_cli_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test.md"
            path.write_text(SAMPLE, encoding="utf-8")
            a = subprocess.run([sys.executable, str(MODULE), str(path)], capture_output=True, text=True)
            self.assertEqual(a.returncode, 0, a.stdout+a.stderr)
            self.assertIn("PASS:", a.stdout)
            path.write_text(remove_summary(), encoding="utf-8")
            b = subprocess.run([sys.executable, str(MODULE), str(path)], capture_output=True, text=True)
            self.assertEqual(b.returncode, 1, b.stdout+b.stderr)
            self.assertIn("FAIL:", b.stdout)
            c = subprocess.run([sys.executable, str(MODULE)], capture_output=True, text=True)
            self.assertEqual(c.returncode, 2)
            self.assertIn("Usage:", c.stderr)

if __name__ == "__main__":
    unittest.main()
