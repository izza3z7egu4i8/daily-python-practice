# Day 31: Segment Tree

A segment tree answers range-sum queries and point updates in
O(log n) each, instead of scanning the whole array. This iterative
version stores the leaves in the second half of a flat list, with
every parent holding the sum of its two children.

`SegmentTree(values)` builds the tree, `update(index, value)` sets
one position, and `query(left, right)` returns the sum over the
half-open range `[left, right)`.

Run it with:

```bash
python3 segment_tree.py
```
