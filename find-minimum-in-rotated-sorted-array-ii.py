class Solution(object):
    def findMin(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        mini = float("inf")


        low , high = 0 ,n - 1

        while low <= high :
            mid = (low + high) // 2
            if nums[low] == nums[mid] and nums[mid] == nums[high] :
                mini = min(mini , nums[mid])
                low += 1
                high -= 1
                continue

            if nums[mid] <= nums[high] :
                mini = min(mini , nums[mid])
                high = mid - 1
            else :
                mini = min(mini , nums[low])
                low = mid + 1

        return mini