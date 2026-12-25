class Solution(object):
    def isPerfectSquare(self, num):
        """
        :type num: int
        :rtype: bool
        """
        l = 1
        r = num
        while l <= r :
            mid = (l + r) // 2
            sq = mid * mid
            if sq == num :
                return True
            elif sq > num :
                r = mid - 1
            elif sq < num :
                l = mid + 1

        return False 