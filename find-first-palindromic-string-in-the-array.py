class Solution(object):
    def firstPalindrome(self, words):
        """
        :type words: List[str]
        :rtype: str
        """
        for i in words :
            l = 0
            r = len(i) - 1
            while l <= r :
                if i[l] != i[r] :
                    break
                l += 1
                r -= 1
            else :
                return i
            
        return ""