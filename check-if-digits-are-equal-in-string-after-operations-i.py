class Solution:
    def hasSameDigits(self, s: str) -> bool:
        if not s :
            return False
        i = 0
        while len(s) > 2 :
            res = []
            for i in range(len(s) - 1) :
                digit = str((int(s[i]) + int(s[i+1])) % 10)
                res.append(digit)
            
            s = "".join(res)
        

        return s[0] == s[1]