class Solution(object):
    def missingInteger(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hash_set = set(nums)
        n = len(nums)
        pre_s = nums[0]

        for i in range(1 , n):
            if nums[i] == nums[i-1] + 1 :
                pre_s += nums[i]
            else :
                break

        while pre_s in hash_set :
            pre_s += 1
        
        return pre_s