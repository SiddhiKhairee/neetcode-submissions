# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # Step 1: Find the middle of the list aka the node at which the first half would end
        fast, slow = head.next, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # slow now is pointing at the end of first-half of list
        # store the slow.next in a temporary pointer
        curr = slow.next

        # Step 2: Make sure the first half of the list is cut off from the second half
        slow.next = None

        # Step 3: curr is the start of the second hald of the list, we use this to reverse the list
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp
        # prev is the head of the list 2

        # Step 4: Merge list 1 and list 2
        list1, list2 = head, prev

        while list2: # list2 will is shorter than list 1
            t1 = list1.next
            t2 = list2.next
            list1.next = list2
            list2.next = t1
            list1, list2  = t1, t2

        # Step 5: return nothing because in place modification