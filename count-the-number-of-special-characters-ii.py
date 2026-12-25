class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        # hash_map = {}
        # tot = 0
        # visited = set()
        # for i , j in enumerate(word) :
        #     if j.isupper() :
        #         if j.lower() in hash_map :
        #             if hash_map[j.lower()] < i and j.lower() not in visited :
        #                 tot += 1
        #                 visited.add(j.lower())
        #     else :
        #         if j.upper() in hash_map :
        #             if j in visited :
        #                 tot -= 1
        #                 visited.remove(j.lower())
        #             hash_map[j] = float("inf")
        #             continue
            
        #     if hash_map.get(j) != float("inf") :
        #         hash_map[j] = i

        
        # return tot
        letter = [0] * 26

        for i in word :
            if i.islower() :
                ind = ord(i) - ord("a")
                if letter[ind] == 0 or letter[ind] == 1 :
                    letter[ind] = 1
                elif letter[ind] == 2 :
                    letter[ind] = -1
            
            else :
                ind = ord(i.lower()) - ord("a")
                if letter[ind] == 1 :
                    letter[ind] = 2
                elif letter[ind] == 0 :
                    letter[ind] = -1
            

        return sum(1 for i in letter if i == 2)