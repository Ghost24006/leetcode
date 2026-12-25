class Solution(object):
    def minMoves(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums :
            return 0
        # n = len(nums)
        # maxi = max(nums)
        # tot = 0

        # for i in nums :
        #     tot += ( maxi - i )
        
        # return tot
        return len(nums) * max(nums) - sum(nums)