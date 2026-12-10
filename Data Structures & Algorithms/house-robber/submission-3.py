class Solution:
    def rob(self, nums: List[int]) -> int:
        b, a = 0, 0

        # b, a, nums[0], nums[1], ..., nums[n - 1]
        for n in nums:
            temp = a
            a = max(n + b, a)
            b = temp
        return a
        