class Solution(object):
    def findTheDistanceValue(self, arr1, arr2, d):
        """
        :type arr1: List[int]
        :type arr2: List[int]
        :type d: int
        :rtype: int
        """
        res=0
        arr2.sort()
        for i in arr1:
            l,r=0,len(arr2)-1
            valid=True
            while l<=r:
                mid=(l+r)//2
                if abs(arr2[mid]-i) <= d:
                    valid=False
                    break
                elif arr2[mid] < i:
                    l=mid+1
                else:
                    r=mid-1
            if valid:
                res+=1
        return res