class Solution:
    def lastVisitedIntegers(self, nums: List[int]) -> List[int]:
        seen = []
        res = []
        n = len(nums)
        k = 0 

        for i in nums :
            if i > 0 :
                seen.append(i)
                k = 0
            elif i < 0 :
                k += 1

                if k > len(seen) :
                    res.append(-1)
                else :
                    res.append(seen[-k])
        
        return res