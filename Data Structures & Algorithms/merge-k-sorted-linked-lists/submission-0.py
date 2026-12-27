# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

#Step 1: create a nodeWrapper class to help push into the heap
class NodeWrapper:
    def __init__(self, node):
        self.node = node
    
    # make a dunder function called __lt__ will help compare the values of 2 nodewrapper objects
    def __lt__(self, other):

        return self.node.val < other.node.val

from heapq import heappop, heappush
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        if len(lists) == 0:
            return None
        min_heap = []
        # Step 3: Create a dummy node
        dh = ListNode(0)

        curr = dh

        # Step 4: iterate thru all the lists
        for ll in lists:
            if ll is not None:
                # push the node into the heap, by wrapping it in nodewrapper class
                heappush(min_heap, NodeWrapper(ll))

        # the while is out of the for loop beacause we first insert all the heads before moving forward
        #  Step 5: while heap is non empty, we pop out of the heap
        while min_heap:

            popped_node = heappop(min_heap)
            # this popped_node is a NodeWrapper class object
            curr.next = popped_node.node
            # move curr forward
            curr = curr.next


            # if the popped_node 's next is not none, push that in the heap
            if popped_node.node.next:
                heappush(min_heap, NodeWrapper(popped_node.node.next))

        return dh.next       