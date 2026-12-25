class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        tot = sum(nums)
        l_sum = 0

        for i , j in enumerate(nums) :
            r_sum = tot - l_sum - j
            if r_sum == l_sum :
                return i
            l_sum += j
        
        return -1