class Solution(object):
    def finalPrices(self, prices):
        """
        :type prices: List[int]
        :rtype: List[int]
        """
        stk = []
        ans = prices[:]
        n = len(prices)

        for i in range(n-1 , -1 , -1) :
            while stk and stk[-1] > prices[i] :
                stk.pop()
            if stk :
                ans[i] = prices[i] - stk[-1]
            stk.append(prices[i])
        return ans