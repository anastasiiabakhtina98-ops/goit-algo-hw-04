import random
import timeit

# Генерація випадкових даних
SIZES = [1000, 5000, 10000]

def generate_datasets(sizes):
    datasets = {}
    for n in sizes:
        datasets[n] = [random.randint(0, n) for _ in range(n)]
    return datasets

# Реалізація алгоритмів сортування

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]
        merge_sort(L)
        merge_sort(R)
        i = j = k = 0
        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1
        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

def timsort(arr):
    return sorted(arr)

# Вимірювання часу за допомогою timeit

def run_benchmarks():
    datasets = generate_datasets(SIZES)
    results = []
    for n in SIZES:
        base = datasets[n]

        t_merge = timeit.timeit(
            stmt=lambda: merge_sort(base.copy()),
            number=3
        )
        t_insert = timeit.timeit(
            stmt=lambda: insertion_sort(base.copy()),
            number=3
        )
        t_timsort = timeit.timeit(
            stmt=lambda: timsort(base.copy()),
            number=3
        )

        results.append({
            "size": n,
            "merge_sort_s": t_merge,
            "insertion_sort_s": t_insert,
            "timsort_s": t_timsort,
        })
    return results

if __name__ == "__main__":
    res = run_benchmarks()
    for row in res:
        print(row)
