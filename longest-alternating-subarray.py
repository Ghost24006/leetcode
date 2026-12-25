class Solution:
    def alternatingSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        max_len = -1
        cur_size = -1

        for i in range(1 , n) :
            if cur_size > 0 and nums[i] == nums[i - 2] :
                cur_size += 1
            
            elif nums[i] - nums[i - 1] == 1 :
                cur_size = 2
            
            else :
                cur_size = -1
            
            max_len = max(max_len , cur_size)
        
        return max_len