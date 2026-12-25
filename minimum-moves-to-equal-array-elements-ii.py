class Solution(object):
    def minMoves2(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # yaha pr hum try krenge not to minimize all the elements not to maximize but to increase or decrease all the elements to the median element

        if not nums :
            return 0

        nums.sort()
        median = nums[len(nums) // 2]
        tot_move = 0
        for i in nums :
            tot_move += abs(i - median)
        
        return tot_move