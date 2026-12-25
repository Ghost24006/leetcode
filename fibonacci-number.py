class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n == 0 :
            return 0 
        if n == 1 :
            return 1
        p1 = 0
        p2 = 1

        for _ in range(2 , n + 1) :
            c = p1 + p2
            p1 = p2
            p2 = c

        return p2