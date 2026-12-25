class Solution(object):
    def singleNonDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        right = len(nums) - 2
        while left <= right :
            mid = (left + right) // 2
            if mid % 2 == 0 :
                if nums[mid] == nums[mid + 1] :
                    left = mid + 1
                else :
                    right = mid - 1
            else :
                if nums[mid] == nums[mid - 1] :
                    left = mid + 1
                else :
                    right = mid - 1
        
        return nums[left]