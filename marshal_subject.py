"""
被测试模块 marshal 序列化/反序列化封装
用于稳定性、一致性、确定性测试
相同输入 → 必须输出完全相同的二进制字节流
"""

import marshal
from typing import Any


def marshal_serialize(obj: Any) -> bytes:
    """
    将 Python 对象序列化为 marshal 二进制字节串
    核心测试点：相同输入必须永远返回相同 bytes
    """
    return marshal.dumps(obj)


def marshal_deserialize(data: bytes) -> Any:
    """
    将 marshal 字节串反序列化为 Python 对象
    测试点：反序列化后必须与原始对象逻辑等价
    """
    return marshal.loads(data)


def serialize_and_get_hash(obj: Any) -> int:
    """
    序列化并返回 bytes 的哈希值
    用于快速判断两次输出是否完全一致
    （哈希相同 = 二进制完全相同 = 测试通过）
    """
    serialized = marshal_serialize(obj)
    return hash(serialized)


def is_stable(obj: Any, rounds: int = 5) -> bool:
    """
    稳定性测试：
    同一对象连续序列化 N 次，输出是否完全一致？
    """
    first_hash = serialize_and_get_hash(obj)
    for _ in range(rounds - 1):
        current_hash = serialize_and_get_hash(obj)
        if current_hash != first_hash:
            return False
    return True


def round_trip_correct(obj: Any) -> bool:
    """
    正确性测试：
    序列化 → 反序列化 后是否与原对象一致
    """
    data = marshal_serialize(obj)
    restored = marshal_deserialize(data)

    # 特殊处理 float NaN / inf（无法直接 == 判断）
    if isinstance(obj, float):
        if obj != obj:  # NaN
            return restored != restored
        return obj == restored

    return obj == restored