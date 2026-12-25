class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s) > k :
            res = []

            for i in range(0 , len(s) , k) :
                dig = s[i : i + k]
                summ = sum(int(i) for i in dig)
                res.append(str(summ))
            
            s = "".join(res)
        
        return s