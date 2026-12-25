class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        s_odd = s.count("1")
        s_even = s.count("0")

        return "1" * (s_odd - 1) + "0" * (s_even) + "1"