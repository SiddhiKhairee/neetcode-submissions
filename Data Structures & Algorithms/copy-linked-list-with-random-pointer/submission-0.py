
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':

        # Step 1: we create a hsmp which will point the original nodes to their deepcopies
        # Step 2: we may also have a random pointer which points to null, so we add a None:None in hsmp
        hsmp = {None:None}
        curr = head
        while curr:
            hsmp[curr] = Node(curr.val)
            curr = curr.next

        # Step 3: we now basically link these copied nodes
        # For this we iterate down the actual linked list
        # for every node, we use hsmp to retrive its copy
        # then we set copy.next and copy.random by using curr.next and curr.random value from the hsmp
        # this way we set our pointers but also ensure that none of the copies pointers are pointing to any original nodes

        curr = head
        while curr:

            copy_of_curr_node = hsmp[curr]
            copy_of_curr_node.next = hsmp[curr.next]
            copy_of_curr_node.random = hsmp[curr.random]
            curr = curr.next

        # this ensures that all our pointers are set, and every copied node will only point at other copied nodes

        # Step 4: return the copy of the head node by retrieving its value from the hsmp
        return hsmp[head]
        
        
        