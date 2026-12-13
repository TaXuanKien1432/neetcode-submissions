class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        def simpleRob(nums, start, end):
            b, a = 0, 0
            # b, a, nums[0], nums[1], ... nums[n - 1]
            for i in range(start, end):
                temp = a
                a = max(nums[i] + b, a)
                b = temp
            return a
        
        return max(nums[0], simpleRob(nums, 0, n - 1), simpleRob(nums, 1, n))