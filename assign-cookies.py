class Solution(object):
    def findContentChildren(self, g, s):
        """
        :type g: List[int]
        :type s: List[int]
        :rtype: int
        """
        g.sort()
        s.sort()
        n , m = len(g) , len(s)
        l , r = 0 , 0 
        c = 0
        while l < n and r < m :
            if g[l] <= s[r] :
                c += 1
                l += 1
            r += 1
        return c