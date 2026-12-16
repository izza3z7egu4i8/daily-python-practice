"""Day 16: Dijkstra's shortest path on a weighted graph (min-heap)."""

import heapq


def dijkstra(graph, start):
    """Return {node: shortest distance from start}.

    graph maps each node to a list of (neighbour, weight) pairs.
    Weights must be non-negative. Unreachable nodes are omitted.
    """
    dist = {start: 0}
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist.get(node, float("inf")):
            continue  # stale entry; a shorter path was already settled
        for neighbour, weight in graph.get(node, []):
            nd = d + weight
            if nd < dist.get(neighbour, float("inf")):
                dist[neighbour] = nd
                heapq.heappush(heap, (nd, neighbour))
    return dist


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [("E", 3)],
        "E": [],
        "F": [],  # unreachable from A
    }
    result = dijkstra(graph, "A")
    assert result == {"A": 0, "C": 1, "B": 3, "D": 4, "E": 7}
    assert "F" not in result
    assert dijkstra(graph, "E") == {"E": 0}
    assert dijkstra({}, "X") == {"X": 0}
    print("All tests passed.")
