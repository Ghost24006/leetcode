class Solution(object):
    def removeDuplicates(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        res = []
        c = []

        for i in s :
            res.append(i)

            if len(res) > 1 and res[-1] == res[-2] :
                c.append(c[-1] + 1)

            else :
                c.append(1)

            if c[-1] == k :
                del res[-k : ]
                del c[-k : ]

        
        return "".join(res)