class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        # hash_map = {}
        # for i in s :
        #     hash_map[i] = hash_map.get(i , 0) + 1
        
        # for i in t :
        #     if i not in hash_map or hash_map[i] <= 0 :
        #         return i
        #     else :
        #         hash_map[i] -= 1
        
        return chr(sum(ord(c) for c in t) - sum(ord(c) for c in s))