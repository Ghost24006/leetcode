class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        my_Set = set()

        if not nums :
            return 0
        for i in range(n) :
            my_Set.add(nums[i])

        c = 0
        longest = float("-inf")

        for i in my_Set :
            if (i-1) not in my_Set :
                c = 1
                x = i
                while x + 1 in my_Set :
                    c += 1
                    x += 1
                longest = max(longest,c)
        return longest