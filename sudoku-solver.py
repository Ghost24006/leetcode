class Solution(object):
    def solveSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: None Do not return anything, modify board in-place instead.
        """
        
        row = [[0] * 10 for _ in range(9)]
        col = [[0] * 10 for _ in range(9)]
        box = [[0] * 10 for _ in range(9)]

        for i in range(9) :
            for j in range(9) :
                if board[i][j] != "." :
                    num = int(board[i][j])
                    box_ind = (i // 3) * 3 + (j // 3)
                    row[i][num] = 1
                    col[j][num] = 1
                    box[box_ind][num] = 1
        
        def solve( r , c) :
            if r == 9 :
                return True
            
            if c == 9 :
                return solve(r+1 , 0)
            
            if board[r][c] != "." :
                return solve(r , c + 1)
            box_ind = (r // 3) * 3 + (c // 3)

            for i in range(1 , 10) :
                if row[r][i] == 0 and col[c][i] == 0 and box[box_ind][i] == 0 :
                    board[r][c] = str(i)
                    row[r][i] = 1
                    col[c][i] = 1
                    box[box_ind][i] = 1

                    if solve( r , c+1) :
                        return True

                    board[r][c] = "."
                    row[r][i] = 0
                    col[c][i] = 0
                    box[box_ind][i] = 0

            return False

        solve(0 , 0)
