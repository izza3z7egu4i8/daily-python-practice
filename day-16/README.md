# Day 16: Dijkstra shortest path

Dijkstra 最短路径：在非负权重的图上，用最小堆（`heapq`）每次取出
当前距离最小的未定节点并松弛其邻边，得到起点到各节点的最短距离；
不可达节点不出现在结果中。复杂度 O((V + E) log V)。

## 运行

```bash
python3 day-16/dijkstra.py
```

运行会执行文件内的 assert 自测，全部通过时打印 `All tests passed.`。
