class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """

        n = len(prices)

        min_price = float("inf")
        maxi = 0

        for i in range(n) :
            min_price = min(min_price , prices[i])
            maxi = max(maxi , prices[i] - min_price)
        return maxi