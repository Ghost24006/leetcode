class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # hash_map = {}
        # for i in bulbs :
        #     hash_map[i] = hash_map.get(i , 0) + 1
        
        # res = []
        # for u , v in hash_map.items() :
        #     if v % 2 != 0 :
        #         res.append(u)
        
        # res.sort()
        # return res
        res = set()

        for i in bulbs :
            if i in res :
                res.remove(i)
            else :
                res.add(i)
        
        return sorted(list(res))