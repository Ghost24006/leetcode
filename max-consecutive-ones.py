class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        tot = 0
        n = len(nums)
        res = float("-inf")

        for i in range(n) :
            if nums[i] == 1 :
                tot += 1
            
            else :
                res = max(res,tot)
                tot = 0
        return max(res,tot)