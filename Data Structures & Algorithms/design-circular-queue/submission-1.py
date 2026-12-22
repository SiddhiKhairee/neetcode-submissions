# Create a class Listnode
class ListNode:
    def __init__(self, val=0, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

class MyCircularQueue:

    # we have to initialize the queue, so set the size as the int k
    # then create dummy_head and dummy_tail, both connected to each other
    def __init__(self, k: int):
        self.space = k
        self.dummy_head = ListNode(val=0, next=None, prev=None)
        self.dummy_tail = ListNode(val=0, next=None, prev=self.dummy_head)
        self.dummy_head.next = self.dummy_tail

        
        
    # We first check if the list is full, if it is then we cannot enqueue anymore and we return false
    def enQueue(self, value: int) -> bool:

        if self.isFull():
            return False # queue is full, cannot enqueue anything else
        else:

            # create a node, always must be at the end
            # so for the new node we already assign the next and prev pointers 
            # pointers going out of new node
            new_node = ListNode(val = value, next=self.dummy_tail, prev=self.dummy_tail.prev)
            # pointers pointing in to the new node
            # to insert the new node properly, we take the node before dummy_tail and make sure its next points to new_node
            self.dummy_tail.prev.next = new_node

            # we need to also ensure that the dummy_tail.prev is properly pointing to new_node
            self.dummy_tail.prev = new_node

            # reduce the list space by 1, return true
            self.space -= 1
            return True
        
    # First check if list is empty, if it is return false
    def deQueue(self) -> bool:
        if self.isEmpty() == True:
            return False
        else:

            # we check the node just after the dummy_head, cause we wanna remove that
            self.dummy_head.next = self.dummy_head.next.next
            self.dummy_head.next.prev = self.dummy_head
            # increase space
            self.space += 1
            return True

        

    # check if queue is empty, return -1
    def Front(self) -> int:
        if self.isEmpty() == True:
            return -1
        else:
            # return the value of dummy_head.next
            return self.dummy_head.next.val
        
    # check if queue is empty, return -1
    def Rear(self) -> int:
        if self.isEmpty() == True:
            return -1
        else:
            # look for the node prev to dummy_tail and return its value
            return self.dummy_tail.prev.val

        

    # we have made dummy_head and tail. if they are still connected to each other means empty queue
    def isEmpty(self) -> bool:
        if self.dummy_head.next == self.dummy_tail:
            return True
        else:
            return False
        

    # Assume we already have a list and nodes in it and we have the size of the list
    # everytime we add or remove a node, we modify the space of the list
    # if this space is 0, we return true or we return false
    def isFull(self) -> bool:
        if self.space == 0:
            return True # the list is full
        else:
            return False
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()