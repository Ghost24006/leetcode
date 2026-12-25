class Solution(object):
    def largestIsland(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        hash_map = {}
        island_id = [1]
        def dfs(r , c , row , col , current_id) :
            if r < 0 or r >= row or c < 0 or c >= col or grid[r][c] != 1 :
                return 0
            grid[r][c] = current_id

            return 1 + dfs(r - 1 , c , row , col , current_id) + dfs(r + 1 , c , row , col , current_id) + dfs(r , c - 1 , row , col , current_id) + dfs(r , c + 1 , row , col , current_id)

        island = 2
        row = len(grid)
        col = len(grid[0])
        for r in range(row) :
            for c in range(col) :
                if grid[r][c] == 1 :
                    size = dfs(r , c , row , col , island)
                    hash_map[island] = size
                    island += 1
        
        if not hash_map :
            return 1
        max_area = max(hash_map.values())

        for r in range(row) :
            for c in range(col) :
                if grid[r][c] == 0 :
                    seen = set()

                    for dr , dc in [(-1,0) , (1 , 0) , (0, -1) , (0 , 1)] :
                        nr , nc = r + dr , c + dc
                        if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] > 1 :
                            seen.add(grid[nr][nc])

                    cur_area = 1
                    for i in seen :
                        cur_area += hash_map[i]
                    
                    max_area = max(max_area , cur_area)
        
        return max_area  