class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        subset = []
        visited = set()

        def solve( subset , visited ) :
            if len(subset) == len(nums) :
                res.append(subset[:])
                return

            for i in range(len(nums)) :
                if i in visited :
                    continue
                subset.append(nums[i])
                visited.add(i)

                solve( subset , visited )

                subset.pop()
                visited.remove(i)

            return res

        solve( subset , visited )
        return res