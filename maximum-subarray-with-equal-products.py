class Solution:
    def maxLength(self, nums: List[int]) -> int:
        # Brute force O(n^2)
        max_len = 0
        for i in range(len(nums)) :
            prod = 1
            cur_gcd = 0
            cur_lcm = 1
            for j in range(i , len(nums)) :
                prod *= nums[j]
                if prod > 2520 * 10 :
                    break
                cur_gcd = math.gcd(cur_gcd , nums[j])
                cur_lcm = math.lcm(cur_lcm , nums[j])

                if prod == cur_gcd * cur_lcm :
                    max_len = max(max_len , j - i + 1)
            
        return max_len

