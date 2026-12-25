class Solution:
    def capitalizeTitle(self, title: str) -> str:
        res = []
        for i in title.split(" ") :
            if len(i) == 1 or len(i) == 2:
                res.append(i.lower())
            else :
                res.append(i[0].upper()+i[1:].lower())
            
        return " ".join(res)