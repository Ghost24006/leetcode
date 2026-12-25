class MinStack(object):

    def __init__(self):
        self.stk = []

    def push(self, value):
        """
        :type value: int
        :rtype: None
        """
        if len(self.stk) == 0 :
            self.stk.append([value , value])
        else :
            mini = min( self.stk[-1][1] , value )
            self.stk.append([value , mini])

    def pop(self):
        """
        :rtype: None
        """
        if len(self.stk) == 0 :
            return -1
        popp = self.stk.pop()
        return popp[0]

    def top(self):
        """
        :rtype: int
        """
        if len(self.stk) == 0 :
            return -1
        return self.stk[-1][0]

    def getMin(self):
        """
        :rtype: int
        """
        if len(self.stk) == 0 :
            return 0
        return self.stk[-1][1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()