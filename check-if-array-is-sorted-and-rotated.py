class Solution(object):
    def check(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        c = 0
        n = len(nums)
        for i in range(len(nums)) :
            if nums[i] > nums[(i+1)%n] :
                c += 1
        return c <= 1   # Check krega agr c 1 se jyada h to False dega mtlb ek se jyada elements uske ri8 wale se bde h mtlb ye sorted rotated array nhi h