class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [[0 for j in range(n)] for i in range(n)]
        # not set: 0, false: 1, true: 2
        res = 0

        def pal(l, r):
            if dp[l][r] == 0:
                if l >= r:
                    dp[l][r] = 2
                else:
                    if pal(l + 1, r - 1) and s[l] == s[r]:
                        dp[l][r] = 2
                    else:
                        dp[l][r] = 1
            return dp[l][r] == 2
        
        for l in range(n):
            for r in range(l, n):
                if pal(l, r):
                    res += 1
        
        return res