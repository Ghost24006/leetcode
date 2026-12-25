class Solution:
    def largestLocal(self, grid: list[list[int]]) -> list[list[int]]:
        n = len(grid)
        req_size = [[0]*(n-2) for _ in range(n-2)]
        for i in range(n-2) :
            for j in range(n-2) :

                cur_max = 0
                for r in range(i , i+3) :
                    for c  in range(j , j+3) :
                        cur_max = max(cur_max , grid[r][c])
                
                req_size[i][j] = cur_max
            
        return req_size