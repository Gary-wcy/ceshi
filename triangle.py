def classify_triangle(a, b, c):
    """
    判断三角形类型
    返回值：
    - "equilateral": 等边三角形
    - "isosceles": 等腰三角形
    - "scalene": 普通三角形
    - "not_a_triangle": 不是三角形
    """
    # 检查是否为正数
    if a <= 0 or b <= 0 or c <= 0:
        return "not_a_triangle"

    if a + b <= c:
        return "not_a_triangle"
    # 判断等边三角形
    if a == b == c:
        return "equilateral"

    if a == b or b == c:
        return "isosceles"
    # 普通三角形
    return "scalene"