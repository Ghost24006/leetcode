class Solution(object):
    def totalNQueens(self, n):
        """
        :type n: int
        :rtype: List[List[str]]
        """
        # board = ["." * n for _ in range(n)]
        ans = []
        col = 0
        c = 0

        def solve_queen ( col , leftrow , updiagonal , lowdiagonal , n  , c) :
            if col == n :
                # ans.append(list(board[:]))
                c += 1
                return c

            for row in range(n) :
                if (                    # Agr ye teeno codition satisfy krega tbhi mtlb wo ek safe spot hai and waha queen place kr skte hai.
                    leftrow[row] == 0
                    and updiagonal[row+col] == 0
                    and lowdiagonal[(n-1)+(col-row)] == 0
                ) :
                    # board[row] = board[row][:col] + "Q" + board[row][col+1:]        # Queen Q ko place krenge
                    leftrow[row] = 1                        # Jese hi place kra tb uske corresponding index ko update krunag teeno hashed list me 1 ko from 0
                    updiagonal[row+col] = 1
                    lowdiagonal[n-1+col-row] = 1
                    c = solve_queen(col + 1 , leftrow , updiagonal , lowdiagonal , n , c )     # Recusive call for the next column value
                    # board[row] = board[row][:col] + "." + board[row][col+1:]            # agr us column pe koi valid spot nhi h to kyya krenge ? board me wapis "." dalenge and hashed list me us index ko 0.
                    leftrow[row] = 0
                    updiagonal[row+col] = 0
                    lowdiagonal[n-1+col-row] = 0
            return c

        leftrow = [0]*n     # Length of the leftrow hashed list is same as size of n
        updiagonal = [0]*(2*n-1)      # Length of the updiagonal hashed list is same as size of 2n-1
        lowdiagonal = [0]*(2*n-1)    # Length of the lowdiagonal hashed list is same as the size of 2n-1

        res = solve_queen( col , leftrow , updiagonal , lowdiagonal , n , c)
        return res