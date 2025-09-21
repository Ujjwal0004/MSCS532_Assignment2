import random
import time
import tracemalloc

# Quick Sort Implementation
def quick_sort(A):
    if len(A) <= 1:
        return A
    pivot = random.choice(A) #random pivot element pick
    left = [x for x in A if x < pivot]
    middle = [x for x in A if x == pivot]
    right = [x for x in A if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)

# Function to test execution time and memory usage
def test_performance(data, description):
    tracemalloc.start()
    start_time = time.perf_counter()
    
    sorted_data = quick_sort(data)
    
    end_time = time.perf_counter()
    
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    
    print(f"Quick Sort:{description}")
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
