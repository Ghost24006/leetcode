class Solution(object):
    def isIsomorphic(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t) :
            return False
        hash_map = {}
        hash_set = set()
        n = len(s)
        for i in range(n) :
            if s[i] not in hash_map and t[i] not in hash_set :
                hash_map[s[i]] = t[i]
                hash_set.add(t[i])
            elif s[i] in hash_map and hash_map[s[i]] != t[i] :
                return False
            elif s[i] not in hash_map and t[i] in hash_set :
                return False
        return True