# Day 14: LRU Cache

An LRU (least recently used) cache built on `collections.OrderedDict`:
`get` and `put` are O(1), `move_to_end` marks an entry as recently used,
and `popitem(last=False)` evicts the least recently used entry when the
cache exceeds its capacity.

## Run

```bash
python3 day-14/lru_cache.py
```
