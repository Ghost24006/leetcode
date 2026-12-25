class Solution(object):
    def scoreOfParentheses(self, s):
        """
        :type s: str
        :rtype: int
        """
        stk = []
        stk.append(0)
        for i in s :
            if i == "(" :
                stk.append(0)
            else :
                cur = stk.pop()
                val = max(2*cur , 1)
                stk[-1] += val
        return stk[-1 ]