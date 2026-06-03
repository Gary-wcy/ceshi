import pytest
from triangle import classify_triangle  # 请将your_module替换为实际的模块名


class TestClassifyTriangle:
    #是否为正数测试
    @pytest.mark.parametrize("a, b, c, expected", [
        (0, 1, 1, "not_a_triangle"),
        (1, 0, 1, "not_a_triangle"),
        (1, 1, 0, "not_a_triangle"),
        (0, 0, 1, "not_a_triangle"),
        (0, 0, 0, "not_a_triangle"),
    ])
    def test_not_a_triangle(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected

    #测试两边和小于等于第三边
    @pytest.mark.parametrize("a, b, c, expected", [
        (1, 1, 3, "not_a_triangle"),
        (1, 2, 3, "not_a_triangle"),
        (1, 3, 1, "not_a_triangle"),
        (2, 1, 3, "not_a_triangle"),
        (3, 1, 1, "not_a_triangle"),
        (3, 2, 1, "not_a_triangle"),
        (3, 1, 2, "not_a_triangle"),
    ])
    def test_equilateral_triangle(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected

    # 测试等边三角形
    @pytest.mark.parametrize("a, b, c, expected", [
        (2, 2, 2, "equilateral"),

    ])
    def test_isosceles_triangle(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected

    # 测试等腰三角形
    @pytest.mark.parametrize("a, b, c, expected", [
        (2, 2, 1, "isosceles"),
        (1, 2, 2, "isosceles"),
        (2, 1, 2, "isosceles"),
    ])
    def test_scalene_triangle(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected

    #普通三角形
    @pytest.mark.parametrize("a, b, c, expected", [
        (3, 4, 5, "scalene"),
        (5, 4, 3, "scalene"),
        (3, 5, 4, "scalene"),
    ])
    def test_function_bugs(self, a, b, c, expected):
        assert classify_triangle(a, b, c) == expected