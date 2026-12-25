class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        maxxi = 2 ** 31 - 1
        mini = -2 ** 31
        sign = -1 if x < 0 else 1
        rev = 0
        x1 = abs(x)
        while x1 != 0:
            rem = x1 % 10
            rev = rev * 10 + rem
            x1 //= 10
        
        res = sign * rev
        if res > maxxi or res < mini :
            return 0
        
        return res