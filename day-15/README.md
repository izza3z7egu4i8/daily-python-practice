# Day 15: union-find

并查集（disjoint set）：用路径压缩 + 按秩合并维护若干互不相交的集合，
支持 `find`（查代表元）、`union`（合并两个集合）、`connected`（判断是否连通），
并跟踪当前连通分量个数。均摊复杂度接近 O(1)（反阿克曼函数）。

## 运行

```bash
python3 day-15/union_find.py
```

运行会执行文件内的 assert 自测，全部通过时打印 `All tests passed.`。
