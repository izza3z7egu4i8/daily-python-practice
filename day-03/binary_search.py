"""Day 3: binary search (二分查找).

在已排序的列表中查找目标值：每次取中间元素比较，
比目标大就往左半边找，比目标小就往右半边找，
直到找到或区间为空。时间复杂度 O(log n)。
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    """Return the index of target in sorted_list, or -1 if not found."""
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_recursive(sorted_list: list[int], target: int,
                            left: int = 0, right: int | None = None) -> int:
    """Recursive version: return the index of target, or -1 if not found."""
    if right is None:
        right = len(sorted_list) - 1
    if left > right:
        return -1
    mid = (left + right) // 2
    if sorted_list[mid] == target:
        return mid
    if sorted_list[mid] < target:
        return binary_search_recursive(sorted_list, target, mid + 1, right)
    return binary_search_recursive(sorted_list, target, left, mid - 1)


if __name__ == "__main__":
    nums = [1, 3, 5, 7, 9, 11, 13, 15]
    for target in (1, 7, 15, 4, 16):
        print(f"{target}: index {binary_search(nums, target)}")


# 自测
assert binary_search([1, 3, 5, 7, 9], 5) == 2
assert binary_search([1, 3, 5, 7, 9], 1) == 0
assert binary_search([1, 3, 5, 7, 9], 9) == 4
assert binary_search([1, 3, 5, 7, 9], 4) == -1
assert binary_search([1, 3, 5, 7, 9], 10) == -1
assert binary_search([], 1) == -1
assert binary_search([42], 42) == 0
assert binary_search([42], 7) == -1
assert binary_search_recursive([1, 3, 5, 7, 9], 7) == 3
assert binary_search_recursive([1, 3, 5, 7, 9], 2) == -1
assert binary_search_recursive([], 1) == -1
print("All assertions passed.")
