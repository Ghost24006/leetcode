class Solution(object):
    def longestSubarray(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        if not nums or k < 0 :
            return 0

        max_val = max(nums)

        spf = list(range(max_val+1))
        for i in range(2 , int(max_val**0.5)+1) :
            if spf[i] == i :
                for j in range(i*i , max_val+1 ,i ) :
                    if spf[j] == j :
                        spf[j] = i

        def get_pr(n) :
            fac = set()
            while n > 1 :
                fac.add(spf[n])
                n //= spf[n]
            return fac
        n = [get_pr(x) for x in nums]

        pr = {}
        max_len = 0
        left = 0

        for right in range(len(nums)) :
            for p in n[right] :
                pr[p] = pr.get(p , 0) + 1

            while len(pr) > k :
                for p in n[left] :
                    pr[p] -= 1
                    if pr[p] == 0:
                        del pr[p]

                left += 1

            max_len = max(max_len , right - left + 1)

        return max_len