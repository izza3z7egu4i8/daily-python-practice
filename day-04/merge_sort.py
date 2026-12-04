"""Day 4: merge sort (归并排序)

分治思想: 把列表不断对半拆分, 直到只剩单个元素,
再按顺序把两个有序子列表合并成一个有序列表。

运行: python3 day-04/merge_sort.py
"""


def merge(left, right):
    """合并两个已排序列表, 返回一个新的有序列表。"""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(items):
    """返回 items 排序后的新列表, 不修改原列表。"""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return merge(left, right)


if __name__ == "__main__":
    print(merge_sort([5, 2, 9, 1, 7, 3]))
    print(merge_sort(["pear", "apple", "banana"]))


# 自测
assert merge_sort([]) == []
assert merge_sort([1]) == [1]
assert merge_sort([3, 1, 2]) == [1, 2, 3]
assert merge_sort([5, 5, 5]) == [5, 5, 5]
assert merge_sort([9, 8, 7, 6, 5]) == [5, 6, 7, 8, 9]
assert merge_sort([2, 1, 2, 1, 0]) == [0, 1, 1, 2, 2]
assert merge_sort([3.5, 1.5, 2.5]) == [1.5, 2.5, 3.5]
assert merge_sort(["pear", "apple", "banana"]) == ["apple", "banana", "pear"]
original = [4, 2, 3, 1]
assert merge_sort(original) == [1, 2, 3, 4]
assert original == [4, 2, 3, 1]  # 原列表不被修改
assert merge([], [1, 2]) == [1, 2]
assert merge([1, 3], [2, 4]) == [1, 2, 3, 4]
print("All tests passed.")
