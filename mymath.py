# Q3: Mathematical functions module

def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    result = 1
    for number in range(1, n + 1):
        result *= number
    return result

def is_prime(n):
    if n <= 1:
        return False
    for number in range(2, int(n ** 0.5) + 1):
        if n % number == 0:
            return False
    return True

def reverse_number(n):
    sign = -1 if n < 0 else 1
    reversed_value = int(str(abs(n))[::-1])
    return sign * reversed_value
