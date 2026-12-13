class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        def simpleRob(nums):
            b, a = 0, 0
            # b, a, nums[0], nums[1], ... nums[n - 1]
            for k in nums:
                temp = a
                a = max(k + b, a)
                b = temp
            return a
        return max(simpleRob(nums[1:]), simpleRob(nums[:-1]))