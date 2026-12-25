class Solution(object):
    def decrypt(self, code, k):
        """
        :type code: List[int]
        :type k: int
        :rtype: List[int]
        """
        n = len(code)
        res = [0] * n
        if k > 0 :
            s = sum(code[1:k+1])
            res[0] = s
            for i in range(1,n) :
                s += code[(i+k)%n]-code[i]
                res[i] = s
            return res
        
        elif k < 0 :
            val = abs(k)
            s = sum(code[-val:])
            res[0] = s
            for i in range(1 , n) :
                s += code[i-1] - code[(i-1-val)%n]
                res[i] = s
            return res
        else :
            return res