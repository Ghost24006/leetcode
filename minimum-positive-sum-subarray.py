class Solution(object):
    def minimumSumSubarray(self, nums, l, r):
        """
        :type nums: List[int]
        :type l: int
        :type r: int
        :rtype: int
        """
        res = float("inf")

        for i in range(len(nums)) :
            c_res = 0

            for j in range(i , len(nums)) :
                length = j - i + 1
                c_res += nums[j]

                if length >= l and length <= r and c_res > 0 :
                    res = min(res , c_res)

                if length > r :
                    break
        return res if res != float("inf") else -1