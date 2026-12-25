class Solution(object):
    def isSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        st = 0
        et = 0

        def find(st , et ) :
            if st == len(s) :
                return True
            if et >= len(t) :
                return False

            if s[st] == t[et] :
                return find(st+1 , et+1)
            else :
                return find(st,et+1)

        return find(st,et)   