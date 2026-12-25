def sum_digits(number):
    """Рекурсивно считает сумму цифр числа."""
    if number < 10:
        return number
    return number % 10 + sum_digits(number // 10)


print(sum_digits(12345))