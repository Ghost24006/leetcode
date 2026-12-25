class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        next_ele = {}
        stk = []
        ans = []

        for i in range(len(nums2)-1 , -1 , -1) :
            while stk and stk[-1] <= nums2[i] :
                stk.pop()
            if stk :
                next_ele[nums2[i]] = stk[-1]
            else :
                next_ele[nums2[i]] = -1
            stk.append(nums2[i])
        # Next greater element mil gya hash map andr now we'll put that into the answer.

        for i in nums1 :
            ans.append(next_ele[i])
        return ans