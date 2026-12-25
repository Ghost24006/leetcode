class Solution(object):
    def repeatedNTimes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        for i in range(2 , len(nums)) :
            if nums[i] == nums[i-1] or nums[i] == nums[i-2] :
                return nums[i]
        # Ek single edge case: Jab repeated element bilkul corners par ho (jaise [X, A, B, X])
        # Agar loop me nahi mila, toh iska matlab guarantee hai ki answer pehla element hi hai.
        return nums[0]
            