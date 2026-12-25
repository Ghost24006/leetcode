class Solution:
    def reverseSubmatrix(self, grid: List[List[int]], x: int, y: int, k: int) -> List[List[int]]:
        top_row = x
        bottom_row = x + k - 1
        
        while top_row < bottom_row:
            for c in range(y, y + k):
                grid[top_row][c], grid[bottom_row][c] = grid[bottom_row][c], grid[top_row][c]
            
            top_row += 1
            bottom_row -= 1
            
        return grid
