class Solution(object):
    def closedIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        def dfs(r , c , row , col) :
            if r < 0 or r >= row or c < 0 or c >= col or grid[r][c] != 0 :
                return
            grid[r][c] = 2

            dfs(r + 1 , c , row , col)
            dfs(r - 1 , c , row , col)
            dfs(r , c + 1 , row , col)
            dfs(r , c - 1 , row , col)

        
        row = len(grid)
        col = len(grid[0])

        for r in range(row) :
            for c in range(col) :
                bound = (r == 0 or r == row - 1 or c == 0 or c == col - 1)
                if bound and grid[r][c] == 0 : 
                    dfs(r , c , row , col)
        
        count = 0

        for r in range(row - 1) :
            for c in range(col - 1) :
                if grid[r][c] == 0 :
                    count += 1
                    dfs(r , c , row , col)

        return count