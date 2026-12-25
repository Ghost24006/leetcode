class Solution(object):
    def differenceOfSums(self, n, m):
        """
        :type n: int
        :type m: int
        :rtype: int
        """
        tot = 0
        for i in range(1 , n + 1) :
            if i % m == 0 :
                tot -= i
            else :
                tot += i
            
        return tot