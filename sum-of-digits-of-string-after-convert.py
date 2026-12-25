class Solution:
    def getLucky(self, s: str, k: int) -> int:
        c_s = 0
        for char in s:
            num = ord(char) - ord('a') + 1
            while num > 0:
                c_s += num % 10
                num //= 10
        for _ in range(k - 1):
            next = 0
            while c_s > 0:
                next += c_s % 10
                c_s //= 10
            c_s = next
            
        return c_s
