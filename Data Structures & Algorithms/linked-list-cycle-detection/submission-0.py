# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        # Step 1: we define 2 pointers fast and slow, initialized at the head
        fast = slow = head
        # fast -> moves by 2
        # slow -> moves by 1

        # Step 2: iterate through the list, fast can reach the end faster than the slow
        # so our condition must be like while fast is not null and fast.next is not null
        
        while fast and fast.next:

            # Step 3: update fast by 2
            fast = fast.next.next

            # Step 4: update slow by 1
            slow = slow.next

            # Step 5: if at any point fast and slow point at the same node, it means there is a cycle
            if fast == slow:
                return True
        
        return False
        