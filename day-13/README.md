# Day 13: Graph BFS

Breadth-first search on an undirected graph using a queue (`collections.deque`):
visit nodes level by level, marking each node as seen when it is enqueued so it
is never queued twice. Recording each node's parent during the search also
gives a shortest path (fewest edges) between two nodes.

## Run

```bash
python3 day-13/graph_bfs.py
```
