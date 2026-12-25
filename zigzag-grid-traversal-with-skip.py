class Solution(object):
    def zigzagTraversal(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: List[int]
        """
        r = len(grid)
        c = len(grid[0])
        l_to_r = True
        skip = False    
        res = []
        for i in range(r) :
            if l_to_r :
                for j in range(c) :
                    if not skip :
                        res.append(grid[i][j])
                    skip = not skip
            else :
                for j in range(c-1 , -1 , -1) :
                    if not skip :
                        res.append(grid[i][j])
                    skip = not skip
                
            l_to_r = not l_to_r
            
        return res