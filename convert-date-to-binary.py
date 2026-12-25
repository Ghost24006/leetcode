class Solution:
    def convertDateToBinary(self, date: str) -> str:
        res = []
        temp = date.split("-")
        for i in temp :
            res.append(bin(int(i))[2:])
        
        return "-".join(res)