# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        # Step 1: we create fast and slow  pointers
        fast = head.next
        slow = head

        # Step 3: get the middle of the list
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # Step 4: now slow is actually the middle element assign slow.next to curr, which will be the start of the second half of the list

        curr = slow.next 

        # Step 5: terminate the first half of the list by making it point to None
        slow.next = None

        # Step 6: since curr is the start of our second half list, we use it and reverse the second half
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        # Step 7: now that our list is reversed we have prev as the head of our second reversed list
        # we simply take prev and head and merge these two lists

        list1, list2 = head, prev

        while list2: # we do this because list2 is shorter than list

            temp1 = list1.next
            temp2 = list2.next

            list1.next = list2
            list2.next = temp1

            # update pointers
            list1, list2 = temp1, temp2
        