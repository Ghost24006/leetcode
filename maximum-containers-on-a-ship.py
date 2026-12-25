class Solution:
    def maxContainers(self, n: int, w: int, maxWeight: int) -> int:
        # Brute Force : O(min(n^2 , weight))
        # if n ** 2 * w <= maxWeight :
        #     return n ** 2
        # i = 1
        # c = 0
        # while i * w <= maxWeight :
        #     c += 1
        #     i += 1
        
        # return c

        return min(n * n , maxWeight // w)