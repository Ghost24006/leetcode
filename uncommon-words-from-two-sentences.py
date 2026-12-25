class Solution(object):
    def uncommonFromSentences(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: List[str]
        """
        res = []
        l = s1.split() + s2.split()
        hash_map = {}
        for i in l :
            if i not in hash_map :
                hash_map[i] = 1
            else :
                hash_map[i] += 1
        
        for u , v in hash_map.items() :
            if v == 1 :
                res.append(u)

        return res