class Solution(object):
    def countGoodRotations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        half = n // 2
        
        # Double the array to easily handle cyclic subarrays
        extended_nums = nums + nums
        
        # Calculate sums for the initial rotation (shift = 0)
        sum1 = sum(extended_nums[0 : half])
        sum2 = sum(extended_nums[half : n])
        
        good_rotations = 0
        if sum1 > sum2:
            good_rotations += 1
            
        # Slide the window across all other possible start indices (1 to n-1)
        for i in range(1, n):
            # Update the first half sum
            sum1 = sum1 - extended_nums[i - 1] + extended_nums[i + half - 1]
            # Update the second half sum
            sum2 = sum2 - extended_nums[i + half - 1] + extended_nums[i + n - 1]
            
            if sum1 > sum2:
                good_rotations += 1
                
        return good_rotations