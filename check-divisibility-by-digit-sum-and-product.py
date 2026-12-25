class Solution(object):
    def checkDivisibility(self, n):
        """
        :type n: int
        :rtype: bool
        """
        tot = 0
        prod = 1
        temp = n
        while n :
            rem = n % 10
            tot += rem
            prod *= rem
            n //= 10
        return temp % (tot + prod) == 0