# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:

        if left == right:
            return head

        # Step 1: Create a dummy_node
        dummy_head = ListNode(val=0, next=head)

        # Step 2: Assign curr to head, iterate it until it reaches the node prior to left
        
        curr = head
        prev_left = dummy_head
        for _ in range(left-1):
            prev_left = curr
            curr = curr.next

        
        
        # Step 4: From left pointer we will reverse right-left+1 number pf nodes
        prev = None
        for _ in range(right-left+1):
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        # Prev is at the head of the reversed side
        # left_pointer is at the node just after right

        # Step 5: Take the original left_pointer node and make it point to the newly assigned left_pointer
        prev_left.next.next = curr
        # Step 6: the prev node aka th head of reversed side will be prev_left.next
        prev_left.next = prev

        return dummy_head.next





        