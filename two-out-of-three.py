class Solution:
    def twoOutOfThree(self, nums1: list[int], nums2: list[int], nums3: list[int]) -> list[int]:
        n1 = set(nums1)
        n2 = set(nums2)
        n3 = set(nums3)

        return list((n1&n2)|(n1&n3)|(n2&n3))