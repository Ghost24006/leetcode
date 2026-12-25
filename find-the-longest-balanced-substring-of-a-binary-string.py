class Solution:
    def findTheLongestBalancedSubstring(self, s: str) -> int:
        if not s :
            return 0
        
        c = 0
        i = 0
        while i < len(s) :
            z = 0
            one = 0
            while i < len(s) and s[i] == "0" :
                z += 1
                i += 1
            while i < len(s) and s[i] == "1" :
                one += 1
                i += 1
            
            c = max(c , min(z , one)*2)
        return c