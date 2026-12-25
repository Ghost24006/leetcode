import math

class Solution(object):
    def numSquarefulPerms(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        self.count = 0
        visited = [False] * len(nums)
        
        def is_perfect_square(n):
            s = int(math.sqrt(n))
            return s * s == n

        def backtrack(path):
            if len(path) == len(nums):
                self.count += 1
                return
            
            for i in range(len(nums)):
                if visited[i]:
                    continue
                
                if i > 0 and nums[i] == nums[i-1] and not visited[i-1]:
                    continue
                
                if path and not is_perfect_square(path[-1] + nums[i]):
                    continue
                
                visited[i] = True
                path.append(nums[i])
                
                backtrack(path)
                
                path.pop()
                visited[i] = False

        backtrack([])
        return self.count
