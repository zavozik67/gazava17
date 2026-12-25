import time


def fibonacci(n):
    """Обычная рекурсия Фибоначчи (медленная, O(2^n))."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def tail_fibonacci(n, accumulator=1):
    """Хвостовая рекурсия (быстрая, O(n))."""
    def helper(k, a, b):
        if k == 0:
            return a
        return helper(k - 1, b, a + b)

    return helper(n, 0, accumulator)


n = 35

start_time = time.time()
print(f"Fibonacci({n}) = {fibonacci(n)}")
print(f"Time taken (Naive): {time.time() - start_time:.6f} seconds")

start_time = time.time()
print(f"Tail Fibonacci({n}) = {tail_fibonacci(n)}")
print(f"Time taken (Tail): {time.time() - start_time:.6f} seconds")