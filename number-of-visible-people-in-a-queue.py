class Solution(object):
    def canSeePersonsCount(self, heights):
        """
        :type heights: List[int]
        :rtype: List[int]
        """
        n = len(heights)

        res = [0] * n # result
        stk = [] # monotonic stack

        for i in range(n-1 , -1 , -1) :
            c = 0

            while stk and stk[-1] < heights[i] :
                stk.pop()
                c += 1
            
            if stk :
                c += 1
            
            res[i] = c

            stk.append(heights[i])
        
        return res