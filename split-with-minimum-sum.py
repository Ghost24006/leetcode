class Solution:
    def splitNum(self, num: int) -> int:
        sorted_digit = sorted(str(num))

        n1 = ""
        n2 = ""

        for i in range(len(sorted_digit)) :
            if i % 2 == 0 :
                n1 += sorted_digit[i]
            else :
                n2 += sorted_digit[i]

            
        return int(n1) + int(n2)