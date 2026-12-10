"""Day 10: queue implemented with two stacks.

A FIFO queue built from two LIFO stacks: new items go onto the "in"
stack, and items come off the "out" stack. When the "out" stack is
empty it is refilled by popping everything off the "in" stack, which
reverses the order back to first-in-first-out. Each item moves between
the stacks at most once per dequeue, so the amortised cost is O(1).
"""


class Queue:
    """A minimal FIFO queue."""

    def __init__(self):
        self._in = []
        self._out = []

    def __len__(self):
        return len(self._in) + len(self._out)

    def is_empty(self):
        return len(self) == 0

    def enqueue(self, value):
        """Add value to the back of the queue."""
        self._in.append(value)

    def _refill(self):
        if not self._out:
            while self._in:
                self._out.append(self._in.pop())

    def peek(self):
        """Return the front value without removing it."""
        self._refill()
        if not self._out:
            raise IndexError("peek from an empty queue")
        return self._out[-1]

    def dequeue(self):
        """Remove and return the front value."""
        self._refill()
        if not self._out:
            raise IndexError("dequeue from an empty queue")
        return self._out.pop()


if __name__ == "__main__":
    queue = Queue()
    assert queue.is_empty()
    assert len(queue) == 0

    # FIFO order.
    for value in (1, 2, 3):
        queue.enqueue(value)
    assert len(queue) == 3
    assert queue.peek() == 1
    assert len(queue) == 3  # peek does not remove
    assert queue.dequeue() == 1
    assert queue.dequeue() == 2
    assert queue.dequeue() == 3
    assert queue.is_empty()

    # Interleaved enqueue / dequeue keeps FIFO order.
    queue.enqueue("a")
    queue.enqueue("b")
    assert queue.dequeue() == "a"
    queue.enqueue("c")
    assert queue.dequeue() == "b"
    assert queue.dequeue() == "c"
    assert queue.is_empty()

    # Empty queue raises.
    for operation in (queue.dequeue, queue.peek):
        try:
            operation()
        except IndexError:
            pass
        else:
            raise AssertionError("expected IndexError on empty queue")

    # Many items in and out.
    for i in range(50):
        queue.enqueue(i)
    for i in range(50):
        assert queue.dequeue() == i
    assert queue.is_empty()

    print("All queue checks passed.")
