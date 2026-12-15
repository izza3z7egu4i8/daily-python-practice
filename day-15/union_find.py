"""Day 15: union-find (disjoint set) with path compression and union by rank."""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x):
        # Path compression: point every node on the path straight to the root.
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        # Union by rank keeps the tree shallow.
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.components -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


if __name__ == "__main__":
    uf = UnionFind(6)
    assert uf.components == 6
    assert uf.union(0, 1)
    assert uf.union(1, 2)
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)
    assert not uf.union(0, 2)  # already in the same set
    assert uf.union(3, 4)
    assert uf.components == 3  # {0,1,2}, {3,4}, {5}
    uf.union(2, 4)
    assert uf.connected(0, 4)
    assert uf.components == 2
    print("All tests passed.")
