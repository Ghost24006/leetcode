class Solution:
    def largestEven(self, s: str) -> str:
        while s :
            if int(s[-1]) % 2 != 0 :
                s = s[:-1]
            if s and int(s[-1]) % 2 == 0 :
                break
            if not s :
                return ""
        return s
        # return s.rstrip("1")