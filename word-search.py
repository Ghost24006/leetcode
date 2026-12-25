class Solution(object):
    def exist(self, board, word):
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool
        """
        def dfs(r , c , row , col , i) :
            if i == len(word) :
                return True
            if r < 0 or r >= row or c < 0 or c >= col or board[r][c] != word[i]:
                return False

            t = board[r][c]
            board[r][c] = -1
            found = (dfs(r + 1 , c , row , col , i + 1) or 
            dfs(r - 1 , c , row , col , i + 1) or
            dfs(r , c + 1 , row , col , i + 1) or 
            dfs(r , c - 1 , row , col , i + 1))

            board[r][c] = t
            
            return found

        row = len(board)
        col = len(board[0])

        i = 0
        for r in range(row) :
            for c in range(col) :
                if board[r][c] == word[i] :
                    if dfs(r , c , row , col , i) :
                        return True
        
        return False