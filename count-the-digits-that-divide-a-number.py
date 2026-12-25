class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        count = 0
        for digit_str in str(num):
            digit = int(digit_str)
            if num % digit == 0:
                count += 1
        return count