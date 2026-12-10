class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        
        for i in range(n - 1, -1, -1):
            one = nums[i + 2] if i + 2 < n else 0
            two = nums[i + 3] if i + 3 < n else 0
            nums[i] = nums[i] + max(one, two)
        
        return max(nums[0], nums[1])
        