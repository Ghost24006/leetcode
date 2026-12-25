class Solution(object):
    def sumOfUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hash_map = {}
        s = 0
        for i in range(len(nums)) :
            if nums[i] in hash_map :
                hash_map[nums[i]] += 1
            else :
                hash_map[nums[i]] = 1
        for i in hash_map :
            if hash_map[i] == 1 :
                s += i
        return s