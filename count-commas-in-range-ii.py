class Solution(object):
    def countCommas(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n < 1000 :
            return 0
        c = 0
        th = 1000
        while n >= th :
            c += n - th + 1
            th *= 1000
        return c