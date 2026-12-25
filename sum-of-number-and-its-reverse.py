class Solution:
    def sumOfNumberAndReverse(self, num: int) -> bool:
        if num < 0 :
            return False
        
        for i in range(num + 1) :
            rev = int(str(i)[::-1])

            if rev + i == num :
                return True

        return False