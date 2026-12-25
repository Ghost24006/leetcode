class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        target = nums[0] + nums[1]
        i = 2
        c = 1

        while i + 1 < len(nums) and nums[i] + nums[i + 1] == target :
            c += 1
            i += 2
        
        return c