class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """

        cur = 0
        max_alt = 0

        for i in gain :
            cur = cur + i
            max_alt = max(max_alt , cur)

        return max_alt