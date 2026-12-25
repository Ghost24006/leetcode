class Solution(object):
    def frequencySort(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        hash_map = {}

        for i in nums :
            hash_map[i] = hash_map.get(i , 0) + 1
        
        s_sorted = sorted(hash_map.items() , key = lambda i : (i[1], -i[0]))
        res = []
        for i , j in s_sorted :
            res.extend([i] * j)
        
        return res