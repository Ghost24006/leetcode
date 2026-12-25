class Solution(object):
    def numberOfSteps(self, num):
        """
        :type num: int
        :rtype: int
        """

        c = 0

        while num > 0 :
            if num % 2 == 0 :
                num //= 2
                c += 1
            elif num % 2 == 1 :
                num -= 1
                c += 1
            
        return c