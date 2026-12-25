class Solution(object):
    def hasGroupsSizeX(self, deck):
        """
        :type deck: List[int]
        :rtype: bool
        """
        if len(deck) == 1 :
            return False
        hash_map = {}
        for i in deck :
            hash_map[i] = hash_map.get(i , 0) + 1

        
        c = hash_map.values()
        overall = 0
        for i in c :
            a = overall
            b = i
            while b > 0 :
                a , b = b , a % b
            overall = a
        return overall >= 2