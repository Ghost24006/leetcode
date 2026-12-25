class Solution:
    def largestPerimeter(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 2 :
            return 0
        nums.sort()
        # i = 0
        for j in range(n - 2) :
            c = nums[ -j - 1]
            b = nums[ -j - 2]
            a = nums[ -j - 3]
            if a + b > c :
                return a + b + c
        
        return 0