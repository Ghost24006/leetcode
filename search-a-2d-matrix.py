class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        row = len(matrix)
        col = len(matrix[0])

        low_row = 0
        high_row = row - 1

        low = 0
        high = col - 1

        targeted_row = -1
        #First binary search to find the targeted row.
        while low_row <= high_row :
            mid_row = (low_row + high_row ) // 2

            if target >= matrix[mid_row][0] and target <= matrix[mid_row][col - 1] :
                targeted_row = mid_row
                break
            elif target < matrix[mid_row][0] :
                high_row = mid_row - 1
            else :
                low_row = mid_row + 1
        
        if targeted_row == -1 :
            return False
        else :
            # Second binary search for finding the element in the targeted row.

            t_row = matrix[targeted_row]
            while low <= high :
                mid = (low + high) // 2

                if target == t_row[mid] :
                    return True
                elif target > t_row[mid] :
                    low = mid + 1
                else :
                    high = mid - 1
            
            return False