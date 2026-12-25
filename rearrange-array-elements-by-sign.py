class Solution(object):
    def rearrangeArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        p = 0
        q = 1
        res = [0] * (n)

        for i in range(n) :
            if nums[i] >= 0 :
                res[p] = nums[i]
                p += 2
            else :
                res[q] = nums[i]
                q += 2
        return res
        