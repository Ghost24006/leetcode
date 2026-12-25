class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        def lower_bound(nums,target) :
            n = len(nums)
            lb = -1
            low , high = 0 , n-1
            
            while low <= high :
                mid = (low + high) // 2
                if nums[mid] >= target :
                    lb = mid
                    high = mid - 1
                else :
                    low = mid + 1
            return lb

        def upper_bound(nums , target) :
            n = len(nums)
            ub = n
            low , high = 0 , n-1

            while low <= high :
                mid = (low + high) // 2
                if nums[mid] > target :
                    ub = mid
                    high = mid - 1
                else :
                    low = mid + 1
            return ub

        n = len(nums)
        lb = lower_bound(nums,target)
        if lb == -1 or lb >= n or nums[lb] != target :
            return [-1,-1]
        ub = upper_bound(nums , target)
        return [lb , ub-1]
