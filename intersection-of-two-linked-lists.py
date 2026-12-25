# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def getIntersectionNode(self, headA, headB):
        """
        :type head1, head1: ListNode
        :rtype: ListNode
        """
        if not headA or not headB :
            return None
        tempa = headA
        tempb = headB

        while tempa != tempb :
            tempa = headB if tempa is None else tempa.next
            tempb = headA if tempb is None else tempb.next
        
        return tempa