class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        res = []
        index = 0
        subset = []
        hash_map = {"2" : "abc" , "3" : "def" , "4" : "ghi" , "5" : "jkl" , "6" : "mno" , "7" : "pqrs" , "8" : "tuv" , "9" : "wxyz"}

        def solve ( index , subset ) :
            if index >= len(digits) :
                res.append("".join(subset))
                return
            curr_digit = digits[index]
            curr_letter = hash_map[curr_digit]

            for i in curr_letter :
                subset.append(i)
                solve( index + 1 , subset )
                subset.pop()

            
        solve ( index , subset )
        return res