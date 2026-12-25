class Solution:
    def checkPrimeFrequency(self, nums: list[int]) -> bool:
        for num in nums:
           
            count = 0
            for x in nums:
                if x == num:
                    count += 1
            
        
            if count > 1:
                is_prime = True
                for i in range(2, count):
                    if count % i == 0:
                        is_prime = False
                        break
                
                if is_prime:
                    return True
                    
        return False
