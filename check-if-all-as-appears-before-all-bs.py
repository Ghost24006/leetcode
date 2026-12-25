class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """
        found = False
        for i in s :
            if i == "b" :
                found = True
            elif i == "a" and found :
                return False
        return True
        
        return found