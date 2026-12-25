class Solution(object):
    def rotateString(self, s, goal):
        """
        :type s: str
        :type goal: str
        :rtype: bool
        """
        s1 = ""
        for i in range(len(s)) :
            s1 = s[i+1:] + s[:i+1]
            if s1 == goal :
                return True
        return False