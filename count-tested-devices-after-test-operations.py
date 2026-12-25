class Solution:
    def countTestedDevices(self, batteryPercentages: List[int]) -> int:
        # tested = 0

        # for i in range(len(batteryPercentages)) :
        #     if batteryPercentages[i] > 0 :
        #         tested += 1
        #         for j in range(i + 1 , len(batteryPercentages )) :
        #             batteryPercentages[j] -= 1
        #         if batteryPercentages[i] == 0 :
        #             continue
            
        
        # return tested
        c = 0

        for i in batteryPercentages :
            # ye kab true hoga jb c times battery test ho chuke honge na tbhi ye true hoga warna nahi to yaha minus krne ki need nahi hai
            if i > c :
                c += 1
        
        return c