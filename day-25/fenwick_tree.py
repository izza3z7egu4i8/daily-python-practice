"""Fenwick tree (binary indexed tree) for prefix sums with point updates."""


class FenwickTree:
    """Support point addition and prefix-sum queries in O(log n) time."""

    def __init__(self, values):
        self.n = len(values)
        self.bit = [0] * (self.n + 1)
        for index, value in enumerate(values):
            self.add(index, value)

    def add(self, index, delta):
        """Add ``delta`` to the value at 0-based ``index``."""
        i = index + 1
        while i <= self.n:
            self.bit[i] += delta
            i += i & -i

    def prefix_sum(self, index):
        """Return the sum of values[0..index] inclusive (0-based)."""
        total = 0
        i = index + 1
        while i > 0:
            total += self.bit[i]
            i -= i & -i
        return total

    def range_sum(self, left, right):
        """Return the sum of values[left..right] inclusive."""
        if left > right:
            return 0
        result = self.prefix_sum(right)
        if left > 0:
            result -= self.prefix_sum(left - 1)
        return result


def _self_test():
    tree = FenwickTree([1, 3, 5, 7, 9])
    assert tree.prefix_sum(0) == 1
    assert tree.prefix_sum(2) == 9
    assert tree.prefix_sum(4) == 25
    assert tree.range_sum(1, 3) == 15
    assert tree.range_sum(0, 4) == 25
    tree.add(2, 10)  # values become [1, 3, 15, 7, 9]
    assert tree.prefix_sum(2) == 19
    assert tree.range_sum(2, 4) == 31
    tree.add(0, -1)
    assert tree.range_sum(0, 0) == 0
    assert FenwickTree([]).range_sum(0, -1) == 0
    print("All Fenwick tree tests passed.")


if __name__ == "__main__":
    _self_test()
