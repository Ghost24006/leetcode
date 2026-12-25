class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        hash_set = set(nums)
        avg = sum(nums) // len(nums)

        i = max(1 , avg + 1)
        while i in hash_set :
            i += 1
        
        return i
