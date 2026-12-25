class Solution:
    def findRotation(self, mat: list[list[int]], target: list[list[int]]) -> bool:
        maxi = len(mat)
        for _ in range(4) :
            if mat == target :
                return True

            for i in range(maxi) :
                for j in range(i + 1 , maxi) :
                    mat[i][j] , mat[j][i] = mat[j][i] , mat[i][j]
                
            
            for i in mat :
                i.reverse()
        
        return False