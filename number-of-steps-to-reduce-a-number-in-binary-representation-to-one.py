class Solution(object):
    def numSteps(self, s):
        """
        :type s: str
        :rtype: int
        """
        r = 0
        t = int(s,2)
        if s == '0' :
            return r
        else :
            while t != 1 :
                if t % 2 == 0 :
                    r += 1
                    t //= 2
                else :
                    r += 1
                    t += 1
        return r