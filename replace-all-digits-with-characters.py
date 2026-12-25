class Solution:
    def replaceDigits(self, s: str) -> str:
        check = list(s)
        for i in range(1 , len(s) , 2) :
            check[i] = chr(ord(check[i - 1]) + int(check[i]))
        
        return "".join(check)