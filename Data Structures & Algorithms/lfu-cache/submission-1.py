class ListNode:
    def __init__(self, key=0, val=0, next=None, prev=None):
        self.key = key
        self.val = val
        self.freq = 1
        self.next = next
        self.prev = prev

class LinkedList:

    def __init__(self):
        # initialize with a dummy head and a dummy tail, connect them to each other
        self.dh = ListNode(0, 0, next = None, prev=None)
        self.dt = ListNode(0, 0, next=None, prev=self.dh)
        self.dh.next = self.dt

        # initialize the size as 0
        self.size = 0

    def length(self):
        # return the length of the linked list
        return self.size

    def insert_right(self, node):
        # insert a given node to the right of the linked list aka before dt
        last_node = self.dt.prev
        last_node.next = node
        node.prev = last_node
        node.next = self.dt
        self.dt.prev = node
        # increase the size of the linked list by 1
        self.size +=1

    def remove_node(self, node):
        # remove a given node and return it
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node

        # reduce the size of the linked list by 1
        self.size -= 1

    def remove_left(self):
        if self.length() == 0:
            return None
        # remove the left_most node and return it
        leftmost_node = self.dh.next
        self.remove_node(leftmost_node)
        return leftmost_node


    


class LFUCache:

    def __init__(self, capacity: int):

        # initialize the capacity
        self.capacity = capacity

        # make 2 hashmaps
        self.nodeMap = {} # will map the key -> node
        self.listMap = defaultdict(LinkedList) # will map the frequency to the nodes which have that freq in a LL

        # keep a track of lowest frequency so far
        self.lowest_freq = 0
        
    def update(self, key):

        # using the key, get the key_node from nodeMap
        key_node = self.nodeMap[key]
        # get the current frequency of this key_node
        curr_freq = key_node.freq
        # remove the key_node from its current freq bucket in listMap
        self.listMap[curr_freq].remove_node(key_node)
        # update the freq value of the node
        self.nodeMap[key].freq += 1
        # now this node is added back again into listMap, but now at the right corresponding to new frequency
        self.listMap[curr_freq+1].insert_right(self.nodeMap[key])

        # there is a chance that the lowest freq may change so we update it in case
        if curr_freq == self.lowest_freq and self.listMap[self.lowest_freq].length() == 0:
            # update lf to +1
            self.lowest_freq += 1
        

    def get(self, key: int) -> int:

        if key in self.nodeMap:
            # we have to update the freq of this key_node
            # we have to remove the key_node from its old freq bucket ll
            # and insert it to the right of the new frequency bucket ll
            # see if the lowest_freq has changed
            self.update(key)
            return self.nodeMap[key].val
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:

        # check if the key exists
        if key in self.nodeMap:

            # simply update the value of this key
            self.nodeMap[key].val = value

            # since we worked with this key, we need to change its freq and update its position in the ListMap
            # we may also need to change the lowest frequency
            self.update(key)

        else:
            # the key does not exist
            # check if the capacity is full
            if len(self.nodeMap) == self.capacity:
                # we have to delete the LRU node corresponding to the lowest_freq
                popped_node = self.listMap[self.lowest_freq].remove_left()
                # delete this popped_node from the nodeMap
                del self.nodeMap[popped_node.key]

            # we need to add a new_node corresponding to new key and value
            self.nodeMap[key] = ListNode(key, value)
            # in ListMap corresponding to freq 1 we add a new listnode into the LL
            self.listMap[1].insert_right(self.nodeMap[key])
            # ensure that lowest_freq is set to 1
            self.lowest_freq = 1


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)