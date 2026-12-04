# Day 4: 归并排序 (Merge Sort)

用分治法实现归并排序: 把列表不断对半拆分, 直到只剩单个元素,
再用 `merge()` 把两个有序子列表按顺序合并成一个有序列表。

## 做法

- `merge_sort(items)`: 递归拆分列表, 长度 <= 1 时直接返回;
  否则分别排好左右两半, 再合并。
- `merge(left, right)`: 用双指针按顺序取较小元素, 合并两个有序列表。
- `merge_sort` 返回新列表, 不修改原列表。

## 运行

```bash
python3 day-04/merge_sort.py
```

输出示例:

```
[1, 2, 3, 5, 7, 9]
['apple', 'banana', 'pear']
All tests passed.
```

## 复杂度

- 时间复杂度: O(n log n)
- 空间复杂度: O(n)
