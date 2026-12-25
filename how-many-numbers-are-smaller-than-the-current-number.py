class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        temp = nums[:]
        temp.sort()
        hash_map= {}
        res = []
        j = 0

        for i in temp :
            if i not in hash_map :
                hash_map[i] = j
            j += 1
        for i in nums :
            res.append(hash_map[i])

        return res