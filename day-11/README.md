# Day 11: Binary Search Tree

A small binary search tree (BST) in Python.

## Approach

Each node holds a value plus left/right children. The BST invariant
keeps every value in the left subtree smaller than the node's value
and every value in the right subtree larger, so:

- **Insert** walks down from the root, going left or right by
  comparison, until it finds an empty slot. Duplicates are ignored.
- **Search** follows the same comparisons and stops at a match or a
  missing child.
- **In-order traversal** (left subtree, node, right subtree) visits
  the values in sorted order.
- **Height** is computed recursively as `1 + max(left, right)`.

Inserting values in already-sorted order degenerates the tree into a
chain, which the self-tests demonstrate.

## Run

```bash
python3 day-11/binary_search_tree.py
```

The script runs a few `assert` self-tests first, then prints a small
demo (in-order list, two searches, and the tree height).
