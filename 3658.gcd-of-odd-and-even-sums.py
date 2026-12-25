#
# @lc app=leetcode id=3658 lang=python3
#
# [3658] GCD of Odd and Even Sums
#

# @lc code=start
class Solution:

    def gcdOfOddEvenSums(self, n: int) -> int:
        # Step 1: Calculate the sums
        sum_odd = n * n
        sum_even = n * (n + 1)

        # Step 2: Find GCD using the Euclidean algorithm
        while sum_even:
            sum_odd, sum_even = sum_even, sum_odd % sum_even

        return sum_odd

# @lc code=end

