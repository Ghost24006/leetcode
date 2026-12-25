class Solution(object):
    def findDiagonalOrder(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[int]
        """
        if not mat :
            return []
        
        row , col = len(mat) , len(mat[0])
        res = []

        r , c = 0 , 0 
        direction = 1
        # 1 mtlb upar direction and 0 mtlb down ok ?
        for _ in range(row * col) :
            res.append(mat[r][c])

            if direction == 1 :
                # Mtlb we are going up
                if c == col - 1 :
                    r += 1
                    direction = 0
                elif r == 0 :
                    c += 1
                    direction = 0
                else :
                    r -= 1
                    c += 1
            else :
                # Mtlb we are going down
                if r == row - 1 :
                    c += 1
                    direction = 1
                elif c == 0 :
                    r += 1
                    direction = 1
                else :
                    r += 1
                    c -= 1
        
        return res