class Solution(object):
    def minOperations(self, nums, x):
        """
        :type nums: List[int]
        :type x: int
        :rtype: int
        """
        total_sum = sum(nums)
        t_sum = total_sum - x   # This is the target for our middle window
        
        if t_sum < 0:
            return -1
        if t_sum == 0:
            return len(nums)
            
        l = 0
        max_s = 0
        freq = -1
        n = len(nums)
        
        for i in range(n):
            max_s += nums[i]


            while max_s > t_sum and l <= i:
                max_s -= nums[l]
                l += 1
                
            if max_s == t_sum:
                freq = max(freq, i - l + 1)
                
        return len(nums) - freq if freq != -1 else -1