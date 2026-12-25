class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        maxi = float("-inf")
        tot = 0

        for i in range(n) :
            tot += nums[i]
            maxi = max(tot , maxi)
            if tot < 0 :
                tot = 0
        return maxi