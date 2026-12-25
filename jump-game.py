class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        n = len(nums)
        max_jump = 0
        for i in range(n) :
            if i > max_jump :
                return False
            max_jump = max(max_jump , i + nums[i])
            if max_jump >= n - 1 :return True
        return True