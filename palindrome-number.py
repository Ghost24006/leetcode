class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        temp = x
        comp = str(x)[::-1]
        if(comp) == str(temp) :
            return True
        else:
            return False
