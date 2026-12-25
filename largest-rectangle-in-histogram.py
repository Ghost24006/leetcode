class Solution(object):
    def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        heights.append(0)
        n = len(heights)
        stk = []
        max_h = 0
        for i in range(n) :
            while stk and heights[i] < heights[stk[-1]] :
                h = heights[stk.pop()]
                r = i

                l = stk[-1] if stk else -1

                max_h = max(max_h , h*(r-l-1))
            stk.append(i)

        return max_h