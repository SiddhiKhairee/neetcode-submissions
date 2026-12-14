# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:


        # Step 1: create a dummy_node, make a pointer called tail at the dummy node
        dummy_node = ListNode()
        tail = dummy_node

        # Step 2: we check if both lists have non-null, if they are then we compare their values
        # whichever is the smallest we append it to the tail

        while list1 and list2:

            # compare
            if list1.val < list2.val:
                tail.next = list1
                list1 = list1.next
            
            # if list1 val is eq to list2 val or list2 val is greater

            else:
                tail.next = list2
                list2 = list2.next

            # we have to move tail ahead
            tail = tail.next


        # Step 3: if one of the list is empty we simply take the other list and append as it is to the tail
        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2

        # Step 4: we return dummy_node.next
        return dummy_node.next









        