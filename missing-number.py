class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        act = sum(nums)
        r = len(nums) * (len(nums) + 1)/2
        return r - act