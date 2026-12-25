class Solution:
    def maxDigitRange(self, nums: list[int]) -> int:
        max_rang = -1
        res = 0
        for i in nums:
            num = str(i)
            curr_rang = int(max(num)) - int(min(num))
            
            if curr_rang > max_rang:
                max_rang = curr_rang
                res = i          
            elif curr_rang == max_rang:
                res += i         
                
        return res
