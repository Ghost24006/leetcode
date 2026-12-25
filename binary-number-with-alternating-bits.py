class Solution(object):
    def hasAlternatingBits(self, n):
        """
        :type n: int
        :rtype: bool
        """
        a=format(n,'b')
        if '11' in a or '00' in a:
            return False
        else:
            return True
        