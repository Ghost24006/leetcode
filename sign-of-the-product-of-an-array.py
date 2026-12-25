class Solution(object):
    def arraySign(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        mul = 1
        for i in nums :
            if i == 0 :
                return 0
            if i < 0 :
                mul *= -1
        
        return mul