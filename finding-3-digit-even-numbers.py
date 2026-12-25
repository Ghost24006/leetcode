class Solution:
    def findEvenNumbers(self, digits: list[int]) -> list[int]:
        digit = [0] * 10
        tot = 0
       
        for i in digits :
            digit[i] += 1
            res = []
        # har ek digit ko todke usko check krenge array digit me
        for i in range(100 , 1000 , 2) :
            hd = i // 100
            ten = (i // 10) % 10
            one = i % 10

            # agr kuch bi -ve hua mtlb wo digit me nahi tha pehle se mtlb wo contibute nai krega
            digit[hd] -= 1
            digit[ten] -= 1
            digit[one] -= 1

            # bas yahi krenge
            if digit[hd] >= 0 and digit[ten] >= 0 and digit[one] >= 0 :
                res.append(i)
            
            # jate hue wapis badha denge tkai next time wo fir count ho ske
            digit[hd] += 1
            digit[ten] += 1
            digit[one] += 1
        
        return res