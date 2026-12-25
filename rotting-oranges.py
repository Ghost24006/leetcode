class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        if not grid :
            return 0
        
        row = len(grid)
        col = len(grid[0])
        q = deque()
        fresh = 0
        mini = 0

        for i in range(row) :
            for j in range(col) :
                if grid[i][j] == 2 :
                    q.append((i ,j))
                elif grid[i][j] == 1 :
                    fresh += 1
                
        if fresh == 0 :
            return 0
        dir = [(1, 0 ) , (-1 , 0) , (0 , 1) , (0 , -1)]
        while q and fresh > 0 :
            mini += 1
            
            for _ in range(len(q)) :
                r , c = q.popleft()

                for i , j in dir :
                    nr , nc = r + i , c + j
                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 1 :
                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr , nc))

        return mini if fresh == 0 else -1