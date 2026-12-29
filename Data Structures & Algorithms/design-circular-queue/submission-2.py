class Node:
    def __init__(self, val=0):
        self.val = val
        self.prev = None
        self.next = None

class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.size = 0
        self.dummy_head = Node()
        self.dummy_tail = Node()
        self.dummy_head.next = self.dummy_tail
        self.dummy_tail.next = self.dummy_head
        self.tail = self.dummy_head 
        

    def enQueue(self, value: int) -> bool:
        if self.size == self.capacity:
            return False
        new_node = Node(value)
        new_node.next = self.dummy_tail
        self.tail.next = new_node
        self.tail = new_node       # bookmark moves to the new last node
        self.size += 1
        return True
        

    def deQueue(self) -> bool:
        if self.size == 0:
            return False
        if self.size == 1:
            self.dummy_head.next = self.dummy_tail
            self.tail = self.dummy_head 
            self.size -= 1
            return True
        
        self.dummy_head.next = self.dummy_head.next.next
        self.size -= 1
        return True

        

    def Front(self) -> int:
        if self.size == 0:
            return -1
        else:
            front_node = self.dummy_head.next
            return front_node.val
        

    def Rear(self) -> int:
        if self.size == 0:
            return -1
        last_node = self.tail
        return last_node.val
       
        
                

    def isEmpty(self) -> bool:
        if self.size == 0:
            return True
        return False
        

    def isFull(self) -> bool:
        if self.size == self.capacity:
            return True
        return False
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()

# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()