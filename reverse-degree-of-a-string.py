class Solution(object):
    def reverseDegree(self, s):
        """
        :type s: str
        :rtype: int
        """
        tot = 0
        j = 1
        for i in s :
            tot += abs(ord(i) - 123) * (j)
            j += 1
        return tot