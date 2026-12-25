class Solution(object):
    def addBinary(self, a, b):
        """
        :type a: str
        :type b: str
        :rtype: str
        """
        rtype = ""
        s = ""
        c = "0"

        i = len(a) - 1
        j = len(b) - 1

        while i >= 0 or j >= 0:
            bit_a = a[i] if i >= 0 else "0"
            bit_b = b[j] if j >= 0 else "0"

            total = int(bit_a) + int(bit_b) + int(c)

            if total == 0:
                s += "0"
                c = "0"
            elif total == 1:
                s += "1"
                c = "0"
            elif total == 2:
                s += "0"
                c = "1"
            else:
                s += "1"
                c = "1"

            i -= 1
            j -= 1

        # if carry remains
        if c == "1":
            s += "1"

        rtype = s[::-1]
        return rtype