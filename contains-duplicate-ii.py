class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """

        hash_set = set()

        i = 0
        while i < len(nums) :
            if nums[i] in hash_set :
                return True

            hash_set.add(nums[i])
            
            if len(hash_set) > k :
                hash_set.remove(nums[i-k])
            
            i += 1
            
        return False

