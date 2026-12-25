class Solution(object):
    def countPrimeSetBits(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: int
        """
        c = 0
        check = {2,3,5,7,11,13,17,19}
        for i in range(left,right+1) :
            t = (bin(i).count('1'))
            if t in check :
                c += 1
        return c