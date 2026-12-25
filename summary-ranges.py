class Solution(object):
    def summaryRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: List[str]
        """


        res = []
        i = 0 
        while i < len(nums):
            val1 = nums[i]
            while i + 1 < len(nums) and nums[i] + 1 == nums[i + 1]:
                i += 1
            val2 = nums[i]
            if val1 == val2:
                res.append(str(val1))
            else:
                res.append("{}->{}".format(val1, val2))
            i += 1
        return res
