class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        hash_map = {}
        for i in nums :
            hash_map[i] = hash_map.get(i , 0) + 1
        tot = 0
        maxi = float("-inf")
        for i in hash_map.values() :
            if i > maxi :
                maxi = i
        for i in hash_map.values() :
            if i >= maxi :
                tot += i
        
        return tot