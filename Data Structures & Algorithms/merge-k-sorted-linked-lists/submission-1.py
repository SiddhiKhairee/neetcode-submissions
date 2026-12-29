# Definition for singly-linked list.
from heapq import heappop, heappush
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class NodeWrapper:
    def __init__(self, node):
        self.node = node

    def __lt__(self, other):
        return self.node.val < other.node.val

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:

        # create a minheap
        min_heap = []
        # create a dummy node
        dh = ListNode(0)
        curr = dh

        for listy in lists:
            if listy:
                heappush(min_heap, NodeWrapper(listy))

        while min_heap:
            popped_node = heappop(min_heap)
            curr.next = popped_node.node
            curr = curr.next

            if popped_node.node.next:
                heappush(min_heap, NodeWrapper(popped_node.node.next))

        return dh.next




        