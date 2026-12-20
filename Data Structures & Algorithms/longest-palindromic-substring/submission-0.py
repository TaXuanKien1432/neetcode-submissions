class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        resL, resR = 0, n - 1
        resLen = 0

        for i in range(n):
            # odd length
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]:
                curLen = r - l + 1
                if curLen > resLen:
                    resLen = curLen
                    resL, resR = l, r
                l -= 1
                r += 1

            # even length
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                curLen = r - l + 1
                if curLen > resLen:
                    resLen = curLen
                    resL, resR = l, r
                l -= 1
                r += 1

        return s[resL:resR+1]