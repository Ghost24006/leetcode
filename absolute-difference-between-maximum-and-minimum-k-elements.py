class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        l_sum = sum(nums[:k])
        r_sum = sum(nums[-k:])
        return abs(l_sum - r_sum)