"""
project_b 函数的单元测试
"""
import sys
import unittest
from io import StringIO
from pathlib import Path
from unittest.mock import patch

# 添加项目根目录到 Python 路径
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from project_b.func import log


class TestLog(unittest.TestCase):
    """测试 log 函数"""

    @patch("sys.stdout", new_callable=StringIO)
    def test_log_simple_text(self, mock_stdout):
        """测试简单文本输出"""
        log("Hello World")
        self.assertEqual(mock_stdout.getvalue(), "Hello World\n")

    @patch("sys.stdout", new_callable=StringIO)
    def test_log_empty_string(self, mock_stdout):
        """测试空字符串输出"""
        log("")
        self.assertEqual(mock_stdout.getvalue(), "\n")

    @patch("sys.stdout", new_callable=StringIO)
    def test_log_numbers(self, mock_stdout):
        """测试数字输出"""
        log(123)
        self.assertEqual(mock_stdout.getvalue(), "123\n")

    @patch("sys.stdout", new_callable=StringIO)
    def test_log_chinese_text(self, mock_stdout):
        """测试中文输出"""
        log("测试中文")
        self.assertEqual(mock_stdout.getvalue(), "测试中文\n")

    @patch("sys.stdout", new_callable=StringIO)
    def test_log_special_characters(self, mock_stdout):
        """测试特殊字符输出"""
        log("!@#$%^&*()")
        self.assertEqual(mock_stdout.getvalue(), "!@#$%^&*()\n")


if __name__ == "__main__":
    unittest.main()
