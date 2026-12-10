# Day 10: Queue（队列，用两个栈实现）

用两个栈实现一个先进先出（FIFO）队列：

- 新元素压入 `in` 栈，取元素时从 `out` 栈弹出。
- `out` 栈空时，把 `in` 栈全部倒过去，顺序正好恢复为先入先出。
- 每个元素在两个栈之间最多移动一次，均摊时间复杂度 O(1)。

`enqueue` / `dequeue` / `peek` / `len` / `is_empty`，空队列取元素会抛 `IndexError`。

## 运行

```bash
python3 day-10/queue.py
```

输出 `All queue checks passed.` 即为通过。文件末尾的 `assert` 覆盖了：

- 先入先出顺序与 `peek` 不取走元素
- 入队出队交错进行时顺序仍正确
- 空队列 `dequeue` / `peek` 抛错
- 50 个元素连续入队再出队，顺序无误
