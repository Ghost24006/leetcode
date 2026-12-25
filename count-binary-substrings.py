class Solution(object):
    def countBinarySubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        g = []
        c = 1
        for i in range(1,len(s)) :
            if s[i] == s[i-1] :
                c += 1
            else :
                g.append(c)
                c = 1
        g.append(c)
        a = 0
        for i in range(1,len(g)) :
            a += min(g[i-1],g[i])
        return a