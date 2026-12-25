class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        if len(ransomNote) > len(magazine) :
            return False
        hash_map = {}
        for i in magazine :
            if i not in hash_map :
                hash_map[i] = 1
            else :
                hash_map[i] += 1
        res = True

        for i in ransomNote :
            if i not in hash_map or hash_map[i] <= 0 :
                res = False
                break
            else :
                hash_map[i] -= 1
        
        return res