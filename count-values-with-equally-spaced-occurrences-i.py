class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        hash_map = {}

        for i , j in enumerate(nums) :
            if j not in hash_map :
                hash_map[j] = [i]
            else :
                hash_map[j].append(i)
        c = 0
        for i in hash_map :
            if len(hash_map[i]) == 3 :
                if hash_map[i][1] - hash_map[i][0] == hash_map[i][2] - hash_map[i][1] :
                    c += 1

        return c