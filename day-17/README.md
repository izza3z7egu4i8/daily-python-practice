# Day 17: topological sort

Kahn's algorithm: repeatedly take a node with indegree 0, append it to
the order, and decrement its neighbors' indegrees. If some nodes never
reach indegree 0, the graph has a cycle.

Run:

```bash
python3 day-17/topological_sort.py
```
