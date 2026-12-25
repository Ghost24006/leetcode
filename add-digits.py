class Solution(object):
    def addDigits(self, num):
        """
        :type num: int
        :rtype: int
        """

        def solve (num) :
            if num < 10 :
                return num
            tot = 0
            while num :
                tot += num % 10
                num //= 10
            
            return solve(tot)
        
        return solve(num)