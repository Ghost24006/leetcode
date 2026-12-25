class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        i = 0
        while i < len(nums) - 1 and nums[i] < nums[i + 1] :
            i += 1
        
        if i == 0  or i == len(nums) - 1 :
            return False
        maxi = i
        while i < len(nums) - 1 and nums[i] > nums[i + 1] :
            i += 1
        
        if i == maxi or i == len(nums) - 1 :
            return False
        
        # mini = i
        while i < len(nums) - 1 and nums[i] < nums[i + 1] :
            i += 1
        
        return i == len(nums) - 1