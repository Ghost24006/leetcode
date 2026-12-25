class Solution(object):
    def arrangeCoins(self, n):
        """
        :type n: int
        :rtype: int
        """
        l = 0
        r = n
        c = 0
        while l <= r :
            mid = (l + r) // 2
            coin = (mid*(mid + 1)) // 2
            if coin == n :
                return mid
            elif coin > n :
                r = mid - 1
            else :
                l = mid + 1
            
        return r