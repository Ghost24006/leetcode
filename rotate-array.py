class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """

        n = len(nums)

        def rev(left,right) :
            while left < right :
                nums[left] , nums[right] = nums[right] , nums[left]
                left += 1
                right -= 1
        
        k = k % n
        rev(n-k,n-1)
        rev(0,n-k-1)
        rev(0,n-1)

        