class Solution(object):
    def areOccurrencesEqual(self, s):
        """
        :type s: str
        :rtype: bool
        """
        hash_map = {}

        for i in s :
            if i in hash_map :
                hash_map[i] += 1
            else :
                hash_map[i] = 1

        val = list(hash_map.values())
        for i in range(1 , len(val)) :
            if val[i] != val[i-1] :
                return False
        
        return True