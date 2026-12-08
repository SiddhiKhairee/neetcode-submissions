# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # Step 1: make a curr and prev pointer, curr is at head
        curr = head
        prev = None 

        # Step 2: Iterate through the linked list
        while curr:

            # Step 3: store the current's next node into a temperary variable
            temp = curr.next

            # step 4: update curr.next to now point to prev node
            curr.next = prev

            # step 5: update the prev to current node for continuing the iteration
            prev = curr

            # Step 6: finally update the curr node to the original curr.next stored in temp
            curr = temp

        # Step 7: prev is the new head of the Linked list
        return prev    
        