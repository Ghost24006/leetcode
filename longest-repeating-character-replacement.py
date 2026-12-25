class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        n = len(s)
        l = 0
        d = {}
        maxi = 0
        max_freq = 0
        for r in range(n) :
            d[s[r]] = d.get(s[r] , 0)+1
            max_freq = max(max_freq , d[s[r]])

            if (r-l+1) - max_freq > k :
                d[s[l]] -= 1
                l += 1
            if (r-l+1) - max_freq <= k :
                maxi = max(maxi , r-l+1)
        return maxi