def factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result
def is_prime(n):
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            return False
    return True
def reverse_number(n):
    if n < 0:
        return None
    reversed_num = 0
    while n > 0:
        last_digit = n % 10
        reversed_num = reversed_num * 10 + last_digit
        n = n // 10
    return reversed_num
def is_palindrome(n):
    return n == reverse_number(n)