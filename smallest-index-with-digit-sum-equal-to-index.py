class Solution(object):
    def smallestIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        def add(n) :
            s = 0
            for i in str(n) :
                s += int(i)
            return s
        for i in range(len(nums)) :
            if i == add(nums[i]) :
                return i
        return -1