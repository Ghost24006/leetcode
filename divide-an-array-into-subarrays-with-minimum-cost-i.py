class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        if len(nums) < 3 :
            return 0
        res = sorted(nums[1:])
        return nums[0] + res[0] + res[1]