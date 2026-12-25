class Solution(object):
    def minOperations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        # tot = 0
        # nums.sort()
        # i = 0
        # while nums[i] < k :
        #     tot += 1
        #     i += 1
        
        # return tot
        tot = 0
        for i in nums :
            if i < k :
                tot += 1
        
        return tot