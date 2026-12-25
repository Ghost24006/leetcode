class Solution:
    def circularGameLosers(self, n: int, k: int) -> List[int]:
        hash_set = set()
        res = []

        cur_player = 0
        level = 1

        while cur_player not in hash_set :
            hash_set.add(cur_player)

            cur_player = (cur_player + level * k) % n

            level += 1
        

        for i in range(n) :

            if i not in hash_set :
                res.append(i + 1)
        
        return res