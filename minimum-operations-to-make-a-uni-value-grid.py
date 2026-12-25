class Solution(object):
    def minOperations(self, grid, x):
        """
        :type grid: List[List[int]]
        :type x: int
        :rtype: int
        """
        if not grid :
            return -1
        res = []
        for i in grid :
            for j in i :
                res.append(j)
        
        res.sort()
        for i in range(len(res)) :
            if (res[i] - res[0]) % x != 0 :
                return -1
        med = res[len(res) // 2]
        tot = 0
        for i in res :
            tot += abs(i - med) // x
        
        return tot