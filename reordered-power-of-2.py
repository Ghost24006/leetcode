class Solution(object):
    def reorderedPowerOf2(self, n):
        """
        :type n: int
        :rtype: bool
        """

        num = sorted(str(n))

        for i in range(30) :
            power = 2 ** i

            if sorted(str(power)) == num :
                return True
        
        return False