class Solution:
    def countElements(self, nums: list[int]) -> int:
        mn, mx = min(nums), max(nums)
        # Agar saare elements same hain (e.g. [3,3,3]), toh min==max hoga aur answer 0 aana chahiye
        return max(0, len(nums) - nums.count(mn) - nums.count(mx)) if mn != mx else 0
