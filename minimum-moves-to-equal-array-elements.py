class Solution(object):
    def minMoves(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # if not nums :
        #     return 0

        # min_move = 0
        # n = len(nums)
        # s = 0
        # min_element = float("inf")
        # for i in nums :
        #     if min_element > i :
        #         min_element = i
        #     s += i
        
        # min_move = s - (n * min_element)

        # return min_move

        return sum(nums) - (len(nums) * min(nums))