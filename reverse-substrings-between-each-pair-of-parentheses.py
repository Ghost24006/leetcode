class Solution(object):
    def reverseParentheses(self, s):
        """
        :type s: str
        :rtype: str
        """
        n = len(s)
        stk = []
        # Warm hole method implementation
        
        # 1. 'warm_hole' array banaya jo matching brackets ke indexes ko aapas mein jodega
        warm_hole = [0] * n

        # Loop chala kar saare '(' aur ')' ke pairs ko dhoondenge
        for i in range(n) :
            # NOTE: Hum 's[i]' check karenge kyunki 'i' ek index number hai
            if s[i] == "(" :
                # Opening bracket ka index number stack mein daal do
                stk.append(i)
                
            elif s[i] == ")" :
                # Closing bracket milte hi, uske matching '(' ka index stack se nikal lo
                j = stk.pop()

                # Dono brackets ko aapas mein link kar do (Birectional teleportation setup)
                warm_hole[i] = j
                warm_hole[j] = i

        # 2. String ko traverse karke final answer build karna
        res = []
        curr = 0   # Starting index
        dir = 1    # dir = 1 matlab aage jana (Right), dir = -1 matlab peeche jana (Left)

        # Jab tak hum string ke boundaries ke andar hain, tab tak loop chalega
        while curr < n and curr >= 0 :
            if s[curr] == "(" or s[curr] == ")" :
                # JADU: Bracket milte hi matching bracket wale index par jump (teleport) kar jao!
                curr = warm_hole[curr]
                # Aur chalne ki direction ko badal do (1 se -1, ya -1 se 1)
                dir = -dir

            else :
                # Agar normal alphabet hai, toh result list mein append kar do
                res.append(s[curr])
                
            # Direction ke mutabik ek step aage ya peeche badho
            curr += dir

        # Saare characters ko ek sath jod kar string return kar do
        return "".join(res)
