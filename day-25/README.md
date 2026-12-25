# Day 25: Fenwick tree

A Fenwick tree (binary indexed tree) stores partial sums so that both
point updates and prefix-sum queries take O(log n) time. Each internal
cell `bit[i]` covers a range whose length is the lowest set bit of `i`;
updating walks upward adding that bit, and querying walks downward
subtracting it. A range sum is the difference of two prefix sums.

## Run

```bash
python3 day-25/fenwick_tree.py
```
