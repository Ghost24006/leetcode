class Solution(object):
    def targetIndices(self, nums, target):
        less_than_target = 0
        target_count = 0
        
        for num in nums:
            if num < target:
                less_than_target += 1
            elif num == target:
                target_count += 1

        return [i for i in range(less_than_target, less_than_target + target_count)]
