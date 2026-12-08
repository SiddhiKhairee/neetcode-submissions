# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # have two pointers fast and slow all are currently at head
        fast, slow = head, head

        while fast and fast.next:
            # update the pointers
            fast = fast.next.next
            slow = slow.next

            # check if ever pointing to same listnode
            if fast == slow:
                return True
        return False