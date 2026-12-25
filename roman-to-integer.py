def value(r) :
        if r == 'I' :
            return 1
        elif r == 'V' :
            return 5
        elif r == 'X' :
            return 10
        elif r == 'L' :
            return 50
        elif r == 'C' :
            return 100
        elif r == 'D' :
            return 500
        elif r == 'M' :
            return 1000
        else :
            return -1
class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype : int
        """
        rtype = 0
        b = 0
        while b < len(s) :
            t = s[b]
            if b+1 < len(s):
                if value(t) >= value(s[b+1]) :
                    rtype += value(s[b])
                    b += 1
                else :
                    rtype += value(s[b+1]) - value(s[b])
                    b += 2
            else :
                rtype += value(s[b])
                b += 1
        return rtype