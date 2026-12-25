class Solution(object):
    def diagonalSum(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: int
        """
        r = len(mat)
        c = len(mat[0])
        s = 0
        for i in range(r) :
            for j in range(c) :
                if (i == j) or (i + j == r - 1) :
                    s += mat[i][j]

        return s