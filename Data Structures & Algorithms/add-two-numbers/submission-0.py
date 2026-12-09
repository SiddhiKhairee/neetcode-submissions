# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        # Step 1: Create a dummy_node for the output list
        dummy_node = ListNode()
        curr = dummy_node

        # Step 2: iterate while l1 has nodes or l2 has or carry is non-zero
        carry = 0
        while l1 or l2 or carry > 0:

            # Step 3: take the value from l1 and l2
            if l1:
                val1 = l1.val
            else:
                val1 = 0

            if l2:
                val2 = l2.val
            else:
                val2 = 0

            # step 3: add val 1 and val 2 and the carry
            sum_of_node = val1 + val2 + carry
            # Step 4: update the carry and also the last digit of the sum will be the value of the node
            carry = sum_of_node // 10
            digit = sum_of_node % 10

            #Step 5: curr.next will be this new node, and its value will be the digit
            curr.next = ListNode(digit)


            # Step 6: update curr for futhur iteration
            curr = curr.next
            if l1: 
                l1 = l1.next
            else:
                l1 = None
            if l2: 
                l2 = l2.next
            else:
                l2 = None


        return dummy_node.next
        