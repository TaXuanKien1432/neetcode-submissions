class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        dp = { n:1 }
        def dec(i):
            if i in dp:
                return dp[i]
            if s[i] == '0':
                return 0
            res = dec(i + 1)
            if (i + 1) < n and (s[i] == '1' or (s[i] == '2' and s[i + 1] in '0123456')):
                res += dec(i + 2)
            dp[i] = res
            return res
        return dec(0)