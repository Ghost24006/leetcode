class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left = 1
        right = max(piles)
        res = right
        
        while left <= right :
            c = 0
            mid = (left + right) // 2 
            for i in piles :
                if i <= mid :
                    c += 1
                else :
                    c += math.ceil(i / mid)
                
            if c <= h :
                res = mid
                right = mid - 1
            else :
                left = mid + 1
            
        return res