# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        temp = head
        c = 0
        while temp is not None :
            c += 1
            temp = temp.next

        temp = head
        if c == n :
            temp = temp.next
            return  temp
        else :
            for _ in range(c-n-1) :
                temp = temp.next
            if temp.next is not None :
                temp.next = temp.next.next
            else :
                temp.next = None
            return head
