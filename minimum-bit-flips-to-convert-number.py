class Solution(object):
    def minBitFlips(self, start, goal):
        """
        :type start: int
        :type goal: int
        :rtype: int
        """
        ans = start ^ goal
        c = 0

        for i in range(32) :
            if ans & (1 << i) != 0 :
                c += 1

        return c