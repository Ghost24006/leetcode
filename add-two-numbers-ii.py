# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverse(self , head) :
        temp = head
        prev = None
        while temp :
            front = temp.next
            temp.next = prev
            prev = temp
            temp = front

        return prev

    def addTwoNumbers(self, l1, l2):
        """
        :type l1: Optional[ListNode]
        :type l2: Optional[ListNode]
        :rtype: Optional[ListNode]
        """

        temp_rev1 = self.reverse(l1)
        temp_rev2 = self.reverse(l2)

        t = ListNode(0)
        curr = t
        c = 0

        while temp_rev1 or temp_rev2 or c > 0 :
            val1 = temp_rev1.val if temp_rev1 else 0
            val2 = temp_rev2.val if temp_rev2 else 0

            val = val1 + val2 + c
            c = val // 10
            digit_to_add = val % 10

            curr.next = ListNode(digit_to_add)
            curr = curr.next

            if temp_rev1 :
                temp_rev1 = temp_rev1.next
            
            if temp_rev2 :
                temp_rev2 = temp_rev2.next

        final_head = self.reverse(t.next)

        return final_head