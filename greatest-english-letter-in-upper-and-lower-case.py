class Solution:
    def greatestLetter(self, s: str) -> str:
        hash_set = set(s)
        for i in range(90 , 64 , -1) :
            if chr(i) in hash_set and chr(i).lower() in hash_set :
                return chr(i)
        
        else :
            return ""