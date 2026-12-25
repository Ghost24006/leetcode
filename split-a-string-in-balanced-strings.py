class Solution(object):
    def balancedStringSplit(self, s):
        """
        :type s: str
        :rtype: int
        """
        bal = 0
        ans = 0
        for i in s :
            if i == "L" :
                bal += 1
            elif i == "R" :
                bal -= 1
            if bal == 0 :
                ans += 1
        return ans