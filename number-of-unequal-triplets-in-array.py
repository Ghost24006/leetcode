class Solution:
    def unequalTriplets(self, nums: list[int]) -> int:
        # nums.sort()
        # hash_set = set()
        # tot = 0

        # for i in range(len(nums)) :
        #     for j in range(i+1 , len(nums)) :
        #         for k in range(j+1 , len(nums)) :
        #             if nums[i] != nums[j] != nums[k] and (i , j , k) not in hash_set :
        #                 hash_set.add((i,j,k))
        #                 tot += 1
            
        # return tot

        c = Counter(nums)
        l = 0
        r = len(nums)
        t = 0

        for u , v in c.items() :
            r -= v

            t += l * v * r

            l += v

        return t