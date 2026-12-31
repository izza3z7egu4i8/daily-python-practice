"""Day 31: Segment tree for range-sum queries with point updates.

A segment tree stores each interval's sum in a binary tree, so both a
point update and a range-sum query touch only O(log n) nodes instead
of scanning the whole array. This iterative version keeps the leaves
in the second half of a flat list: leaf i lives at index size + i,
and every parent holds the sum of its two children.
"""


class SegmentTree:
    def __init__(self, values):
        if not values:
            raise ValueError("values must not be empty")
        self.n = len(values)
        self.size = 1
        while self.size < self.n:
            self.size *= 2
        self.tree = [0] * (2 * self.size)
        self.tree[self.size:self.size + self.n] = values
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def update(self, index, value):
        """Set position index to value and refresh the path to the root."""
        if not 0 <= index < self.n:
            raise IndexError("index out of range")
        i = self.size + index
        self.tree[i] = value
        i //= 2
        while i:
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]
            i //= 2

    def query(self, left, right):
        """Return the sum over the half-open range [left, right)."""
        if not 0 <= left <= right <= self.n:
            raise IndexError("range out of bounds")
        left += self.size
        right += self.size
        total = 0
        while left < right:
            if left % 2 == 1:
                total += self.tree[left]
                left += 1
            if right % 2 == 1:
                right -= 1
                total += self.tree[right]
            left //= 2
            right //= 2
        return total


if __name__ == "__main__":
    st = SegmentTree([1, 3, 5, 7, 9, 11])
    assert st.query(0, 6) == 36
    assert st.query(1, 4) == 15
    assert st.query(0, 1) == 1
    assert st.query(3, 3) == 0  # empty range

    st.update(2, 10)  # 5 -> 10
    assert st.query(0, 6) == 41
    assert st.query(2, 3) == 10

    # Non-power-of-two length still works.
    st = SegmentTree([2, 4, 6])
    assert st.query(0, 3) == 12
    st.update(0, -2)
    assert st.query(0, 2) == 2

    try:
        st.query(0, 4)
    except IndexError:
        pass
    else:
        raise AssertionError("expected IndexError for out-of-bounds query")

    print("All tests passed. Example range sum:", SegmentTree([1, 3, 5, 7, 9, 11]).query(1, 4))
