"""Day 33: Quickselect for the k-th smallest element.

Quickselect partitions around a pivot like quicksort, but only recurses
into the side that contains the target index. That drops the average
running time from O(n log n) to O(n), at the cost of O(n^2) worst case
with unlucky pivots.
"""


def quickselect(values, k):
    """Return the k-th smallest value (0-based) without fully sorting."""
    if not 0 <= k < len(values):
        raise IndexError("k out of range")
    items = list(values)
    lo, hi = 0, len(items) - 1
    while True:
        pivot = items[(lo + hi) // 2]
        i, j = lo, hi
        while i <= j:
            while items[i] < pivot:
                i += 1
            while items[j] > pivot:
                j -= 1
            if i <= j:
                items[i], items[j] = items[j], items[i]
                i += 1
                j -= 1
        if k <= j:
            hi = j
        elif k >= i:
            lo = i
        else:
            return items[k]


if __name__ == "__main__":
    data = [7, 2, 1, 6, 8, 5, 3, 4]
    for k in range(len(data)):
        assert quickselect(data, k) == sorted(data)[k]
    assert quickselect([5], 0) == 5
    assert quickselect([3, 3, 3], 1) == 3
    assert data == [7, 2, 1, 6, 8, 5, 3, 4]  # input untouched
    try:
        quickselect(data, 8)
        raise AssertionError("expected IndexError")
    except IndexError:
        pass
    print("all tests passed")
