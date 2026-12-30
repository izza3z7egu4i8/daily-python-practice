"""Day 30: Kruskal's minimum spanning tree.

Given an undirected weighted graph, repeatedly take the cheapest edge
that connects two different components (checked with union-find).
Stop once the tree has n - 1 edges. Raises ValueError if the graph
is disconnected, so no spanning tree exists.
"""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path halving
            x = self.parent[x]
        return x

    def union(self, a, b):
        """Merge the components of a and b. Return False if already joined."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal_mst(n, edges):
    """Return (total_weight, chosen_edges) for the MST of n nodes 0..n-1.

    edges is an iterable of (weight, u, v) triples.
    """
    if n <= 0:
        raise ValueError("n must be positive")
    uf = UnionFind(n)
    chosen = []
    total = 0
    for weight, u, v in sorted(edges):
        if uf.union(u, v):
            chosen.append((weight, u, v))
            total += weight
            if len(chosen) == n - 1:
                break
    if len(chosen) != n - 1:
        raise ValueError("graph is disconnected; no spanning tree")
    return total, chosen


if __name__ == "__main__":
    # Square 0-1-2-3 with a cheap diagonal: MST weight 1 + 2 + 3 = 6.
    edges = [(1, 0, 1), (2, 1, 2), (3, 2, 3), (4, 3, 0), (5, 0, 2)]
    total, chosen = kruskal_mst(4, edges)
    assert total == 6
    assert chosen == [(1, 0, 1), (2, 1, 2), (3, 2, 3)]

    # Single node needs no edges.
    assert kruskal_mst(1, []) == (0, [])

    # Parallel edges: the cheaper one wins.
    total, chosen = kruskal_mst(2, [(9, 0, 1), (3, 0, 1)])
    assert total == 3 and chosen == [(3, 0, 1)]

    # Disconnected graph has no spanning tree.
    try:
        kruskal_mst(3, [(1, 0, 1)])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for disconnected graph")

    print("All tests passed. Example MST weight:", kruskal_mst(4, edges)[0])
