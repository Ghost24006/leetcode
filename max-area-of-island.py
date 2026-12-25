class Solution(object):
    def maxAreaOfIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """

        island = [0]
        def dfs(i , j , row , col) :
            if i < 0 or i >= row or j < 0 or j >= col or grid[i][j] == 0 :
                return 0 
            
            grid[i][j] = 0
            island[0] += 1
            dfs(i + 1 , j , row , col)
            dfs(i - 1 , j , row , col)
            dfs(i , j + 1 , row , col)
            dfs(i , j - 1 , row , col)

        if not grid :
            return 0
        row = len(grid)
        col = len(grid[0])
        max_len = 0

        for i in range(row) :
            for j in range(col) :
                if grid[i][j] == 1 :
                    island[0] = 0
                    dfs(i , j , row , col)
                    max_len = max(max_len , island[0])
                    
        return max_len