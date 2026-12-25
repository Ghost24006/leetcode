class Solution:
    def intersection(self, nums: list[list[int]]) -> list[int]:
        c = set(nums[0])
        for i in nums[1 : ] :
            c &= set(i)
        
        return sorted(list(c))