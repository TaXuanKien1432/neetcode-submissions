class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = { 0:0 }
        for amount in range(1, amount + 1):
            temp = float('inf')
            for coin in coins:
                remaining = amount - coin
                if remaining >= 0 and dp[remaining] != -1:
                    temp = min(temp, dp[remaining])
            dp[amount] = -1 if temp == float('inf') else 1 + temp
        return dp[amount]


                
