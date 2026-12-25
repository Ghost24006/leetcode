class Solution(object):
    def halvesAreAlike(self, s):
        """
        :type s: str
        :rtype: bool
        """
        s1_c = s2_c = 0
        s1 = s[:len(s) // 2]
        s2 = s[len(s) // 2 :]
        for i in range(len(s1)) :
            if s1[i] in "AEIOUaeiou" :
                s1_c += 1
            if s2[i] in "AEIOUaeiou" :
                s2_c += 1
            
        return s1_c == s2_c