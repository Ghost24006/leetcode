class Solution(object):
    def subsetsWithDup(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        def solve( index , subset ) :
            if index >= len(nums) :
                if subset not in res:
                    res.append(subset[:])
                return
            subset.append(nums[index])
            solve(index + 1 , subset)
            subset.pop()
            solve(index + 1 , subset)
        subset = []
        index = 0  
        res = []
        solve(index , subset)
        return res