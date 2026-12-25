class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        res = 0
        for i in nums :
            num = str(i)
            ans = max(num)

            dig = ans * len(num)
            res += int(dig)
        
        return res