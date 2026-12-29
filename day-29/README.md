# Day 29: Bloom filter

A Bloom filter tests set membership with a bit array and several hash
functions. Adding an item sets `k` bits (derived here by double hashing
from one SHA-256 digest); querying checks those bits. Any zero bit means
the item is definitely absent, all ones means it is probably present:
false positives are possible, false negatives are not. The bit-array
size and hash count are chosen from the expected item count and target
false-positive rate.

Run it:

```bash
python3 day-29/bloom_filter.py
```

The script adds a few words, asserts none of them is missed, checks that
false positives over 1000 absent words stay rare, and covers the empty
filter.
