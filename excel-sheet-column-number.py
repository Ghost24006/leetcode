class Solution(object):
    def titleToNumber(self, columnTitle):
        """
        :type columnTitle: str
        :rtype: int
        """
        ans = 0
        
        for char in columnTitle:
            ans = ans * 26
                
            current_value = ord(char) - ord('A') + 1
            
            ans += current_value
            
        return ans
