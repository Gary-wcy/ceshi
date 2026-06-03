import pandas as pd
import numpy as np

# 1. 读取单列数据（首行是表头，无需设置 header=None）
cities_raw = pd.read_csv('network.csv', header=None)  # 先整体读为单列
cities_raw.columns = ['single_column']  # 给单列命名

# 2. 提取首行作为列名，剩余行作为数据
header = cities_raw['single_column'].iloc[0]  # 首行："Id;City;Lat;Long"
data_rows = cities_raw['single_column'].iloc[1:]  # 从第2行开始是真实数据

# 3. 按英文分号 ";" 分割数据行，生成4列DataFrame
cities_split = data_rows.str.split(pat=";", expand=True)
# 用首行表头命名列（匹配4列：Id/City/Lat/Long）
cities_split.columns = header.split(";")

# 4. 查看分割结果（验证是否正确）
print("=== 分割后数据信息 ===")
print(f"数据形状：{cities_split.shape}")  # 预期 (50,4)（50个城市，4列）
print(f"列名：{cities_split.columns.tolist()}")  # 预期 ['Id', 'City', 'Lat', 'Long']start_id;start_city;end_id;end_city;distance(km)
print("\n=== 分割后前10行数据（含英文城市名）===")
print(cities_split.head(10))

# 9. 数据清洗：删除ID/Lat/Long为空的无效行
cities_clean = cities_split.dropna(subset=['start_id', 'start_city', 'end_id', 'end_city','distance(km)'])
print(f"\n=== 数据清洗结果 ===")
print(f"清洗前数据行数：{len(cities_split)}")
print(f"清洗后数据行数：{len(cities_clean)}")  # 预期50行（完整城市数据）

# 10. 保存清洗后的数据（含表头，便于后续查看）
output_path = 'network_clean.csv'
cities_clean.to_csv(output_path, index=False, encoding='utf-8')
print(f"\n✅ 清洗后的数据已保存至：{output_path}")
print(f"保存的列：{cities_clean.columns.tolist()}")