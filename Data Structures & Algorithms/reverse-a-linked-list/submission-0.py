# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        curr = head
        prev = None

        while curr:

            # 1. Save the next node
            temp = curr.next

            # 2. Reverse the connection
            curr.next = prev

            # 3. Update the previous pointer
            prev = curr

            # 4. Move to the next unprocessed node
            curr = temp

        return prev
        