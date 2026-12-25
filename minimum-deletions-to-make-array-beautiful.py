class Solution:
    def minDeletion(self, nums: list[int]) -> int:
        c = 0
        n = len(nums)

        for i in range(n - 1) :
            if (i - c) % 2 == 0 :
                if nums[i] == nums[i+1] :
                    c += 1

        if (c  - n )% 2 != 0 :
            c += 1
        
        return c