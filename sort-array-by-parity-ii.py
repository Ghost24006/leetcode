class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        # even = []
        # odd = []
        # res = []
        # for i in nums :
        #     if i % 2 == 0 :
        #         even.append(i)
        #     else :
        #         odd.append(i)
        # j = 0
        # k = 0
        # for i in range(len(nums)) :
        #     if i % 2 == 0 :
        #         res.append(even[j])
        #         j += 1
        #     else :
        #         res.append(odd[k])
        #         k += 1
        
        # return res
        i = 0
        j = 1
        n = len(nums)

        while i < n and j < n :
            if nums[i] % 2 == 0 :
                i += 2
            elif nums[j] % 2 != 0 :
                j += 2
            
            else :
                nums[i] , nums[j] = nums[j] , nums[i]
                i += 2
                j += 2
            
        return nums