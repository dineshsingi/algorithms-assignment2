import time
import tracemalloc
import random
import sys

sys.setrecursionlimit(200000)

# ─────────────────────────────────────────────
#  MERGE SORT
# ─────────────────────────────────────────────

def merge_sort(arr):
    """
    Divide-and-conquer sort. Returns a NEW sorted list.
    Time:  Θ(n log n) for ALL inputs (best, average, worst).
    Space: O(n) auxiliary memory for temporary merge buffers.
    """
    if len(arr) <= 1:
        return arr

    mid   = len(arr) // 2
    left  = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left, right):
    """Linear-time merge of two sorted arrays."""
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:   # <= preserves stability
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ─────────────────────────────────────────────
#  QUICK SORT
# ─────────────────────────────────────────────

def quick_sort(arr, low=0, high=None):
    """
    In-place randomised Quick Sort.
    Time:  Θ(n log n) average; O(n²) worst case (extremely rare with random pivot).
    Space: O(log n) stack frames on average.
    """
    if high is None:
        high = len(arr) - 1
    if low < high:
        pi = _partition(arr, low, high)
        quick_sort(arr, low,    pi - 1)
        quick_sort(arr, pi + 1, high)


def _partition(arr, low, high):
    """
    Lomuto scheme with randomised pivot.
    Swaps a random element into the last position, then partitions.
    """
    rand_idx = random.randint(low, high)
    arr[rand_idx], arr[high] = arr[high], arr[rand_idx]
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1




def benchmark(sort_fn, data):
    """Run sort_fn on a copy of data. Returns (time_ms, peak_kb)."""
    arr = data[:]                         # work on a copy, never modify original
    tracemalloc.start()
    t0 = time.perf_counter()

    if sort_fn.__name__ == 'quick_sort':
        sort_fn(arr)
    else:
        arr = sort_fn(arr)               # merge_sort returns a new list

    elapsed = (time.perf_counter() - t0) * 1000   # convert to milliseconds
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return elapsed, peak / 1024          # return (ms, KB)




sizes = [1_000, 5_000, 10_000, 50_000]

datasets = {
    'Random'        : lambda n: random.sample(range(n * 10), n),
    'Sorted'        : lambda n: list(range(n)),
    'Reverse-Sorted': lambda n: list(range(n, 0, -1)),
}



print(f"\n{'Dataset':<16} {'n':>6}  {'MS time(ms)':>12}  {'MS mem(KB)':>10}  {'QS time(ms)':>12}  {'QS mem(KB)':>10}")
print('-' * 74)

for dtype, gen in datasets.items():
    for n in sizes:
        data         = gen(n)
        ms_t, ms_m   = benchmark(merge_sort, data)
        qs_t, qs_m   = benchmark(quick_sort, data)
        print(f"{dtype:<16} {n:>6}  {ms_t:>12.2f}  {ms_m:>10.1f}  {qs_t:>12.2f}  {qs_m:>10.1f}")

print("\nDone! Copy these numbers into your Word document table.")