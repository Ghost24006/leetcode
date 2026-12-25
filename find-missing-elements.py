class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        if not nums :
            return []
        res = []
        m = max(nums)
        mi = min(nums)
        for i in range(mi,m+1) :
            if i not in nums :
                res.append(i)
        return res