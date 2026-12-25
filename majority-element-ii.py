class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        hash_map = {}
        for i in nums :
            if i not in hash_map :
                hash_map[i] = 1
            else :
                hash_map[i] += 1
        # sorted_hash = dict(sorted(hash_map.items() , key = lambda x : x[1] , reverse = True))
        res = []
        maxi = len(nums) // 3
        for u , v in hash_map.items() :
            if v > maxi :
                res.append(u)
        return res