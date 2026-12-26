"""Day 26: 0/1 knapsack (dynamic programming).

Given items with weights and values and a capacity, pick a subset
(each item at most once) maximizing total value without exceeding
the capacity. Classic DP: dp[c] = best value using capacity c,
iterating capacities in reverse so each item is used at most once.
"""


def knapsack(weights, values, capacity):
    """Return (best_value, chosen_indices) for the 0/1 knapsack."""
    if len(weights) != len(values):
        raise ValueError("weights and values must have the same length")
    if capacity < 0:
        raise ValueError("capacity must be non-negative")
    n = len(weights)
    # dp[i][c]: best value considering the first i items with capacity c.
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
    # Reconstruct one optimal subset by walking the table backwards.
    chosen = []
    c = capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            chosen.append(i - 1)
            c -= weights[i - 1]
    chosen.reverse()
    return dp[n][capacity], chosen


if __name__ == "__main__":
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    best, chosen = knapsack(weights, values, 7)
    print(f"best value: {best}, chosen items: {chosen}")

    assert knapsack(weights, values, 7) == (9, [1, 2])
    assert knapsack([], [], 10) == (0, [])
    assert knapsack([5], [10], 4) == (0, [])
    assert knapsack([2, 2], [3, 3], 4) == (6, [0, 1])
    assert knapsack([1, 2, 3], [6, 10, 12], 5) == (22, [1, 2])
    print("all tests passed")
