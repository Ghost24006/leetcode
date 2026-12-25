class Solution:
    def findGCD(self, nums: list[int]) -> int:
        # maxi = nums[0]
        # mini = nums[0]
        # for i in nums :
        #     maxi = max(maxi , i)
        #     mini = min(mini , i)
        
        # return math.gcd(maxi , mini)
        return math.gcd(max(nums) , min(nums))