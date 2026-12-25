class Solution(object):
    def divide(self, dividend, divisor):
        """
        :type dividend: int
        :type divisor: int
        :rtype: int
        """
        mini = -2 ** 31
        maxi = 2 ** 31 - 1
        if dividend > maxi :
            return maxi
        elif dividend < mini :
            return mini
        else :
            if dividend == mini and divisor == -1 :
                return maxi
            c = 0
            div = abs(dividend)
            di = abs(divisor)
            i = 31
            while i >= 0 :
                max_diff = di << i
                if max_diff <= div :
                    div = div - max_diff
                    c += 1 << i     # Quotent ke liye 1 << i krte hai
                i -= 1
            
            return -c if ((dividend < 0) != (divisor < 0)) else c