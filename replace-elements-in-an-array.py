class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hash_map = {}
        for i , j in enumerate(nums) :
            hash_map[j] = i
        
        for old , new in operations :
            ind = hash_map[old]
            nums[ind] = new

            hash_map[new] = ind
        return nums