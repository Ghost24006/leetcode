class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        n = len(nums)
        if not nums :
            return []

        res = []
        n = len(nums)

        for i in range(0 , n , 2) :
            cur_freq = nums[i]
            cur_val = nums[i+1]

            j = 0
            while j < cur_freq :
                res.append(cur_val)
                j += 1
        
        return res