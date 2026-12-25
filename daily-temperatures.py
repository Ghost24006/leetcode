class Solution(object):
    def dailyTemperatures(self, temperatures):
        """
        :type temperatures: List[int]
        :rtype: List[int]
        """
        n = len(temperatures)
        ans = [0] * n
        stk = []

        for i in range(n) :
            cur = temperatures[i]
            while stk and temperatures[stk[-1]] < cur :
                popp = stk.pop()
                ans[popp] = i - popp
            stk.append(i)
        return ans