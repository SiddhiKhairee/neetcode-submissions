# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        # Step 1: we create a dummy node and place it before head
        dummy_node = ListNode()
        dummy_node.next = head

        # Step 2: Make 2 pointers fast and slow
        fast = head
        slow = dummy_node

        # Step 3: move fast by n-steps
        while n!=0:
            fast = fast.next
            n -= 1

        # Step 4: Now that fast is n-steps ahead, we move fast and slow both until fast is at a null pointer
        while fast:
            slow = slow.next
            fast = fast.next

        # Step 5: slow.next must be removed
        slow.next = slow.next.next

        # Step 6: return head
        return dummy_node.next


        