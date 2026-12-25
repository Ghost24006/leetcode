class Solution(object):
    def minimumTime(self, time, totalTrips):
        """
        :type time: List[int]
        :type totalTrips: int
        :rtype: int
        """
        left = 1
        right = max(time) * totalTrips
        res = left

        while left <= right :
            mid = (left + right) // 2
            c = 0
            for i in time :
                c += mid // i
            
            if c < totalTrips :
                left = mid + 1
            else :
                res = mid
                right = mid - 1
            
        return res