class Solution(object):
    def combinationSum3(self, k, n):
        """
        :type k: int
        :type n: int
        :rtype: List[List[int]]
        """
        index = 1
        res = []
        subset = []
        total = 0
        def solve ( index , total , subset , k , n ) :
            if total == n and len(subset) == k :
                res.append(subset[:])
                return 
                
            if len(subset) > k or total > n :
                return
            if index > 9 :
                return
            
            subset.append(index)
            summ = total + index
            solve( index + 1, summ , subset , k , n )
            subset.pop()
            summ = total
            solve( index + 1, summ , subset , k , n )
        solve ( index , total , subset , k , n )
        return res