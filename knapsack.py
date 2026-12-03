"""Phase 2b - Dynamic Programming: 0/1 knapsack for one delivery trip.
value = parcel priority, weight = parcel weight, capacity = vehicle load limit.
Time O(n*W), space O(n*W) (full table kept so it can be shown as evidence)."""


def knapsack(parcels, capacity):
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        p = parcels[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if p.weight <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - p.weight] + p.priority)
    # backtrack to recover chosen parcels
    chosen, w = [], capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(parcels[i - 1])
            w -= parcels[i - 1].weight
    chosen.reverse()
    return dp[n][capacity], chosen, dp


def print_dp_table(parcels, dp, max_rows=8, max_cols=16):
    cols = min(len(dp[0]), max_cols)
    print("DP table (rows = parcels considered, cols = capacity 0..%d):" % (cols - 1))
    print("        " + " ".join(f"{c:>3}" for c in range(cols)))
    for i in range(min(len(dp), max_rows + 1)):
        label = "none" if i == 0 else f"P{parcels[i-1].pid}"
        print(f"{label:>6}  " + " ".join(f"{v:>3}" for v in dp[i][:cols]))
