class Solution(object):
    def numWaterBottles(self, numBottles, numExchange):
        """
        :type numBottles: int
        :type numExchange: int
        :rtype: int
        """
        tot = numBottles
        empty_bottle = numBottles
        while empty_bottle >= numExchange :
            new_bot = empty_bottle // numExchange 
            rem_empty = empty_bottle % numExchange 
            tot += new_bot

            empty_bottle = new_bot + rem_empty
        
        return tot