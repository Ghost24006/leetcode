class Solution(object):
    def longestOnes(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        # sliding windows without shrinking continous like jst enough to maintain the last max value
        n = len(nums)
        maxi = 0
        left = 0 
        zeros = 0
        for right in range(n) :
            if nums[right] == 0 :
                zeros += 1
            if zeros > k :
                if nums[left] == 0 :
                    zeros -= 1
                left += 1
            if zeros <= k :
                maxi = max(maxi , right-left+1)
        return maxi