class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        cand = None
        c = 0
        for i in nums :
            if c == 0 :
                cand = i
            c += 1 if cand == i else -1
        return cand