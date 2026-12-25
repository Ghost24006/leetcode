class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """

        if n == 1 :
            return True 

        def find_sum(num) :
            s = 0
            while num :
                rem = num % 10
                s = s + rem**2
                num //= 10
            return s
        hash_set = set()
        while n != 1 and n not in hash_set :
            hash_set.add(n)
            n = find_sum(n)
        return n == 1