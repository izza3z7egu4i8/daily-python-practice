# Day 3: 二分查找 (binary search)

## 做法

- `binary_search(nums, target)`：迭代版。维护左右边界，每次取中间元素比较：
  相等返回下标；中间值小于目标，左边界右移；大于目标，右边界左移；
  区间为空仍未找到返回 -1。时间复杂度 O(log n)。
- `binary_search_recursive(nums, target)`：递归版，思路相同。

前提：输入列表必须已按升序排序。

## 运行方法

```bash
python3 day-03/binary_search.py
```

脚本会打印几个目标值的查找结果，并运行少量 `assert` 自测。
