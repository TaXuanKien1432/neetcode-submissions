class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        
        dp = nums.copy()
        for i in range(n - 1, -1, -1):
            one = dp[i + 2] if i + 2 < n else 0
            two = dp[i + 3] if i + 3 < n else 0
            dp[i] = dp[i] + max(one, two)
        
        return max(dp[0], dp[1])
        