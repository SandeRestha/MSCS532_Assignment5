import random
import time
import sys

# Increase recursion limit to avoid crash in worst case
sys.setrecursionlimit(20000)


# Partition function: places pivot in correct position
def partition(arr, low, high):
    pivot = arr[high]  # choose last element as pivot
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    # move pivot to correct place
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# Deterministic Quicksort (last element as pivot)
def quicksort(arr, low, high):
    if low < high:
        pivot_index = partition(arr, low, high)

        # recursively sort left and right
        quicksort(arr, low, pivot_index - 1)
        quicksort(arr, pivot_index + 1, high)


# Randomized pivot selection
def randomized_partition(arr, low, high):
    rand_index = random.randint(low, high)
    arr[rand_index], arr[high] = arr[high], arr[rand_index]
    return partition(arr, low, high)


# Randomized Quicksort
def randomized_quicksort(arr, low, high):
    if low < high:
        pivot_index = randomized_partition(arr, low, high)

        # recursively sort both sides
        randomized_quicksort(arr, low, pivot_index - 1)
        randomized_quicksort(arr, pivot_index + 1, high)


# Run sorting and measure time
def run_sort(sort_func, data):
    arr = data.copy()
    start = time.perf_counter()
    sort_func(arr, 0, len(arr) - 1)
    end = time.perf_counter()
    return arr, end - start


# Generate different types of input data
def generate_data(size, dtype):
    if dtype == "random":
        return [random.randint(1, 100000) for _ in range(size)]
    elif dtype == "sorted":
        return list(range(size))
    elif dtype == "reverse":
        return list(range(size, 0, -1))


# Main experiment loop
def main():
    sizes = [1000, 5000, 10000]
    types = ["random", "sorted", "reverse"]

    for size in sizes:
        print(f"\nArray size: {size}")
        print("-" * 40)

        for t in types:
            data = generate_data(size, t)

            # run both versions
            d_sorted, d_time = run_sort(quicksort, data)
            r_sorted, r_time = run_sort(randomized_quicksort, data)

            # print results
            print(f"{t} input:")
            print(f"Deterministic: {d_time:.6f}s")
            print(f"Randomized:    {r_time:.6f}s")
            print()


if __name__ == "__main__":
    main()