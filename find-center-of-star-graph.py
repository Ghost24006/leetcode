class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        a = edges[0]
        b = edges[1]

        if a[0] == b[0] or a[0] == b[1] :
            return a[0]
        return a[1]