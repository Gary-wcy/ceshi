import pytest
from triangle import classify_triangle  # 请将your_module替换为实际的模块名


class TestClassifyTriangle:
    # 测试不是三角形的情况
    @pytest.mark.parametrize("a, b, c, expected", [
        # 边长为0的情况
        (0, 1, 1, "not_a_triangle"),
        (1, 0, 1, "not_a_triangle"),
        (1, 1, 0, "not_a_triangle"),
        (0, 0, 0, "not_a_triangle"),

        # 边长为负数的情况
        (-1, 1, 1, "not_a_triangle"),
        (1, -1, 1, "not_a_triangle"),
        (1, 1, -1, "not_a_triangle"),
        (-2, -3, -4, "not_a_triangle"),

        # 两边之和等于第三边（根据函数逻辑，仅a+b<=c会被检测）
        (1, 1, 2, "not_a_triangle"),
        (2, 3, 5, "not_a_triangle"),

        # 两边之和小于第三边（根据函数逻辑，仅a+b<=c会被检测）
        (1, 1, 3, "not_a_triangle"),
        (2, 2, 5, "not_a_triangle"),
    ])
    def test_not_a_triangle(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected

    # 测试等边三角形
    @pytest.mark.parametrize("a, b, c, expected", [
        (1, 1, 1, "equilateral"),
        (5, 5, 5, "equilateral"),
        (100, 100, 100, "equilateral"),
    ])
    def test_equilateral_triangle(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected

    # 测试等腰三角形（根据函数逻辑，仅a==b或b==c会被检测）
    @pytest.mark.parametrize("a, b, c, expected", [
        # a == b的情况
        (2, 2, 3, "isosceles"),
        (5, 5, 8, "isosceles"),

        # b == c的情况
        (3, 4, 4, "isosceles"),
        (6, 7, 7, "isosceles"),
    ])
    def test_isosceles_triangle(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected

    # 测试普通三角形
    @pytest.mark.parametrize("a, b, c, expected", [
        (3, 4, 5, "scalene"),
        (5, 6, 7, "scalene"),
        (2, 3, 4, "scalene"),
    ])
    def test_scalene_triangle(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected

    # 测试函数未覆盖的边界情况（用于暴露函数bug）
    @pytest.mark.parametrize("a, b, c, expected", [
        # 注意：以下测试用例会失败，因为函数未检查a+c<=b和b+c<=a
        (1, 3, 1, "not_a_triangle"),  # a+c <= b
        (3, 1, 1, "not_a_triangle"),  # b+c <= a

        # 注意：以下测试用例会失败，因为函数未检查a==c的情况
        (2, 3, 2, "isosceles"),  # a == c
    ])
    def test_function_bugs(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected