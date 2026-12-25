class Solution(object):
    def findPoisonedDuration(self, timeSeries, duration):
        """
        :type timeSeries: List[int]
        :type duration: int
        :rtype: int
        """
        tot = 0
        for i in range(1 , len(timeSeries)) :
            gap = timeSeries[i] - timeSeries[i - 1]
            tot += min(gap , duration)
        
        tot += duration
        return tot