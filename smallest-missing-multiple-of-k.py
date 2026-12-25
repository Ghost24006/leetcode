class Solution(object):
    def missingMultiple(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        i = 1 
        hash_map = set(nums)

        while k * i in hash_map :
            i += 1
        return k * i