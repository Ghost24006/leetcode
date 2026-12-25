class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        n = len(nums)
        freq_map = {}

        for i in range(n) :
            rem = target - nums[i]
            if rem in freq_map :
                return [i , freq_map[rem]]
            freq_map[nums[i]] = i
        