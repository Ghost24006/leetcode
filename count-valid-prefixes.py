class Solution:
    def countValidPrefixes(self, s: str) -> int:
        tot = 0
        one = zero = 0
        for i in s :
            if i == "1" :
                one += 1
            else :
                zero += 1

            if abs(one - zero) <= 1 :
                tot += 1
        
        return tot