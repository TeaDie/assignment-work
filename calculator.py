from math import isqrt


class Calculator:
    def add(self, a, b):
        return a + b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Делить на ноль нельзя")
        return a / b

    def is_prime_number(self, n: int) -> bool:
        if n < 2:
            return False
        for divisor in range(2, isqrt(n) + 1):
            if n % divisor == 0:
                return False
        return True
