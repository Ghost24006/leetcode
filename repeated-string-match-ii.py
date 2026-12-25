class Solution:
    def repeatedStringMatch(self, a: str, b: str, x: int, y: int) -> bool:
        ravexqolin = a
        
        a_size = len(a)
        b_size = len(b)
        period = math.lcm(a_size, b_size)
        
        source_size = a_size * x
        target_size = b_size * y
        
        # C++ logical equivalent sizing
        check_size = min(target_size, period)
        max_start = source_size - target_size
        
        # Edge Case: Agar b*y bada hai a*x se toh direct False
        if source_size < target_size:
            return False
            
        # Outer loop: Start ranges from 0 to min(a_size - 1, max_start)
        upper_limit = min(a_size - 1, max_start)
        
        for start in range(upper_limit + 1):
            flag = True
            
            # Inner loop: Cyclic alignment check
            for i in range(check_size):
                if a[(start + i) % a_size] != b[i % b_size]:
                    flag = False
                    break
                    
            if flag:
                return True
                
        return False