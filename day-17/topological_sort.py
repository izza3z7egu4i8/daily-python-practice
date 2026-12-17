"""Day 17: topological sort (Kahn's algorithm).

Given a directed acyclic graph as {node: [neighbors]}, return an order
where every edge u -> v has u before v. Raise ValueError on a cycle.
"""
from collections import deque


def topological_sort(graph):
    indegree = {node: 0 for node in graph}
    for node, neighbors in graph.items():
        for nxt in neighbors:
            indegree.setdefault(nxt, 0)
            indegree[nxt] += 1

    queue = deque(sorted(n for n, d in indegree.items() if d == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    if len(order) != len(indegree):
        raise ValueError("graph has a cycle")
    return order


if __name__ == "__main__":
    # Course prerequisites: take math before physics, etc.
    graph = {
        "math": ["physics", "cs"],
        "physics": ["engineering"],
        "cs": ["engineering"],
        "engineering": [],
        "english": [],
    }
    order = topological_sort(graph)
    pos = {node: i for i, node in enumerate(order)}
    for u, neighbors in graph.items():
        for v in neighbors:
            assert pos[u] < pos[v], (u, v, order)
    assert topological_sort({}) == []
    assert topological_sort({"a": []}) == ["a"]
    try:
        topological_sort({"a": ["b"], "b": ["a"]})
        raise AssertionError("cycle not detected")
    except ValueError:
        pass
    print("order:", " -> ".join(order))
    print("all tests passed")
