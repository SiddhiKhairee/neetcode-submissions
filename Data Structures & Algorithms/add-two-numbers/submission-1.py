# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        # Step 1: create a dummy_node, set tail as dummy_node. to this tail we will be appending the sum
        dummy_node = ListNode()
        tail = dummy_node

        # Step 2: while either of the lists are non-empty or the carry is non-zero we continue 
        while l1 or l2 or carry > 0: 

            #Step 4: Set the values we wanna add
            val1 = l1.val if l1 is not None else 0
            val2 = l2.val if l2 is not None else 0

            # Step 4: Calcluate the total
            total = val1 + val2 + carry

            # Step 5: Calculate the new_node value and the carry
            carry = total // 10
            new_node_val = total % 10

            # Step 6: tail.next will be this new listnode with value new_node_val
            tail.next = ListNode(val=new_node_val)

            # Step 7: update the tail
            tail = tail.next

            # Step 8: update pointers
            if l1:
                l1 = l1.next
            else:
                l1 = None
            if l2: 
                l2 =l2.next
            else:
                l2 = None

        # Step 9: return dummy_node.next
        return dummy_node.next

        