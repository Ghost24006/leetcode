class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        c = 0
        for i in nums :
            if (10 <= i <= 99) or (1000 <= i <= 9999) or (i == 100000) : # saare even digits wale numbers hi ayenge na condition ke andr
                c += 1
        return c