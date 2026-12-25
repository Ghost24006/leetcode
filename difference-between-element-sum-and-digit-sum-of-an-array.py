class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        s = 0
        s1 = 0
        for i in nums :
            s += i
            while i > 0:
                s1 += i % 10
                i //= 10
        return abs(s - s1)