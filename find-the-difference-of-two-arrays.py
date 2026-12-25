class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        # if not nums1 or not nums2 :
        #     return []
        l1 = set(nums1)
        l2 = set(nums2)
        # sub1 = []
        # sub2 = []
        # for i in l1 :
        #     if i not in l2 :
        #         sub1.append(i)
        # for j in l2 :
        #     if j not in l1 :
        #         sub2.append(j)
        
        # return [sub1 , sub2]
        return [list(l1 - l2) , list(l2 - l1)]