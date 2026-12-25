class Solution(object):
    def findPeakGrid(self, mat):
        """
        :type mat: List[List[int]]
        :rtype: List[int]
        """
        left_col = 0
        right_col = len(mat[0]) - 1
        
        while left_col <= right_col:
            mid_col = (left_col + right_col) // 2
            max_row = 0
            
            
            for i in range(len(mat)):
                if mat[i][mid_col] > mat[max_row][mid_col]:
                    max_row = i
            
            data = mat[max_row][mid_col]
            
            
            left_element = mat[max_row][mid_col - 1] if mid_col - 1 >= 0 else -1
            right_element = mat[max_row][mid_col + 1] if mid_col + 1 < len(mat[0]) else -1
            
            if data > left_element and data > right_element:
                return [max_row, mid_col]
            elif right_element > data:
                left_col = mid_col + 1
            else:
                right_col = mid_col - 1
