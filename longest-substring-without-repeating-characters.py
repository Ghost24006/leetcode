class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        maxi = 0
        # Sliding windows 
        l , r = 0 , 0
        dic = {}
        while r < n :
            if s[r] in dic :
                if dic[s[r]] >= l :
                    l = dic[s[r]] + 1
            maxi = max(maxi , r-l+1)
            dic[s[r]] = r
            r += 1
        return maxi