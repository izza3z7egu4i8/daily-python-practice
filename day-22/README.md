# Day 22: binary min-heap

从零实现二叉最小堆：用列表存完全二叉树，节点 `i` 的子节点是 `2*i+1`、`2*i+2`，父节点是 `(i-1)//2`。
`push` 把新元素放到末尾再上浮，`pop` 取出根、把末尾元素移到根再下沉，两者都是 O(log n)。
附带用堆实现的 `heap_sort`。

## 运行

```bash
python3 day-22/min_heap.py
```

输出 `all tests passed` 表示自测通过。
