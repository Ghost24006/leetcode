class Solution(object):
    def shipWithinDays(self, weights, days):
        """
        :type weights: List[int]
        :type days: int
        :rtype: int
        """
        left = max(weights)
        right = sum(weights)
        res = left

        while left <= right :
            mid = (left + right) // 2
            day = 1
            cap = 0
            
            for i in weights :
                if cap + i > mid :
                    day += 1
                    cap = i
                else :
                    cap += i
                
            if day <= days :
                res = mid
                right = mid - 1
            else :
                left = mid + 1
            
        return res