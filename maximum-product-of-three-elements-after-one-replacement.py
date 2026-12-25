class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        for i in range(len(nums)) :
            nums[i] = -(nums[i]) if nums[i] < 0 else nums[i]
        
        nums.sort()
        return nums[-1] * nums[-2] * 100000