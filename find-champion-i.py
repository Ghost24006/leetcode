class Solution:
    def findChampion(self, grid: List[List[int]]) -> int:
        n = len(grid)
        last_valid = -1
        for i in range(len(grid)) :
            s = grid[i].count(1)
            if s == n-1 :
                last_valid = i
        
        return last_valid