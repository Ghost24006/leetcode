class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        a_b = math.lcm(a, b)
        b_c = math.lcm(b, c)
        a_c = math.lcm(a, c)
        a_b_c = math.lcm(a, b, c)
        
        def count_ugly(x):
            return (x // a) + (x // b) + (x // c) - (x // a_b) - (x // b_c) - (x // a_c) + (x // a_b_c)
        
        l = 1
        r = 2 * 10**9 
        
        while l < r:
            mid = (l + r) // 2
            if count_ugly(mid) >= n:
                r = mid      
            else:
                l = mid + 1  
                
        return l  