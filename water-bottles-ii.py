class Solution(object):
    def maxBottlesDrunk(self, numBottles, numExchange):
        """
        :type numBottles: int
        :type numExchange: int
        :rtype: int
        """
        tot = numBottles
        empty_bottle = numBottles
        while empty_bottle >= numExchange :
            empty_bottle -= numExchange
            tot += 1
            empty_bottle += 1

            numExchange += 1
        return tot