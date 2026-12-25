class Solution(object):
    def minGroups(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: int
        """
        left , right = map(list , zip(*intervals))
        n = len(left)
        res = 1
        c = 0
        left.sort() , right.sort()
        i , j = 0 , 0
        while i < n  and j < n :
            if left[i] <= right[j] :
                c += 1
                i += 1
            else :
                c -= 1
                j += 1
            res = max(res , c)
        return res