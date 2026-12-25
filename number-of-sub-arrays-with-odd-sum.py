class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        # count = 0
        # for i in range(len(arr)) :
        #     s = 0
        #     for j in range(i , len(arr)) :
        #         s += arr[j]
        #         if s % 2 == 1 :
        #             count += 1
            
        # return count % (10 ** 9 + 7)

        # We know what even - odd = odd and odd - even = odd so .....
        c = 0
        p_sum = 0
        even = 1         # as default sum 0 hai and 0 ek even number hai
        odd = 0
        for i in arr :
            p_sum += i
            if p_sum % 2 == 1 :     # agr odd hai mtlb previous even add hoga 
                c += even
                odd += 1        # odd count badh jayega as sum odd hua hai
            else :
                c += odd        # else odd add hoga previous wala 
                even += 1       # even count badhega
        
        return c % (10 ** 9 + 7)