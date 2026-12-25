class Solution(object):
    def canAliceWin(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        s_sum = 0
        mul_sum = 0
        for i in nums :
            if 0 <= i <= 9 :
                s_sum += i
            elif 10 <= i <= 99 :
                mul_sum += i
        
        return s_sum != mul_sum