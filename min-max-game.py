class Solution(object):
    def minMaxGame(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        
        while n > 1 :
            n = n // 2
            for i in range(n) :
                n1 = nums[2 * i]
                n2 = nums[2 * i + 1]
                if i % 2 == 0 :
                    nums[i] = min(n1 , n2)
                else :
                    nums[i] = max(n1 , n2)
        
        return nums[0]