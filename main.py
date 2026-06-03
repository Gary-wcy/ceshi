import pandas as pd
import numpy as np


cities_df = pd.read_csv('cities_clean.csv')
# 构建映射字典：key=城市ID，value=城市名称
city_id_to_name = dict(zip(cities_df['Id'], cities_df['City']))

city_name_to_id = dict(zip(cities_df['City'], cities_df['Id']))

all_city_ids = cities_df['Id'].tolist()
# 确认起点
hangzhou_id = city_name_to_id['Hangzhou']
print("杭州ID：{hangzhou_id}")
print("总数量：{len(all_city_ids)}")  # 50

network_df = pd.read_csv('network_clean.csv')
# 初始化邻接矩阵：行/列均为城市ID，初始值设为无穷大（表示初始无连接）
city_count = len(all_city_ids)
# 先创建ID到矩阵索引的映射（避免ID不连续导致的矩阵浪费）
id_to_index = {city_id: idx for idx, city_id in enumerate(all_city_ids)}
distance_matrix = np.full((city_count, city_count), float('inf'))
for _, row in network_df.iterrows():
    start_id = row['start_id']
    end_id = row['end_id']
    dist = row['distance(km)']

    start_idx = id_to_index[start_id]
    end_idx = id_to_index[end_id]
    distance_matrix[start_idx][end_idx] = dist

shanghai_id = city_name_to_id['Shanghai']
hangzhou_idx = id_to_index[hangzhou_id]
shanghai_idx = id_to_index[shanghai_id]
print(f"杭州到上海：{distance_matrix[hangzhou_idx][shanghai_idx]} 公里")


def tsp_greedy_algorithm(city_id_to_name, id_to_index, distance_matrix, hangzhou_id, all_city_ids):
    """
    TSP贪心算法实现（最近邻策略）
    参数：
        city_id_to_name: 城市ID→名称映射
        id_to_index: 城市ID→矩阵索引映射
        distance_matrix: 城市间距离邻接矩阵
        hangzhou_id: 杭州的城市ID
        all_city_ids: 所有城市ID列表
    返回：
        path_with_names: 城市名称组成的路径（含闭合回路）
        total_distance: 总路径长度（公里）
        path_with_ids: 城市ID组成的路径（用于调试）
    """
    # 1. 初始化参数
    path_ids = []  # 存储路径的城市ID
    visited_ids = set()  # 存储已访问的城市ID
    total_distance = 0.0

    # 起点设为杭州
    current_id = hangzhou_id
    path_ids.append(current_id)
    visited_ids.add(current_id)

    # 2. 迭代：每次选择当前城市的最近未访问城市
    while len(path_ids) < len(all_city_ids):
        # 获取当前城市在矩阵中的索引
        current_idx = id_to_index[current_id]
        min_dist = float('inf')
        next_id = None  # 下一个要访问的城市ID

        # 遍历所有未访问城市，找最近邻
        for city_id in all_city_ids:
            if city_id not in visited_ids:
                city_idx = id_to_index[city_id]
                dist = distance_matrix[current_idx][city_idx]

                # 更新最小距离和下一个城市
                if dist < min_dist:
                    min_dist = dist
                    next_id = city_id

        # 更新路径、已访问集合、总距离和当前城市
        path_ids.append(next_id)
        visited_ids.add(next_id)
        total_distance += min_dist
        current_id = next_id

    # 3. 闭合回路：从最后一个城市返回杭州
    last_idx = id_to_index[path_ids[-1]]
    hangzhou_idx = id_to_index[hangzhou_id]
    return_dist = distance_matrix[last_idx][hangzhou_idx]
    total_distance += return_dist
    path_ids.append(hangzhou_id)  # 路径末尾添加杭州，形成闭环

    # 4. 转换路径为城市名称（提升可读性）
    path_names = [city_id_to_name[city_id] for city_id in path_ids]

    return path_names, total_distance, path_ids

# 运行TSP贪心算法
path_names, total_distance, path_ids = tsp_greedy_algorithm(
    city_id_to_name=city_id_to_name,
    id_to_index=id_to_index,
    distance_matrix=distance_matrix,
    hangzhou_id=hangzhou_id,
    all_city_ids=all_city_ids
)

# 输出结果
print("="*80)
print("TSP贪心算法（最近邻策略）结果")
print("="*80)
print(f"1. 总路径长度：{total_distance:.2f} 公里")
print(f"2. 完整访问路径（含闭合回路，共{len(path_names)}个节点）：")
# 分段打印路径（避免一行过长）
for i in range(0, len(path_names), 10):
    segment = path_names[i:i+10]
    print(f"   第{i+1}-{min(i+10, len(path_names))}站：{' → '.join(segment)}")
print("="*80)

