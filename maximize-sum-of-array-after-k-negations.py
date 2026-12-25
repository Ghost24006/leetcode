class Solution(object):
    def largestSumAfterKNegations(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        
        # Step 1: Sort the array to bring the most negative numbers to the front
        nums.sort()

        # Step 2: Greedily flip negative numbers to positive as long as we have operations (k > 0)
        for i in range(n):
            if nums[i] < 0 and k > 0:
                nums[i] = -nums[i]
                k -= 1
            
        # Step 3: If operations are still left and k is ODD, we must flip one positive number.
        # Even remaining flips cancel out, but an odd flip requires changing the sign of the 
        # absolute smallest element currently in the array to minimize the damage to our total sum.
        if k % 2 != 0:
            nums.sort()     # Re-sort to easily find the new smallest element at index 0
            nums[0] = -nums[0]
        
        # Step 4: Return the total maximized sum of the modified array
        return sum(nums)
