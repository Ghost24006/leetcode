class Solution(object):
    def rearrangeCharacters(self, s, target):
        """
        :type s: str
        :type target: str
        :rtype: int
        """
        hash_map = {}
        hash_map1 = {}
        for i in s :
            hash_map[i] = hash_map.get(i , 0) + 1

        for i in target :
            hash_map1[i] = hash_map1.get(i , 0) + 1
        
        tot = float("inf")
        for i in hash_map1 :
            if i not in hash_map :
                return 0
            
            res = hash_map[i] // hash_map1[i]

            if res < tot :
                tot = res
        
        return tot