class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        if len(pattern) != len(s.split()) :
            return False

        hash_map = {}
        s = s.split()
        n = len(pattern)
        for i in range(n) :
            if pattern[i] in hash_map : 
                if hash_map[pattern[i]] != s[i] :
                    return False
            else :
                if s[i] in hash_map.values() :
                    return False    
                hash_map[pattern[i]] = s[i]
        return True