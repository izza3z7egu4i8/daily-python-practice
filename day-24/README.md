# Day 24: Edit Distance

Compute the Levenshtein distance between two strings: the minimum number
of single-character insertions, deletions, or substitutions needed to
turn one string into the other.

## Approach

Dynamic programming over prefixes of the two strings. For each pair of
prefixes, the answer is the cheapest of:

- substitute (or keep) the last character,
- delete a character from the first string,
- insert a character into the first string.

Only the previous row of the DP table is kept, so memory use is
O(len(b)) while time is O(len(a) * len(b)).

## Run

```bash
python3 day-24/edit_distance.py
```
