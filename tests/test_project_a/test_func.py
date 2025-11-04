"""
project_a 函数的单元测试
"""
import sys
import unittest
from pathlib import Path

# 添加项目根目录到 Python 路径
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from project_a.func import add


class TestAdd(unittest.TestCase):
    """测试 add 函数"""

    def test_add_positive_numbers(self):
        """测试两个正数相加"""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(10, 20), 30)

    def test_add_negative_numbers(self):
        """测试负数相加"""
        self.assertEqual(add(-1, -1), -2)
        self.assertEqual(add(-5, -10), -15)

    def test_add_mixed_numbers(self):
        """测试正数和负数相加"""
        self.assertEqual(add(5, -3), 2)
        self.assertEqual(add(-10, 15), 5)

    def test_add_zero(self):
        """测试零的加法"""
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(5, 0), 5)
        self.assertEqual(add(0, -5), -5)

    def test_add_floats(self):
        """测试浮点数相加"""
        self.assertAlmostEqual(add(1.5, 2.3), 3.8)
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)


if __name__ == "__main__":
    unittest.main()
