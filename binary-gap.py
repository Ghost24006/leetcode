class Solution(object):
    def binaryGap(self, n):
        """
        :type n: int
        :rtype: int
        """
        a = bin(n)[2:]
        l = []
        for i in range(len(a)) :
            if (n & (1 << i) > 0 ) :
                l.append(i)
        b = 0
        for j in range(len(l)-1) :
            b = max(b , l[j+1]-l[j])
        return b