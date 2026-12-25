class Solution:
    def countValidSubstrings(self, s: str) -> int:
        l = 0
        n = len(s)
        c = 0

        last_a = -1
        last_valid = -1
        
        for r in range(n) :
            if s[r] == "a" :
                last_a = r
            elif s[r] == "b" :
                if last_a != -1 :
                    last_valid = max(last_valid , last_a)

            elif s[r] == "c" :
                if last_valid >= l :
                    l = last_valid + 1

            c += (r - l + 1)

        return c