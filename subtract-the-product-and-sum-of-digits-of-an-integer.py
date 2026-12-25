class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        s = 0
        m = 1
        while n != 0 :
            rem = n % 10
            s += rem
            m *= rem
            n //= 10
        
        return m - s