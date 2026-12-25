class Solution(object):
    def uniqueOccurrences(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        hash_map = dict.fromkeys(arr , 0)

        for i in arr :
            hash_map[i] += 1
        key = hash_map.values()
        hash_set = set(key)
        
        return len(key) == len(hash_set)