# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # Step 1: use a dummy node for the edge case
        dummy_node = ListNode(0, head)

        # Step 2: make 2 pointers fast and slow fast must be at head, slow must be at dummy_node aka the node prev to head
        fast = head
        slow = dummy_node

        # Step 3: move fast by n-nodes
        for i in range(n):
            fast = fast.next

        # Step 4: now move both the pointers until fast reaches none
        while fast:
            slow = slow.next
            fast = fast.next

        # step 5: slow is now at n-1 th element from the end
        slow.next = slow.next.next

        return dummy_node.next
        