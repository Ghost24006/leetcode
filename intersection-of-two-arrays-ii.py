from collections import Counter
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        c = Counter(nums1)
        res = []
        for i in nums2 :
            if c[i] > 0 :
                res.append(i)
                c[i] -= 1
        
        return res