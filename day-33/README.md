# Day 33: Quickselect

Quickselect finds the k-th smallest element without sorting everything.
It partitions around a pivot like quicksort, then recurses only into
the side that contains the target index, for O(n) average time.

`quickselect(values, k)` uses a 0-based `k`, leaves the input list
untouched, and raises `IndexError` when `k` is out of range.

Run it with:

```bash
python3 quickselect.py
```
