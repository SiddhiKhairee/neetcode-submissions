class ListNode:
    def __init__(self, key=0, val=0, next=None, prev=None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev



class LRUCache:

    def __init__(self, capacity: int):
        # initialize the capacity
        self.capacity = capacity
        # initialize the hsmp which will store key and the listnode
        self.hsmp = {}
        # initialize the dummy head and dummy tail and connect them to each other
        self.dh = ListNode(0,0, next=None, prev=None)
        self.dt = ListNode(0,0, next=None, prev=self.dh)
        self.dh.next = self.dt
        
        
        
    def remove_node(self, node:ListNode) -> None:
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
        

    def insert_right(self, node:ListNode) -> None:
        last_node = self.dt.prev
        last_node.next = node
        node.prev = last_node
        node.next = self.dt
        self.dt.prev = node
        


    def get(self, key: int) -> int:

        if key in self.hsmp:
            # remove the key_node from the linked list
            self.remove_node(self.hsmp[key])

            # insert the key_node to the right
            self.insert_right(self.hsmp[key])

            return self.hsmp[key].val
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:

        # Check if node in hsmp, if yes just update value
        if key in self.hsmp:
            # change the value in the hsmp first
            self.hsmp[key].val = value

            # remove the key_node from the linked list
            self.remove_node(self.hsmp[key])

            # insert the key_node to the right
            self.insert_right(self.hsmp[key])

        else:
            # Check if hsmp full
            if len(self.hsmp) == self.capacity:
                # remove the node just after dummy_head
                lru_node = self.dh.next
                self.remove_node(lru_node)
                # remove the same node from the hsmp
                del self.hsmp[lru_node.key]

            # make the new node
            new_node = ListNode(key, value)
            # add it to the hsmp
            self.hsmp[key] = new_node
            # insert it into the linkedlist
            self.insert_right(new_node)



        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)