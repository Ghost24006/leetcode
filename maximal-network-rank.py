class Solution(object):
    def maximalNetworkRank(self, n, roads):
        """
        :type n: int
        :type roads: List[List[int]]
        :rtype: int
        """
        # yaha jst degree rakh rhe hai har city ki
        degree = [0] * n
        #agr direct road hai mtlb a->b and b->a to repeat nahi hoga
        direct_road = set()
        for u , v in roads :
            degree[u] += 1
            degree[v] += 1
            direct_road.add((u , v)) # a->b
            direct_road.add((v , u)) # b->a
        
        maxi = 0
        for i in range(n) :
            for j in range(i + 1 , n) :
                rank = degree[i] + degree[j]

                # agr direct road hai to minus hoga rank by 1
                if (i , j) in direct_road :
                    rank -= 1
                
                if rank > maxi :
                    maxi = rank
        
        return maxi