class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n = len(grid)
        check = [0] * (n * n + 1)
        dob = mis = -1
        for i in grid :
            for j in i :
                check[j] += 1
            
        for i in range(1 , n * n + 1) :
            if check[i] == 2:
                dob = i
            elif check[i] == 0 :
                mis = i
            
        return [dob , mis]