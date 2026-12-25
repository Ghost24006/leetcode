class Solution(object):
    def floodFill(self, image, sr, sc, color):
        """
        :type image: List[List[int]]
        :type sr: int
        :type sc: int
        :type color: int
        :rtype: List[List[int]]
        """
        strt_clr = image[sr][sc]
        
        # Helper function coding logic ko repeat na karne ke liye
        def flood(i, j, color, strt_clr, image):
            if i < 0 or j < 0:
                return
            if i >= len(image) or j >= len(image[0]):
                return
            if image[i][j] != strt_clr:
                return
                
            image[i][j] = color
            flood(i-1, j, color, strt_clr, image) # Up
            flood(i, j-1, color, strt_clr, image) # Left
            flood(i, j+1, color, strt_clr, image) # Right
            flood(i+1, j, color, strt_clr, image) # Down

        # Infinite loop se bachne ke liye safe check
        if strt_clr != color:
            flood(sr, sc, color, strt_clr, image)
            
        return image
