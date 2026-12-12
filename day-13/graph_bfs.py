"""Day 13: breadth-first search (BFS) on an undirected graph."""
from collections import deque


def bfs(graph, start):
    """Return nodes in BFS visit order from start; unreachable nodes omitted."""
    if start not in graph:
        return []
    seen = {start}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)
    return order


def shortest_path(graph, start, goal):
    """Return shortest path (fewest edges) from start to goal, or None."""
    if start not in graph or goal not in graph:
        return None
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            break
        for neighbour in graph[node]:
            if neighbour not in parent:
                parent[neighbour] = node
                queue.append(neighbour)
    if goal not in parent:
        return None
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
        "G": [],
    }
    assert bfs(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert bfs(graph, "G") == ["G"]
    assert bfs(graph, "Z") == []
    assert shortest_path(graph, "A", "F") == ["A", "C", "F"]
    assert shortest_path(graph, "A", "A") == ["A"]
    assert shortest_path(graph, "A", "G") is None
    print("BFS from A:", bfs(graph, "A"))
    print("Shortest A->F:", shortest_path(graph, "A", "F"))
    print("All tests passed.")
