def power(a, n):
    """Возвращает a в степени n рекурсивно (без ** и pow)."""
    if n == 0:
        return 1
    return a * power(a, n - 1)


print(power(2, 3))
print(power(5, 0))