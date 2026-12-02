# Day 2: 素数判断 (prime check)

## 做法

- `is_prime(n)`：小于 2 的数不是素数；2 是素数；偶数（除 2 外）不是素数；
  其余奇数用试除法，只需试到 `sqrt(n)` 即可。
- `primes_up_to(limit)`：返回不超过 `limit` 的所有素数。

## 运行方法

```bash
python3 day-02/prime_check.py
```

脚本会打印几个数的判断结果和 30 以内的素数，并运行少量 `assert` 自测。
