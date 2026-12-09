# Day 9: Hash Table（哈希表）

用链地址法（separate chaining）实现一个简单的哈希表：

- 桶是一个列表，每个桶里存若干 `(key, value)` 对，哈希冲突时挂在同一个桶里。
- `put` / `get` / `delete` / `in` / `len`，用法接近 Python 内置 `dict`。
- 负载因子超过 0.75 时自动扩容并重新哈希（rehash）。

## 运行

```bash
python3 day-09/hash_table.py
```

输出 `All hash table checks passed.` 即为通过。文件末尾的 `assert` 覆盖了：

- 基本的存取与覆盖
- 删除存在的键与不存在的键
- 小容量表插入 50 个键后仍能全部取回，且触发过扩容
