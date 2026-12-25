class Solution:
    def countNonDecreasingSubarrays(self, nums: list[int], k: int) -> int:
        ans = 0
        cost = 0
        d = deque()
        j = len(nums) - 1
        
        for i in range(len(nums) - 1, -1, -1):
            num = nums[i]
            while d and nums[d[-1]] < num:
                l = d.pop()
                r = d[-1] if d else j + 1
                cost += (r - l) * (num - nums[l])
            d.append(i)
            
            while cost > k:
                cost -= nums[d[0]] - nums[j]
                if d[0] == j:
                    d.popleft()
                j -= 1
                
            ans += j - i + 1
            
        return ans
