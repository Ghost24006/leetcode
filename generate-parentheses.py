class Solution(object):

    def generate( self , index , total , bracket , res ) :
        if index >= len(bracket) :
            if total == 0 :
                res.append("".join(bracket))
            return
        if total > len(bracket) // 2 :
            return
        if total < 0 :
            return

        bracket[index] = "("
        summ = total + 1
        self.generate(index + 1 , summ , bracket , res)
        bracket[index] = ")"
        summ = total - 1
        self.generate(index + 1 , summ , bracket , res)
    
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res = []
        index = 0
        total = 0
        bracket = [""] * 2 * n
        self.generate(index , total , bracket , res)
        return res