"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        # Step 1: create a hsmp of node and its copy
        hsmp = {None:None}

        curr = head
        while curr:
            hsmp[curr] = Node(x=curr.val)
            curr = curr.next

        # Step 2: iterate through the linked list, for each node we retrive its copy from hsmp
        curr = head
        while curr:

            # step 3: retrieve the copy of the curr node
            copy = hsmp[curr]

            # step 4: for this copy, we will set the value of the next and random pointer
            copy.next = hsmp[curr.next]
            copy.random = hsmp[curr.random]

            # Step 5: keep on moving current forward
            curr = curr.next

        # Step 6: return hsmp[head]
        return hsmp[head]
        