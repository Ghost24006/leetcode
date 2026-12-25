class Solution(object):
    def truncateSentence(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        space_count = 0
        for i in range(len(s)) :
            if s[i] == " " :
                space_count += 1
                if space_count == k :
                    return s[:i]
        
        return s