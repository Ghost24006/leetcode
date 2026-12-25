class Solution(object):
    def makeGood(self, s):
        """
        :type s: str
        :rtype: str
        """
        if len(s) == 1 :
            return s
        st = []

        for i in range(len(s)) :
            if st and (s[i].lower() == st[-1].lower() and ord(s[i]) != ord(st[-1])):
                st.pop()
            else :
                st.append(s[i])
        return "".join(st)