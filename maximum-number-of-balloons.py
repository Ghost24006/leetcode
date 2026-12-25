class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        # hash_map = {}
        # for i in text :
        #     hash_map[i] = hash_map.get(i , 0) + 1

        # hash_map1 = {"b" : 1 , "a" : 1 , "l" : 2 , "o" : 2 , "n" : 1}
        
        # res = float("inf")
        # for i in hash_map1 :
        #     if i not in hash_map :
        #         return 0
            
        #     tot = hash_map[i] // hash_map1[i]

        #     res = min(res , tot)
        
        # return res
        return min(text.count('b'), text.count('a'), text.count('l') // 2, text.count('o') // 2, text.count('n'))