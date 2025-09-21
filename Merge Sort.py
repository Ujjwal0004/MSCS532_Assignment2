import random
import time
import tracemalloc

# Merge Sort Implementation
def merge_sort(A):
    if len(A) <= 1:
        return A

    mid = len(A) // 2
    left_half = merge_sort(A[:mid])
    right_half = merge_sort(A[mid:])

    return merge(left_half, right_half)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i = i + 1
        else:
            result.append(right[j])
            j = j + 1

    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Function to test execution time and memory usage
def test_performance(data, description):
    tracemalloc.start()
    start_time = time.perf_counter()

    sorted_data = merge_sort(data)

    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    print(f"Merge Sort: {description}")
    print(f"Execution Time: {end_time - start_time:.6f} seconds")
    print(f"Memory Usage: {peak / 1024:.2f} KB (peak)")
    print(" ")

if __name__ == "__main__":
    n = 500  # dataset size 

    # Sorted data
    sorted_data = list(range(n))
    test_performance(sorted_data, "Sorted Data")

    # Reverse sorted data
    reverse_data = list(range(n, 0, -1))
    test_performance(reverse_data, "Reverse Sorted Data")

    # Random data
    random_data = random.sample(range(1, n * 2), n)
    test_performance(random_data, "Random Data")
