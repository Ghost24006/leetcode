class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        res = []
        subset = []
        index = 0
        total = 0

        def solve( index , total , subset ) :
            if total == target :
                res.append(subset[:])
                return
            if total > target :
                return
            if index >= len(candidates) :
                return
            subset.append(candidates[index])
            summ = total + candidates[index]

            solve( index , summ , subset )
            
            subset.pop()
            summ = total 
            
            solve( index + 1 , summ , subset )

        solve( index , total , subset)

        return res