class Solution(object):
    def arrayRankTransform(self, arr):
        """
        :type arr: List[int]
        :rtype: List[int]
        """
        hash_map = {}
        j = 1
        
       
        sorted_arr = sorted(arr)
        
        for i in sorted_arr:
            if i not in hash_map:
                hash_map[i] = j
                j += 1
                
        res = []
        for i in range(len(arr)):
            res.append(hash_map[arr[i]])
        
        return res
