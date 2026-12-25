class Solution(object):
    def readBinaryWatch(self, turnedOn):
        """
        :type turnedOn: int
        :rtype: List[str]
        """
        rtype=[]
        for i in range(12):
            for j in range(60):
                if bin(i).count('1')+bin(j).count('1')==turnedOn:
                    rtype.append("{}:{:02d}".format(i, j))
        return rtype