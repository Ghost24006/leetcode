class Solution(object):
    def numEnclaves(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        
        def dfs(r , c , row , col) :
            if r < 0 or r >= row or c < 0 or c >= col or grid[r][c] != 1 :
                return 
            grid[r][c] = 3
            dfs(r + 1 , c , row , col)
            dfs(r - 1 , c , row , col)
            dfs(r , c + 1 , row , col)
            dfs(r , c - 1 , row , col)

        
        if not grid :
            return
        
        row = len(grid)
        col = len(grid[0])
        for r in range(row) :
            for c in range(col) :
                is_bound = (r == 0 or r == row - 1 or c == 0 or c == col - 1)
                if is_bound and grid[r][c] == 1 :
                    dfs(r , c , row , col)

        count = 0  
        for r in range(row) :
            for c in range(col) :
                if grid[r][c] == 1 :
                    grid[r][c] = 0
                    count += 1
                elif grid[r][c] == 3 :
                    grid[r][c] = 0
        
        return count