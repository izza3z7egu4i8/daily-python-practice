# Day 8: Singly Linked List

Build a minimal singly linked list: each node holds one value and a
link to the next node. The list supports appending, prepending,
finding, deleting and in-place reversal.

## How it works

- `Node` stores a `value` and a `next` pointer.
- `LinkedList` keeps only a `head` pointer to the first node.
- `append` walks to the last node and links the new node after it;
  `prepend` just points the new node at the old head.
- `find` walks the list and returns the first node with the value,
  or `None` if it is absent.
- `delete` unlinks the first node with the value by rewiring the
  previous node's `next` pointer.
- `reverse` flips every `next` pointer in one pass, then moves the
  head to the old tail.

## Run

```sh
python3 day-08/linked_list.py
```
