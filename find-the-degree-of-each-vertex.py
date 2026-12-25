class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        # for i in matrix :
        #     c = 0
        #     for j in i :
        #         if j == 1 :
        #             c += 1
        #     res.append(c)
        
        # return res

        return [sum(i) for i in matrix]