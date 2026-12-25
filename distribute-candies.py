class Solution(object):
    def distributeCandies(self, candyType):
        """
        :type candyType: List[int]
        :rtype: int
        """
        res = set(candyType)
        h = len(candyType) // 2
        return min( h , len(res))