"""Day 2: prime check (素数判断).

判断一个整数是否为素数：大于 1，且除了 1 和自身外没有其他约数。
使用试除法，只需试到 sqrt(n) 即可。
"""


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, else False."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers up to and including limit."""
    return [n for n in range(2, limit + 1) if is_prime(n)]


if __name__ == "__main__":
    for n in (1, 2, 3, 4, 17, 25, 97, 100):
        print(f"{n}: {'prime' if is_prime(n) else 'not prime'}")
    print("primes up to 30:", primes_up_to(30))


# 自测
assert is_prime(2) is True
assert is_prime(3) is True
assert is_prime(17) is True
assert is_prime(97) is True
assert is_prime(1) is False
assert is_prime(0) is False
assert is_prime(-5) is False
assert is_prime(4) is False
assert is_prime(25) is False
assert is_prime(100) is False
assert primes_up_to(10) == [2, 3, 5, 7]
assert primes_up_to(1) == []
print("All assertions passed.")
