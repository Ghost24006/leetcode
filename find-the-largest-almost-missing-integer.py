class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        if k == len(nums) :
            return max(nums)
        
        hash_map = Counter(nums)
        if k == 1 :
            ans = -1
            for u , v in hash_map.items() :
                if v == 1 :
                    ans = max(ans , u)
            return ans
        

        ans = -1
        if hash_map[nums[0]] == 1 :
            ans = max(ans , nums[0])
        if hash_map[nums[-1]] == 1 :
            ans = max(ans , nums[-1])
        

        return ans