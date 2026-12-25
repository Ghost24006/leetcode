class Solution(object):
    def validPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        n = len(s)
        l , r = 0 , n-1
        while l <= r :
            if s[l] == s[r] :
                l += 1
                r -= 1
            else :
                op1 = s[l+1:r+1]
                op2 = s[l:r]
                return op1 == op1[::-1] or op2 == op2[::-1]
        return True