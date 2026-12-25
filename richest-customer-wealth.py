class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        maxx = 0

        for i in accounts :
            maxx = max(maxx , sum(i))

        return maxx