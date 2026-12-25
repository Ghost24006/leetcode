class Solution(object):
    def addStrings(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        result = []
        carry = 0
                
        i = len(num1) - 1
        j = len(num2) - 1
        
        # Jab tak kisi bhi ek string me digits bache hain, YA phir aakhri ka koi carry bacha hai
        while i >= 0 or j >= 0 or carry > 0:
            
            n1 = int(num1[i]) if i >= 0 else 0
            n2 = int(num2[j]) if j >= 0 else 0
            
            total_sum = n1 + n2 + carry
            
            # Naya carry nikalo (jaise 13 // 10 = 1 carry bachega)
            carry = total_sum // 10
            
            # Jo digit niche likhni hai use result me daalo (jaise 13 % 10 = 3)
            result.append(str(total_sum % 10))
            
            i -= 1
            j -= 1
            
        return "".join(result[::-1])
