class Solution:
    def similarPairs(self, words: list[str]) -> int:
        n = len(words)
        hash_map = {}

        c = 0
        for i in words :
            unique = "".join(sorted(set(i)))

            if unique in hash_map :
                c += hash_map[unique]
                hash_map[unique] += 1
            
            else :
                hash_map[unique] = 1
        
        return c