# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        # Step 1: for an edge case, make a dummy node, make it the tail
        dummy_node = ListNode()
        tail = dummy_node

        # Step 2: Now we iterate through both the lists while comparing
        while list1 and list2:

            # Step 3: check if list1 is smaller than list 2
            if list1.val < list2.val:
                # we append the smaller one to the tail
                tail.next = list1
                # update the list1 for travesing
                list1 = list1.next

            # Step 4: if list1==list2 or list1>list2, we simply append the list2 value to tail
            else:
                tail.next = list2
                # update the list2 for traversing
                list2 = list2.next

            # Step 5: update the tail pointer
            tail = tail.next

        # Step 6: Consider the case where one list is empty but the other one is non empty
        # we simply append the non empty list as is to the tail
        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2

        # Step 7: return the dummy_node.next cause that is our output lists starting node
        return dummy_node.next
























        