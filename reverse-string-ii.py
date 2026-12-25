class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        l = list(s)
        n = len(l)
        for i in range(0 , n , 2 * k) :
            l[i : i + k] = l[i : i + k][::-1]
        
        return "".join(l)