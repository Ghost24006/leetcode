class Solution:
    def hasIncreasingSubarrays(self, nums: list[int], k: int) -> bool:
        increasing = 1
        prev_increasing = 0
        
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                increasing += 1
            else:
                prev_increasing = increasing
                increasing = 1
                
            if increasing // 2 >= k or min(prev_increasing, increasing) >= k:
                return True
                
        return False
