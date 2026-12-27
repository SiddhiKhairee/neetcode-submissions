# Step 1: Make a class ListNode
class ListNode:
    def __init__(self, key=0, val=0, next=None, prev=None):
        self.key = key
        self.val = val
        self.freq = 1
        self.next = next
        self.prev = prev


# Step 2: Make a class called Linked List which will hold all the helper funcions related to Linked Lists
class LinkedList:

    # initialize dummy_head, dummy_tail and size=0
    def __init__(self):
        self.dh = ListNode(0,0,next=None,prev=None)
        self.dt = ListNode(0,0,next=None,prev=self.dh)
        self.dh.next = self.dt
        self.size = 0

    # returns the length of the linked list
    def length(self):
        return self.size

    # add a node to the end of the list
    def pushRight(self, node):
        prev_node = self.dt.prev
        prev_node.next = node
        node.prev = prev_node
        node.next = self.dt
        self.dt.prev = node
        self.size += 1

    # remove the given node
    def pop(self, node):
        prev_node = node.prev
        next_node = node.next
        prev_node.next = next_node
        next_node.prev = prev_node
        node.next, node.prev = None, None
        self.size -= 1

    # remove a node from the left
    def popLeft(self):
        # edge case if size is 0
        if self.length() == 0:
            return None
        else:
            popped_node = self.dh.next
            self.pop(popped_node) # use the defined pop function
            return popped_node



class LFUCache:

    def __init__(self, capacity: int):

        # initialize with capacity and lowest freq
        self.capacity = capacity
        self.lf = 0

        # Map 2 hashmaps: nodeMap, listMap
        self.nodeMap = defaultdict(ListNode) # map key -> Node
        self.listMap = defaultdict(LinkedList) # map freq -> LL

        
    # Helper Function
    def counter(self, key):

        # will take a key
        # Step 1: Get the key_node from nodeMap, get the frequency value
        key_node = self.nodeMap[key]
        curr_freq = key_node.freq

        # Step 2: for that frequency value, use listMap to find the LL the key_node belongs to
        # use the pop function in this LL and pop the keynode
        self.listMap[curr_freq].pop(key_node)
        # Step 3: see if lf changes
        if curr_freq == self.lf and self.listMap[curr_freq].length() == 0:
            self.lf = curr_freq + 1
        #Step 4: in the node, make changes to freq value
        self.nodeMap[key].freq += 1
        # Step 5: push the node to the LL corresponding to new freq
        self.listMap[curr_freq+1].pushRight(self.nodeMap[key])


        

    def get(self, key: int) -> int:
        if key in self.nodeMap:
            self.counter(key)
            return self.nodeMap[key].val

        else:
            return -1


    def put(self, key: int, value: int) -> None:

        if self.capacity == 0:
            return None

        if key in self.nodeMap:
            self.counter(key)
            self.nodeMap[key].val = value

        else:
            if len(self.nodeMap) == self.capacity:
                # we gotta remove a node
                popped_node = self.listMap[self.lf].popLeft()
                del self.nodeMap[popped_node.key]

                # we add the new node
                self.nodeMap[key] = ListNode(key, value)
                self.listMap[1].pushRight(self.nodeMap[key])
                self.lf = 1


            else:
                self.nodeMap[key] = ListNode(key, value)
                self.listMap[1].pushRight(self.nodeMap[key])
                self.lf = 1




        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)