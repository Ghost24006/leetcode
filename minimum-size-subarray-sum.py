class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l = 0
        c_sum = 0
        min_len = float("inf")
        for r in range(len(nums)) :
            c_sum += nums[r]    
            if c_sum >= target :
                while c_sum >= target :
                    length = r - l + 1
                    min_len = min(min_len , length)
                    c_sum -= nums[l]
                    l += 1
            
        return min_len if min_len != float("inf") else 0