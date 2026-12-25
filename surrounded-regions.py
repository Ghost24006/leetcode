class Solution(object):
    def solve(self, board):
        """
        :type board: List[List[str]]
        :rtype: None Do not return anything, modify board in-place instead.
        """
        def dfs(r , c , row , col) :
            if r < 0 or r >= row or c < 0 or c >= col or board[r][c] != "O" :
                return 
            
            board[r][c] = "T"
            dfs(r + 1 , c , row , col)
            dfs(r - 1 , c , row , col)
            dfs(r , c + 1 , row , col)
            dfs(r , c - 1 , row , col)

        if not board :
            return 
        
        row = len(board)
        col = len(board[0])

        for r in range(row) :
            for c in range(col) :
                boundary = (r == 0 or r == row - 1 or c == 0 or c == col - 1)
                if boundary and board[r][c] == "O" :
                    dfs(r , c , row , col)
                
        
        for r in range(row) :
            for c in range(col) :
                if board[r][c] == "O" :
                    board[r][c] = "X"
                elif board[r][c] == "T" :
                    board[r][c] = "O"
