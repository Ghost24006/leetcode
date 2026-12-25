class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj_pair = {}
        in_deg = {}
        out_deg = {}

        for u , v in pairs :
            if u not in adj_pair :
                adj_pair[u] = []
            adj_pair[u].append(v)

            out_deg[u] = out_deg.get( u , 0 ) + 1
            in_deg[v] = in_deg.get( v , 0 ) + 1
        
        strt = pairs[0][0]
        for i in out_deg :
            if out_deg[i] - in_deg.get( i , 0) == 1 :
                strt = i
                break
        
        stk = [strt]
        way = []
        while stk :
            cur = stk[-1]
            if cur in adj_pair and adj_pair[cur] :
                stk.append(adj_pair[cur].pop())
            else :
                way.append(stk.pop())

        way.reverse()
        res = []
        for i in range(len(way) - 1) :
            res.append([way[i] , way[i + 1]])
        return res