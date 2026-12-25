class Solution(object):
    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """

        index = 0
        total = target
        subset = []
        res = []
        candidates.sort()

        def backtrack_solution( index , total , subset ) :
            if total == 0 :
                res.append(subset[:])
                return
            if total < 0 :
                return
            if index >= len(candidates) :
                return
            for i in range( index , len(candidates) ) :
                if i > index and candidates[i] == candidates[i-1] :
                    continue
                subset.append(candidates[i])
                summ = total - candidates[i]
                backtrack_solution( i + 1 , summ , subset)
                subset.pop()

        backtrack_solution( index , total , subset )
        return res