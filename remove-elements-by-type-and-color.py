class Solution:
    def canRemoveAll(self, types: list[int], colors: list[int], groupSize: list[int]) -> bool:
        stk = []
        for t , c in zip(types , colors) :
            req_size = groupSize[t]
            if stk and stk[-1][0] == t and stk[-1][1] == c :
                stk[-1][2] += 1
            else :
                stk.append([t,c,1])

            if stk[-1][2] == req_size :
                stk.pop()

        if len(stk) == 0 :
            return True
        return False