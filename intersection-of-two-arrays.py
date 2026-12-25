class Solution(object):
    def intersection(self, nums1, nums2):
        n1=set(nums1)
        n2=set()
        for i in nums2:
            if i in n1:
                n2.add(i)
        return(list(n2))
        