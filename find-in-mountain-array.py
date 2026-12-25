# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray(object):
#    def get(self, index):
#        """
#        :type index: int
#        :rtype int
#        """
#
#    def length(self):
#        """
#        :rtype int
#        """

class Solution(object):
    def findInMountainArray(self, target, mountainArr):
        l = mountainArr.length()
        
        # ----------- STEP 1: FIND PEAK -----------
        # pehle check krenge ki konsa peak hai taki uske hi left ya right me dhund ske
        low, high = 0, l - 1
        while low < high:
            mid = (low + high) // 2
            if mountainArr.get(mid) < mountainArr.get(mid + 1):
                low = mid + 1
            else:
                high = mid
        peak = low
        
        # ----------- STEP 2: SEARCH LEFT (ASCENDING) -----------
        # pehle dekhkenge agr left me mila to theek warna ri8 me jayenge
        low, high = 0, peak
        while low <= high:
            mid = (low + high) // 2
            val = mountainArr.get(mid)
            if val == target:
                return mid
            elif val < target:
                low = mid + 1
            else:
                high = mid - 1
                
        # ----------- STEP 3: SEARCH RIGHT (DESCENDING) -----------
        # slope se utarte time ri8 me search krnege
        low, high = peak + 1, l - 1
        while low <= high:
            mid = (low + high) // 2
            val = mountainArr.get(mid)
            if val == target:
                return mid
            elif val > target:
                low = mid + 1
            else:
                high = mid - 1
                
        # Agar kahin nahi mila
        return -1
