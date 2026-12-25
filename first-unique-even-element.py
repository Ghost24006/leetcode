class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        s = Counter(nums)
        for i in nums :
            if i % 2 == 0 and s[i] == 1 :
                return i
        return -1
    