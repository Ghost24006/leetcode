class Solution(object):
    def minOperations(self, logs):
        """
        :type logs: List[str]
        :rtype: int
        """
        h = 0
        for i in logs :
            if i  == "../" :
                if h > 0 :
                    h -= 1
            elif i != "./" :
                h += 1
        return h