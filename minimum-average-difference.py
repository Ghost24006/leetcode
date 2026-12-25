class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        tot = sum(nums)
        add = 0
        j = 1
        ans = 0
        result = float("inf")
        n = len(nums)
        for i in nums :
            add += i
            r = (tot - add) // (n - j) if n - j > 0 else 0
            temp = abs((add // j) - r)
            if temp < result :
                result = temp
                ans = j - 1
            j += 1
        
        return ans