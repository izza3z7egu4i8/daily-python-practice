# Day 30: Kruskal's Minimum Spanning Tree

Given an undirected weighted graph, build a minimum spanning tree by
repeatedly taking the cheapest edge that connects two different
components. A union-find (disjoint set) structure with path halving
and union by rank tracks the components, so each edge check is
nearly constant time.

`kruskal_mst(n, edges)` takes the node count and `(weight, u, v)`
triples, and returns `(total_weight, chosen_edges)`. It raises
`ValueError` if the graph is disconnected.

Run it with:

```bash
python3 kruskal_mst.py
```
