# from collections import Counter
class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        # original_dig = Counter(digits)
        # tot = 0

        # for i in range(100 , 999 , 2) :
        #     hd = i // 100
        #     ten = (i // 10) % 10
        #     one = i % 10

        #     curr_dig = Counter([hd , ten , one])

        #     valid = True
        #     for u , v in curr_dig.items() :
        #         if original_dig[u] < v :
        #             valid = False
        #             break
            
        #     if valid :
        #         tot += 1
        
        # return tot

        # saare 0-9 store kiya count ke liye
        digit = [0] * 10
        tot = 0

        for i in digits :
            digit[i] += 1
        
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
                tot += 1
            
            # jate hue wapis badha denge tkai next time wo fir count ho ske
            digit[hd] += 1
            digit[ten] += 1
            digit[one] += 1
        
        return tot