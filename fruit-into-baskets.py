class Solution(object):
    def totalFruit(self, fruits):
        """
        :type fruits: List[int]
        :rtype: int
        """
        d = {}
        l = 0 
        n = len(fruits)
        maxi = 0
        for r in range(n) :
            d[fruits[r]] = d.get(fruits[r] , 0)+1
            if len(d) > 2 :
                d[fruits[l]] -= 1
                if d[fruits[l]] == 0 :
                    del d[fruits[l]]
                l += 1
            maxi = max(maxi , r-l+1)
        return maxi