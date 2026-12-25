class Solution:
    def isPalindromic(self, s: str) -> bool:
        basic = "".join(format(ord(char), '08b')for char in s)
        return basic == basic[::-1]