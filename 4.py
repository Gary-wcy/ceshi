import pandas as pd
import numpy as np

# ---------------------- 数据加载与初始化（复用Part 1代码）----------------------
cities_df = pd.read_csv('cities_clean.csv')
city_id_to_name = dict(zip(cities_df['Id'], cities_df['City']))
city_name_to_id = dict(zip(cities_df['City'], cities_df['Id']))
all_city_ids = cities_df['Id'].tolist()
hangzhou_id = city_name_to_id['Hangzhou']

# 加载距离网络并构建邻接矩阵
network_df = pd.read_csv('network_clean.csv')
id_to_index = {city_id: idx for idx, city_id in enumerate(all_city_ids)}
city_count = len(all_city_ids)
distance_matrix = np.full((city_count, city_count), float('inf'))
for _, row in network_df.iterrows():
    start_id = row['start_id']
    end_id = row['end_id']
    dist = row['distance(km)']
    start_idx = id_to_index[start_id]
    end_idx = id_to_index[end_id]
    distance_matrix[start_idx][end_idx] = dist

# ---------------------- Part 1：贪心算法实现（复用，用于生成初始解）----------------------
def tsp_greedy_algorithm(city_id_to_name, id_to_index, distance_matrix, hangzhou_id, all_city_ids):
    path_ids = []
    visited_ids = set()
    total_distance = 0.0
    current_id = hangzhou_id
    path_ids.append(current_id)
    visited_ids.add(current_id)

    while len(path_ids) < len(all_city_ids):
        current_idx = id_to_index[current_id]
        min_dist = float('inf')
        next_id = None
        for city_id in all_city_ids:
            if city_id not in visited_ids:
                city_idx = id_to_index[city_id]
                dist = distance_matrix[current_idx][city_idx]
                if dist < min_dist:
                    min_dist = dist
                    next_id = city_id
        path_ids.append(next_id)
        visited_ids.add(next_id)
        total_distance += min_dist
        current_id = next_id

    # 闭合回路
    last_idx = id_to_index[path_ids[-1]]
    hangzhou_idx = id_to_index[hangzhou_id]
    return_dist = distance_matrix[last_idx][hangzhou_idx]
    total_distance += return_dist
    path_ids.append(hangzhou_id)
    path_names = [city_id_to_name[city_id] for city_id in path_ids]
    return path_names, total_distance, path_ids

# ---------------------- Part 2：邻域搜索（2-opt）算法实现 ----------------------
def tsp_neighborhood_search_2opt(initial_path_ids, city_id_to_name, id_to_index, distance_matrix, hangzhou_id, max_iterations=1000):
    """
    TSP邻域搜索算法（2-opt策略）
    参数：
        initial_path_ids: 初始路径的城市ID序列（不含最后一个杭州，长度=50）
        city_id_to_name: 城市ID→名称映射
        id_to_index: 城市ID→矩阵索引映射
        distance_matrix: 城市间距离邻接矩阵
        hangzhou_id: 杭州的城市ID
        max_iterations: 最大迭代次数
    返回：
        optimized_path_names: 优化后的城市名称路径（含闭合回路）
        optimized_total_distance: 优化后的总距离
        optimized_path_ids: 优化后的城市ID路径（含闭合回路）
    """
    current_path = initial_path_ids.copy()

    # 辅助函数：计算路径总距离（含返回杭州的闭合距离）
    def calculate_total_distance(path):
        total = 0.0
        # 计算路径中相邻城市的距离
        for i in range(len(path) - 1):
            start_id = path[i]
            end_id = path[i+1]
            start_idx = id_to_index[start_id]
            end_idx = id_to_index[end_id]
            total += distance_matrix[start_idx][end_idx]
        # 加上最后一个城市返回杭州的距离
        last_id = path[-1]
        last_idx = id_to_index[last_id]
        hangzhou_idx = id_to_index[hangzhou_id]
        total += distance_matrix[last_idx][hangzhou_idx]
        return total

    current_total = calculate_total_distance(current_path)
    iteration = 0
    improved = True

    # 迭代优化
    while improved and iteration < max_iterations:
        improved = False
        best_neighbor = current_path.copy()
        best_neighbor_total = current_total

        # 遍历所有2-opt邻域解（i < j，避免重复）
        for i in range(len(current_path) - 1):
            for j in range(i + 1, len(current_path)):
                # 生成2-opt邻域解：反转i到j的子路径
                neighbor_path = current_path[:i] + current_path[i:j+1][::-1] + current_path[j+1:]
                # 计算邻域解的总距离
                neighbor_total = calculate_total_distance(neighbor_path)
                # 更新最优邻域解
                if neighbor_total < best_neighbor_total:
                    best_neighbor = neighbor_path
                    best_neighbor_total = neighbor_total
                    improved = True  # 标记存在改进

        # 若找到更优解，更新当前解
        if improved:
            current_path = best_neighbor
            current_total = best_neighbor_total

        iteration += 1

    # 生成闭合回路（添加杭州作为终点）
    optimized_path_ids = current_path + [hangzhou_id]
    optimized_path_names = [city_id_to_name[city_id] for city_id in optimized_path_ids]
    return optimized_path_names, current_total, optimized_path_ids

# ---------------------- 运行与结果输出 ----------------------
if __name__ == "__main__":
    # 1. 运行贪心算法得到初始解
    path_names_greedy, total_distance_greedy, path_ids_greedy = tsp_greedy_algorithm(
        city_id_to_name=city_id_to_name,
        id_to_index=id_to_index,
        distance_matrix=distance_matrix,
        hangzhou_id=hangzhou_id,
        all_city_ids=all_city_ids
    )

    # 2. 提取初始路径（不含最后一个杭州，用于邻域搜索）
    initial_path_ids = path_ids_greedy[:-1]

    # 3. 运行邻域搜索（2-opt）算法
    path_names_2opt, total_distance_2opt, path_ids_2opt = tsp_neighborhood_search_2opt(
        initial_path_ids=initial_path_ids,
        city_id_to_name=city_id_to_name,
        id_to_index=id_to_index,
        distance_matrix=distance_matrix,
        hangzhou_id=hangzhou_id,
        max_iterations=1000
    )

    # 4. 输出结果对比
    print("="*80)
    print("TSP贪心算法（初始解）结果")
    print("="*80)
    print(f"总路径长度：{total_distance_greedy:.2f} 公里")
    print(f"访问路径（前20站）：{' → '.join(path_names_greedy[:20])} → ...")
    print("="*80)

    print("\n" + "="*80)
    print("TSP邻域搜索算法（2-opt策略）结果")
    print("="*80)
    print(f"贪心初始解总距离：{total_distance_greedy:.2f} 公里")
    print(f"2-opt优化后总距离：{total_distance_2opt:.2f} 公里")
    print(f"优化幅度：{total_distance_greedy - total_distance_2opt:.2f} 公里")
    print(f"优化率：{(total_distance_greedy - total_distance_2opt)/total_distance_greedy:.2%}")
    print(f"\n完整访问路径（含闭合回路，共{len(path_names_2opt)}个节点）：")
    for i in range(0, len(path_names_2opt), 10):
        segment = path_names_2opt[i:i+10]
        print(f"   第{i+1}-{min(i+10, len(path_names_2opt))}站：{' → '.join(segment)}")
    print("="*80)