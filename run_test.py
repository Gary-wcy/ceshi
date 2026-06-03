# run_test.py
from marshal_subject import (
    marshal_serialize,
    serialize_and_get_hash,
    is_stable,
    round_trip_correct
)

# ======================
# 1. 测试：基本数据
# ======================
test_obj = [1, 2, 3, "hello", 3.14]

print("测试对象：", test_obj)
print("序列化结果：", marshal_serialize(test_obj))
print("哈希值：", serialize_and_get_hash(test_obj))
print("是否稳定（多次序列化结果一样）：", is_stable(test_obj))
print("序列化后能正确还原：", round_trip_correct(test_obj))
print("-" * 50)

# ======================
# 2. 测试浮点数（重点！）
# ======================
test_float = float("nan")
print("测试 NaN:")
print("是否稳定：", is_stable(test_float))
print("能正确还原：", round_trip_correct(test_float))
print("-" * 50)

# ======================
# 3. 测试空数据
# ======================
empty = []
print("测试空列表：")
print("是否稳定：", is_stable(empty))
print("能正确还原：", round_trip_correct(empty))