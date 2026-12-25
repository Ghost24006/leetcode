class Solution:
    def countValidSubstrings(self, s: str) -> int:
        c = 0
        l = 0
        n = len(s)
        for r in range(n) :
            if r -2 >= l and s[r-2 : r+1] == "abc" :
                l = (r - 2) + 1
            c += (r - l + 1)

        return c