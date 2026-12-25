class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype1: int
        """
        n = len(nums)

        if n == 0 or n == 1 :
            return n
        i = 0
        j = i+1
        while j < n :
            if nums[i] != nums[j] :
                i += 1
                nums[i] , nums[j] = nums[j] , nums[i]
            j += 1
        return i + 1
        