class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = { 0:0 }
        def dfs(amount):
            if amount < 0:
                return -1
            if amount in dp:
                return dp[amount]
            temp = float('inf')
            for coin in coins:
                x = dfs(amount - coin)
                if x != -1:
                    temp = min(temp, x)
            res = -1 if temp == float('inf') else 1 + temp
            dp[amount] = res
            return res

        return dfs(amount)

                
