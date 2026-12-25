class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        nums.sort(reverse = True)
        n1 = nums[0]
        n2 = nums[1]
        n3 = nums[-1]
        return n1 + n2 - n3