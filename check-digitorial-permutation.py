class Solution(object):
    def isDigitorialPermutation(self, n):
        """
        :type n: int
        :rtype: bool
        """
        # def fact(num) :
        #     fact = 1
        #     while num <= 1 :
        #         fact *= num
        #         num -= 1
            
        #     return fact
        # temp = n
        # tot = 0
        # while n // 10 != 0 :
        #     tot += fact(n % 10)
        

        # return tot == n
        # this is the brute force approach where the TC is factorial of the number which will cause TLE.

        fact = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]
        temp = n
        tot = 0

        while temp > 0 :
            digit = temp % 10
            tot += fact[digit]
            temp //= 10

        return sorted(str(tot)) == sorted(str(n)) 