class Solution(object):

    def countPrimes(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n <= 2:
            return 0
        
        # 1. Sirf odd numbers ke liye array banayein (taaki array ka size aadha ho jaye)
        # Isse memory aur loops dono 50% kam ho jayenge!
        is_prime = [True] * n
        is_prime[0] = is_prime[1] = False
        
        # 2. 2 ke saare multiples (even numbers) ko pehle hi False kar do (except 2)
        # Yeh ek single fast step hai
        is_prime[4::2] = [False] * len(is_prime[4::2])
        
        # 3. Ab sirf odd numbers ke liye check chalao (p += 2 karke)
        p = 3
        while p * p < n:
            if is_prime[p]:
                # p*p se lekar n tak, har 2*p element ko False karo (kyunki odd + odd = even hota hai, hume sirf odd multiples kaatne hain)
                is_prime[p*p : n : 2*p] = [False] * len(is_prime[p*p : n : 2*p])
            p += 2  # Sirf odd numbers check karo (3, 5, 7...)
            
        return sum(is_prime)