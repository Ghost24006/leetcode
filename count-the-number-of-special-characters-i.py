class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        hash_set = set(word)
        # tot = 0

        # for i in hash_set :
        #     if i.islower() and i.upper() in hash_set :
        #         tot += 1
        
        # return tot
        return sum(1 for i in hash_set if i.islower() and i.upper() in hash_set)