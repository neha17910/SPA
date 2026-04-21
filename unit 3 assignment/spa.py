# Student Name: Neha
# Roll No.: 2501730466
# Section: G
# Assignment: Unit-3 Sorting Performance Analyzer (SPA)

import time
import random
import sys

# Increase recursion depth for Quick Sort on sorted lists
sys.setrecursionlimit(15000)

# --- TASK 1: Sorting Algorithms From Scratch ---

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)

def partition(arr, low, high):
    # Using last element as pivot per instructions
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

# --- TASK 2: Performance Measurement ---

def measure_time(sort_func, arr, is_quick=False):
    copy_arr = arr.copy()
    start_time = time.time()
    if is_quick:
        sort_func(copy_arr, 0, len(copy_arr) - 1)
    else:
        sort_func(copy_arr)
    end_time = time.time()
    return (end_time - start_time) * 1000 # Convert to milliseconds

def dataset_generator():
    sizes = [1000, 5000, 10000]
    datasets = {}
    for size in sizes:
        datasets[f"Random_{size}"] = [random.randint(1, 100000) for _ in range(size)]
        datasets[f"Sorted_{size}"] = sorted(datasets[f"Random_{size}"])
        datasets[f"Reverse_{size}"] = datasets[f"Sorted_{size}"][::-1]
    return datasets

if __name__ == "__main__":
    print(f"--- SPA Execution: Neha (2501730466) ---")
    
    # Correctness Check
    test_list = [5, 2, 9, 1, 5, 6]
    print(f"\nCorrectness Check: Input {test_list}")
    print(f"Insertion Sort: {insertion_sort(test_list.copy())}")
    print(f"Merge Sort:     {merge_sort(test_list.copy())}")
    qs_test = test_list.copy()
    quick_sort(qs_test, 0, len(qs_test)-1)
    print(f"Quick Sort:     {qs_test}")

    # Running Experiments
    data = dataset_generator()
    results = []
    
    print("\nMeasuring Performance (Times in ms)...")
    print(f"{'Dataset':<20} | {'Insertion':<10} | {'Merge':<10} | {'Quick':<10}")
    print("-" * 60)
    
    for name, arr in data.items():
        t_ins = measure_time(insertion_sort, arr)
        t_mrg = measure_time(merge_sort, arr)
        # Avoid QuickSort crash on large sorted/reverse lists if recursion limit is hit
        try:
            t_qck = measure_time(quick_sort, arr, True)
        except RecursionError:
            t_qck = "TimedOut"
            
        print(f"{name:<20} | {t_ins:>10.2f} | {t_mrg:>10.2f} | {t_qck if isinstance(t_qck, str) else f'{t_qck:.2f}':>10}")