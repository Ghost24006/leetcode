class Solution(object):
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """

        def dfs(r , c , row , col) :
            if r < 0 or r >= row or c < 0 or c >= col or grid[r][c] == "0":
                return
            
            grid[r][c] = "0"
            dfs(r + 1 , c , row , col)
            dfs(r - 1 , c , row , col)
            dfs(r , c + 1 , row , col)
            dfs(r , c - 1 , row , col)
    
        if not grid :
            return 0
        
        row = len(grid)
        col = len(grid[0])
        no_of_island = 0


        for r in range(row) :
            for c in range(col) :
                if grid[r][c] == "1" :
                    no_of_island += 1
                    dfs(r , c , row , col)
                
        return no_of_island