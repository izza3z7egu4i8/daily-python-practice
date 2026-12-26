# Day 26: 0/1 knapsack

用动态规划解 0/1 背包：`dp[i][c]` 表示只考虑前 `i` 件物品、容量为 `c` 时的最大价值。
每件物品要么不取（`dp[i-1][c]`），要么取一次（`dp[i-1][c-w] + v`），取较大者；
最后沿表回溯还原一组最优物品下标。时间复杂度 O(n × capacity)。

运行方法：

```bash
python3 day-26/knapsack.py
```
