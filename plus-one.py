class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        s=""
        for i in digits:
            s=s+str(i)
        s1=int(s)+1
        return list(map(int, str(s1)))
        

        