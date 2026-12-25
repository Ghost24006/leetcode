class Solution(object):
    def findLucky(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        hash_map = {}
        maxi = -1
        for i in arr :
            if i not in hash_map :
                hash_map[i] = 1
            else :
                hash_map[i] += 1
        
        for u , v in hash_map.items() :
            if u == v :
                maxi = max(maxi , u)
        return maxi