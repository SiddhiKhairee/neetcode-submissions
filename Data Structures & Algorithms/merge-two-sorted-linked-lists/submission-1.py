# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Step 1: for the edge case make the dummy_node
        dummy_node = ListNode()
        tail = dummy_node

        # Step 2: while both the list ppointers are not none
        while list1 and list2:

            # Step3: compare and add it to the tail
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next

            else: 
                tail.next = list2
                list2 = list2.next
            # step 4: update the tail pointer
            tail = tail.next

        # Step 5: if any one of the list is non empty we si,ply append it to the tail
        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2

        
        # Step 7: return dummy_node.next
        return dummy_node.next