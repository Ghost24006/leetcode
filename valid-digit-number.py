class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        flag = False
        temp = n

        while temp >= 1 :
            rem = temp % 10
            if rem == x :
                flag = True
            temp //= 10
        if not flag :
            return False
        
        digit = n
        while digit >= 10 :
            digit //= 10
        
        return digit != x