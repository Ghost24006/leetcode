class Solution:
    def countEven(self, num: int) -> int:
        #1. Agar num ke saare digits ka sum Even hai, toh answer seedhe num // 2 hota hai.
        #2. Agar num ke saare digits ka sum Odd hai, toh answer (num - 1) // 2 hota hai.

        res = 0
        temp = num
        while num > 0 :
            res += num % 10
            num //= 10
        if res % 2 == 0 :
            return temp // 2
        else :
            return (temp - 1)  // 2