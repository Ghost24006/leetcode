class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        rtype = ""
        strs.sort()
        f_str = strs[0]
        l_str = strs[-1]
        t = len(max(strs))
        for i in range(len(f_str)):
            if f_str[i] != l_str[i]:
                break
            rtype+=f_str[i]
        return rtype