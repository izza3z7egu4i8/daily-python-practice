"""Day 22: binary min-heap implemented from scratch.

A min-heap keeps the smallest element at the root. Stored in a list,
node i has children 2*i+1 and 2*i+2, and parent (i-1)//2.
push/pop are O(log n).
"""


class MinHeap:
    def __init__(self):
        self._data = []

    def __len__(self):
        return len(self._data)

    def peek(self):
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def push(self, value):
        self._data.append(value)
        i = len(self._data) - 1
        while i > 0:
            parent = (i - 1) // 2
            if self._data[parent] <= self._data[i]:
                break
            self._data[parent], self._data[i] = self._data[i], self._data[parent]
            i = parent

    def pop(self):
        if not self._data:
            raise IndexError("pop from empty heap")
        smallest = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            i = 0
            while True:
                left, right = 2 * i + 1, 2 * i + 2
                smallest_idx = i
                if left < len(self._data) and self._data[left] < self._data[smallest_idx]:
                    smallest_idx = left
                if right < len(self._data) and self._data[right] < self._data[smallest_idx]:
                    smallest_idx = right
                if smallest_idx == i:
                    break
                self._data[i], self._data[smallest_idx] = (
                    self._data[smallest_idx],
                    self._data[i],
                )
                i = smallest_idx
        return smallest


def heap_sort(values):
    heap = MinHeap()
    for v in values:
        heap.push(v)
    return [heap.pop() for _ in range(len(heap))]


if __name__ == "__main__":
    h = MinHeap()
    for v in [5, 1, 4, 1, 3]:
        h.push(v)
    assert h.peek() == 1
    assert [h.pop() for _ in range(5)] == [1, 1, 3, 4, 5]
    assert heap_sort([9, -2, 7, 7, 0]) == [-2, 0, 7, 7, 9]
    assert heap_sort([]) == []
    try:
        MinHeap().pop()
        raise AssertionError("expected IndexError")
    except IndexError:
        pass
    print("all tests passed")
