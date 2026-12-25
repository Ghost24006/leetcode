class Solution(object):
    def hasAllCodes(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: bool
        """
        s1 = set()
        for i in range(len(s) - k +1)  :
            s1.add(s[i:i+k])
        return len(s1) == 2**k