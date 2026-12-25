from collections import Counter
class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: int
        """
        ch = Counter(s)
        length = 0
        has_odd = False

        for i in ch.values() :
            if i%2 == 0 :
                length += i
            else :
                length += i - 1
                has_odd = True
        if has_odd :
            length += 1
        return length