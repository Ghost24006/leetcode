import math
class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        left = 1
        right = max(nums)
        res = right
        while left <= right :
            mid = (left + right) // 2
            s = 0

            for i in nums :
                s += math.ceil(i / mid)
            
            if s <= threshold :
                res = mid
                right = mid - 1
            else :
                left = mid + 1
            
        return res