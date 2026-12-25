class Solution(object):
    def hammingDistance(self, x, y):
        """
        :type x: int
        :type y: int
        :rtype: int
        """
        ans = x ^ y
        c = 0

        for i in range(32) :
            if ans & (1 << i) != 0 :
                c += 1

        return c