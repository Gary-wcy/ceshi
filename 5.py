import time
import math
import pandas as pd

def generate_worst_case_array(n):
    if n == 1:
        return [1]
    mid = n // 2
    left = generate_worst_case_array(mid)
    right = [x + 1 for x in left]
    return left + right

def bubble_sort(arr):
    n = len(arr)
    count = 0
    sorted_arr = arr.copy()
    for i in range(n - 1):
        for j in range(n - 1 - i):
            count += 1
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
    return sorted_arr, count

def merge(left, right):
    merged = []
    i = j = 0
    count = 0
    while i < len(left) and j < len(right):
        count += 1
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged, count

def merge_sort(arr):
    if len(arr) <= 1:
        return arr.copy(), 0
    mid = len(arr) // 2
    left_sorted, count_left = merge_sort(arr[:mid])
    right_sorted, count_right = merge_sort(arr[mid:])
    merged_sorted, count_merge = merge(left_sorted, right_sorted)
    return merged_sorted, count_left + count_right + count_merge

def run_corrected_tests():
    test_sizes = [2**10, 2**11, 2**12]
    results = []

    print("=== 开始 ===")
    for n in test_sizes:
        arr_bubble = list(range(n, 0, -1))  # 逆序：[n, n-1, ..., 1]
        start_init_b = time.perf_counter()  # 高精度计时
        arr_bubble_copy = arr_bubble.copy()
        init_time_b = time.perf_counter() - start_init_b

        # 排序+计时
        start_sort_b = time.perf_counter()
        sorted_b, count_b = bubble_sort(arr_bubble_copy)
        sort_time_b = time.perf_counter() - start_sort_b

        theory_b = n * (n - 1) // 2
        c_b = sort_time_b / count_b if count_b != 0 else 0
        init_ratio_b = (init_time_b / (init_time_b + sort_time_b)) * 100 if (init_time_b + sort_time_b) != 0 else 0

        results.append({
            "算法": "冒泡排序",
            "n": n,
            "初始化时间(s)": init_time_b,
            "排序时间(s)": sort_time_b,
            "实际比较次数": count_b,
            "理论比较次数": theory_b,
            "c值(s/次)": c_b,
            "初始化占比(%)": init_ratio_b
        })


        start_init_m = time.perf_counter()
        arr_merge = generate_worst_case_array(n)
        init_time_m = time.perf_counter() - start_init_m

        start_sort_m = time.perf_counter()
        sorted_m, count_m = merge_sort(arr_merge)
        sort_time_m = time.perf_counter() - start_sort_m

        theory_m = n * math.log2(n) - (n - 1)
        c_m = sort_time_m / count_m if count_m != 0 else 0
        init_ratio_m = (init_time_m / (init_time_m + sort_time_m)) * 100 if (init_time_m + sort_time_m) != 0 else 0

        results.append({
            "算法": "归并排序",
            "n": n,
            "初始化时间(s)": init_time_m,
            "排序时间(s)": sort_time_m,
            "实际比较次数": count_m,
            "理论比较次数": theory_m,
            "c值(s/次)": c_m,
            "初始化占比(%)": init_ratio_m
        })

    # 用科学计数法显示小数值
    df = pd.DataFrame(results)
    print("\n===结果===")
    print(df.to_string(
        index=False,
        float_format=lambda x: f"{x:.6e}" if x < 1e-3 else f"{x:.6f}"
    ))
    return df

if __name__ == "__main__":
    run_corrected_tests()