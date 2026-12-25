class Solution(object):
    def setZeroes(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        row = len(matrix)
        col = len(matrix[0])

        row_tracker = [0 for _ in range(row)]
        col_tracker = [0 for _ in range(col)]

        for i in range(row) :
            for j in range(col) :
                if matrix[i][j] == 0 :
                    row_tracker[i] = -1
                    col_tracker[j] = -1

        for i in range(row) :
            for j in range(col) :
                if row_tracker[i] == -1 or col_tracker[j] == -1 :
                    matrix[i][j] = 0

                