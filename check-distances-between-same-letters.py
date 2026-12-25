class Solution:
    def checkDistances(self, s: str, distance: list[int]) -> bool:
        n = len(s)
        hash_map = {}
        for i , j in enumerate(s) :
            if j not in hash_map :
                hash_map[j] = i
            else :
                if i - hash_map[j] - 1 != distance[ord(j) - ord("a")] :
                    return False
            
        
        return True