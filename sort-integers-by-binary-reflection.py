class Solution:
    def sortByReflection(self, nums: list[int]) -> list[int]:

        # arr = []
        # for i in nums :
        #     bin_str = bin(i)[2:]
        #     rev = bin_str[::-1]
        #     n = int(rev , 2)

        #     arr.append((n , i))
        # arr.sort()
        # res = []
        # for u , v in arr :
        #     res.append(v)
        
        # return res
        def help(n):
            b = bin(n)[2:]
            return int(b[::-1], 2)
        return sorted(nums, key=lambda n: (help(n), n))