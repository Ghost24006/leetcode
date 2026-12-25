class Solution:
    def residuePrefixes(self, s: str) -> int:
        c = 0
        hash_set = set()
        
        for idx, ch in enumerate(s):
            hash_set.add(ch)
            if len(hash_set) >= 3:
                break
                
            if len(hash_set) == (idx + 1) % 3:
                c += 1
                
        return c
