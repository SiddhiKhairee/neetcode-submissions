# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:

        # Step 1: Find the middle of the linked list
        fast = head.next
        slow = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # Step 2: Divide the lists into two parts 1st half and second half

        curr = slow.next # store the slow.next value in a temporary variable
        slow.next = None # broke the first list

        # Step 3: curr is the start of second list, we reverse it
        prev = None
        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        # Step 4: we check palindromes
        first, second = head, prev
        while second:
            if first.val != second.val:
                return False

            first = first.next
            second = second.next

        return True














        