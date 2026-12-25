class Solution(object):
    def squareIsWhite(self, coordinates):
        """
        :type coordinates: str
        :rtype: bool
        """
        r1 = ord(coordinates[0]) - ord("a")
        c1 = int(coordinates[1])

        return ( r1 + c1 ) % 2 == 0