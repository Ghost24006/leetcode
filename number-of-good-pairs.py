class Solution(object):
    def numIdenticalPairs(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        hash_map = {}
        c = 0
        for i in nums :
            if i in hash_map :
                hash_map[i] += 1
            else :
                hash_map[i] = 1
        
        for i in hash_map.values() :
            if i > 1 :
                c += (i*(i-1)//2)
        return c