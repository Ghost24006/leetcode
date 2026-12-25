class Solution(object):
    def minDays(self, bloomDay, m, k):
        """
        :type bloomDay: List[int]
        :type m: int
        :type k: int
        :rtype: int
        """
        if len(bloomDay) < m * k :
            return -1
        left = 1
        right = max(bloomDay)
        res = right
        while left <= right :
            mid = (left + right) // 2
            flower = 0
            bouquet = 0
            for i in bloomDay :
                if i <= mid :
                    flower += 1
                    if flower == k :
                        bouquet += 1
                        flower = 0
                else :
                    flower = 0
            if bouquet >= m :
                res = mid
                right = mid - 1
            else :
                left = mid + 1
            
        return res
