class Solution:
    def countAsterisks(self, s: str) -> int:
        found = False
        c = 0
        for i in s :
            if i == "*" and not found :
                c += 1
            if i == "|" :
                found = not (found)
        
        return c