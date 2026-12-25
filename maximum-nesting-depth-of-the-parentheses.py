class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """

        cur_max = 0
        maxi = 0
        
        for i in s :
            if i == ")" :
                cur_max -= 1
            elif i == "(" :
                cur_max += 1

                maxi = max(maxi , cur_max)
        
        return maxi