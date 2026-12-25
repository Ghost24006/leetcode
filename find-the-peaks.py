class Solution(object):
    def findPeaks(self, mountain):
        """
        :type mountain: List[int]
        :rtype: List[int]
        """
        res = []
        for i in range(0 , len(mountain)) :
            if ((i != 0) and (i != len(mountain) - 1)) and mountain[i] > mountain[i-1] and mountain[i] > mountain[i+1] :
                res.append(i)
        return res