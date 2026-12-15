# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        if left == right:
            return head

        # Step 1: create a dummy node and make it point to head
        dummy_node = ListNode(next=head)

        # Step 2: get the node which is just before left position
        leftPrev = dummy_node
        curr = head
        for _ in range(left-1):
            leftPrev = curr
            curr = curr.next

        # Step 3: reverse the nodes from left to right
        prev = None

        for _ in range(right-left+1):
            temp = curr.next
            curr.next = prev
            prev, curr = curr, temp

        leftPrev.next.next = curr
        leftPrev.next = prev

        return dummy_node.next

        




        