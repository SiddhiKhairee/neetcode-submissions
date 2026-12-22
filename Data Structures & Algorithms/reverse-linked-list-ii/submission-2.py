# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:

        # Step 1: Create a dummy node pointing at head
        dummy_node = ListNode(next = head)


        # Step 2: Find the left node and the node previous to it
        curr = dummy_node
        lp = head
        for _ in range(left-1):
            curr = lp
            lp = lp.next


        

        # curr = node before left
        # lp = node at left

        # Step 3: from lp we reverse the next r-l+1 number of nodes
        n = right-left+1
        prev = None

        for i in range(n):
            temp = lp.next 
            lp.next = prev
            prev = lp
            lp = temp

        # the lp is pointing at next node of right, prev is at the right node

        # Step 4: Restore connections
        #curr.next is our og left, our og left must point at current lp
        curr.next.next = lp

        # our og right is currently prev, take curr.next and make it point to og right aka prev
        curr.next = prev

        return dummy_node.next
        