class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        hash_map1 = Counter(word1)
        hash_map2 = Counter(word2)

        for i in word1 + word2 :
            if abs(hash_map1[i] - hash_map2[i]) > 3 :
                return False
        
        else :
            return True