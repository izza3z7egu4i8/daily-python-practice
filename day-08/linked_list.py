"""Day 8: Singly linked list.

A minimal singly linked list: each node holds one value and a link to
the next node. Supports append, prepend, find, delete and in-place
reversal, plus conversion back to a plain Python list.
"""


class Node:
    """One element of the list."""

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedList:
    """A singly linked list built from Node objects."""

    def __init__(self, values=()):
        self.head = None
        for value in values:
            self.append(value)

    def append(self, value):
        """Add a value at the end of the list."""
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = node

    def prepend(self, value):
        """Add a value at the front of the list."""
        self.head = Node(value, self.head)

    def find(self, value):
        """Return the first node holding value, or None."""
        cur = self.head
        while cur is not None:
            if cur.value == value:
                return cur
            cur = cur.next
        return None

    def delete(self, value):
        """Remove the first node holding value. Return True if removed."""
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            return True
        cur = self.head
        while cur.next is not None:
            if cur.next.value == value:
                cur.next = cur.next.next
                return True
            cur = cur.next
        return False

    def reverse(self):
        """Reverse the list in place."""
        prev = None
        cur = self.head
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev

    def to_list(self):
        """Return the list contents as a plain Python list."""
        values = []
        cur = self.head
        while cur is not None:
            values.append(cur.value)
            cur = cur.next
        return values


def _self_test():
    ll = LinkedList([1, 2, 3])
    assert ll.to_list() == [1, 2, 3]

    ll.append(4)
    assert ll.to_list() == [1, 2, 3, 4]

    ll.prepend(0)
    assert ll.to_list() == [0, 1, 2, 3, 4]

    assert ll.find(3) is not None and ll.find(3).value == 3
    assert ll.find(99) is None

    assert ll.delete(0) is True
    assert ll.delete(99) is False
    assert ll.to_list() == [1, 2, 3, 4]

    ll.reverse()
    assert ll.to_list() == [4, 3, 2, 1]

    empty = LinkedList()
    assert empty.to_list() == []
    assert empty.find(1) is None
    assert empty.delete(1) is False
    empty.reverse()
    assert empty.to_list() == []

    print("All linked list tests passed.")


if __name__ == "__main__":
    _self_test()
