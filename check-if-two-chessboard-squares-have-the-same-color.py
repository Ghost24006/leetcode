class Solution(object):
    def checkTwoChessboards(self, coordinate1, coordinate2):
        """
        :type coordinate1: str
        :type coordinate2: str
        :rtype: bool
        """
        f_col = ord(coordinate1[0]) - ord("a")
        f_row = int(coordinate1[1])
        s_col = ord(coordinate2[0]) - ord("a")
        s_row = int(coordinate2[1])
        return (f_col + f_row) % 2 == (s_col + s_row) % 2