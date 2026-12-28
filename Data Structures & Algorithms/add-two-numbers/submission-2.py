# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        
        carry = 0

        dh = ListNode(val=0)
        curr = dh

        while l1 or l2 or carry != 0:

            if l1 is not None:
                v1 = l1.val
            else:
                v1 = 0
            if l2 is not None:
                v2 = l2.val
            else:
                v2 = 0

            sum = v1 + v2 + carry
            last_digit = sum % 10
            carry = sum // 10
            curr.next = ListNode(val = last_digit)
            curr = curr.next
            if l1:
                l1 = l1.next
            else:
                l1 = None
            if l2:
                l2 = l2.next
            else:
                l2 = None


        return dh.next


            
        