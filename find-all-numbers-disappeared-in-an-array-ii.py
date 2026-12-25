class Solution(object):
    def findDisappearedNumbers(self, nums, lower, upper):
        """
        :type nums: List[int]
        :type lower: int
        :type upper: int
        :rtype: List[List[int]]
        """
        rang = []
        curr = lower

        for i in sorted(nums) :
            if i < curr :
                continue
            if i > upper :
                break
            if i > curr :
                rang.append([curr , i-1])

            curr = i + 1
        if curr <= upper :
            rang.append([curr , upper])
        return rang