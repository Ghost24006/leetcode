class Solution(object):
    def maximumUnits(self, boxTypes, truckSize):
        """
        :type boxTypes: List[List[int]]
        :type truckSize: int
        :rtype: int
        """
        # Step 1: Sort the boxes by units per box in descending order
        # to maximize the units carrying thats why we sorted in descending ordere
        boxTypes.sort(key = lambda x : x[1] , reverse = True)
        
        i = 0
        cap = 0
        b = 0
        
        # Step 2: Iterate through all available box types
        while i < len(boxTypes):
            b += boxTypes[i][0]
            if b <= truckSize:
                cap += boxTypes[i][0] * boxTypes[i][1]
            else:
                cap += (truckSize - (b - boxTypes[i][0])) * boxTypes[i][1]
                break
            i += 1
            
        return cap
