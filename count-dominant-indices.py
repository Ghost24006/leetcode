class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        c = 0
        r_sum = sum(nums)
        n = len(nums)

        for i in range(n - 1) :
            r_sum -= nums[i]
            if nums[i] > r_sum / (n - i - 1) :
                c += 1
            
        return c