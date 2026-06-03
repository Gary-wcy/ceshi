import pandas as pd
import numpy as np

# 1. 读取 cities.csv 并查看列名（关键：确认真实列名）
cities_df = pd.read_csv('cities_clean.csv')  # 路径请确认与你的文件一致
print("=== 你的 cities.csv 实际列名 ===")
print(cities_df.columns.tolist())  # 打印所有列名，例如可能是 ['Id', 'City'] 或 ['city_id', 'city_name']
print("\n=== 前5行数据预览 ===")
print(cities_df.head())  # 查看数据格式，确认城市ID和名称对应的列