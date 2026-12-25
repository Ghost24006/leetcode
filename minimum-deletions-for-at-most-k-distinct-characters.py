class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hash_map = {}
        for i in s :
            hash_map[i] = hash_map.get(i , 0) + 1
        res = sorted(hash_map.values())
        if len(res) <= k :
            return 0
        
        return sum(res[:-k])