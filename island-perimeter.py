class Solution(object):
    def islandPerimeter(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        # def dfs(r , c , row , col) :
        #     if r < 0 or r >= row or c < 0 or c >= col or grid[r][c] == 0 :
        #         return 1
        #     if grid[r][c] == -1 :
        #         return 0
        
        #     grid[r][c] = -1
        #     tot = 0
        #     tot += dfs(r - 1 , c , row , col)
        #     tot += dfs(r + 1 , c , row , col)
        #     tot += dfs(r , c - 1 , row , col)
        #     tot += dfs(r , c + 1 , row , col)

        #     return tot
        
        # row = len(grid)
        # col = len(grid[0])
        # for r in range(row) :
        #     for c in range(col) :
        #         if grid[r][c] == 1 :
        #             return dfs(r , c , row , col)
        # return 0
        tot = 0
        row = len(grid)
        col = len(grid[0])
        for r in range(row) :
            for c in range(col) :
                if grid[r][c] == 1 :
                    tot += 4
                    if r > 0 and grid[r - 1][c] == 1 :
                        tot -= 2
                    if c > 0 and grid[r][c - 1] == 1 :
                        tot -= 2

        return tot  