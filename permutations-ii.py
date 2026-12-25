class Solution(object):
    def permuteUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        subset = []
        visited = set()
        nums.sort() # pehle sort kr denge taki agr duplicates ho to fir pas pas me hi rahe

        def solve( subset , visited ) :
            if len(subset) == len(nums) :
                res.append(subset[:])
                return

            for i in range(len(nums)) :
                if i in visited :
                    continue

                if i > 0 and nums[i] == nums[i-1] and i-1 not in visited :
                    continue
                subset.append(nums[i])
                visited.add(i)

                solve( subset , visited )

                subset.pop()
                visited.remove(i)

            return res

        solve( subset , visited )
        return res