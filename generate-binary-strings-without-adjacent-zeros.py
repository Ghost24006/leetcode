class Solution(object):

    def solve(self , index , flag , nums , res) :
        if index >= len(nums) :
            res.append("".join(nums))
            return

        if flag == True :
            nums[index] = "0"
            self.solve(index + 1 , False , nums ,res)
        nums[index] = "1"
        self.solve(index + 1 , True , nums ,res)


    def validStrings(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        nums = ["1"] * n
        res = []
        index = 0
        flag = True 
        self.solve(index , flag , nums , res)
        
        return res
        