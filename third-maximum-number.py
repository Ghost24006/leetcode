class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        b = list(set(nums))
        b.sort()
        if len(b) >= 3 :
            return b[-3]
        else :
            return max(b)
            