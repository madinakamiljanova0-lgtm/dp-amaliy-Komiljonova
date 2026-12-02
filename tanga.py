def min_coins(coins: list[int], amount: int) -> int:
    inf = amount + 1
    dp = [inf] * (amount + 1)
    dp[0] = 0
    for s in range(1, amount + 1):
        for coin in coins:
            if s - coin >= 0 and dp[s - coin] != inf:
                dp[s] = min(dp[s], dp[s - coin] + 1)
    return -1 if dp[amount] == inf else dp[amount]

if __name__ == "__main__":
    print(min_coins([1, 5, 6, 9], 11))
    print(min_coins([1, 3, 4], 6))