class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        intervals.sort(key = lambda x : x[1])
        c = 0
        last_end = intervals[0][1]
        n = len(intervals)

        for i in range(1 , n) :
            if intervals[i][0] < last_end :
                c += 1
            else :
                last_end = intervals[i][1]
        return c