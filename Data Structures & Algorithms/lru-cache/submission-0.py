# Step 1: make a listNode class
class ListNode:
    def __init__(self, key=0, val=0, next=None, prev=None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev

class LRUCache:

    def __init__(self, capacity: int):

        # Step 2: First store the capacity into a variable
        self.space_left = capacity

        # Step 3: Create a hashmap which will map key to the node
        self.hsmp = {}

        # Step 4: Create a dummy_head and dummy_tail as LL nodes and connect them
        self.dh = ListNode(key=0, val=0, next=None, prev=None)
        self.dt = ListNode(key=0, val=0, next=None, prev=self.dh)
        self.dh.next = self.dt

    # Helper function
    def remove_node(self, node) -> None:

        # Given a node, we will remove it
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

    # Helper function
    def insert_node(self, node) -> None:

        # Given a node, we insert it before dt
        prev_dt = self.dt.prev
        prev_dt.next = node
        node.prev = prev_dt
        self.dt.prev = node
        node.next = self.dt

           

    def get(self, key: int) -> int:

        # Step 5: Look into hashmap and see if the key exists, the value in hsmp is the node
        if key in self.hsmp:

            key_node = self.hsmp[key]
            # Remove this node from the current postion
            self.remove_node(key_node)
            # Insert the node to the end of the List
            self.insert_node(key_node)
            # return the value of the key node 
            return key_node.val
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:

        # Step 6: Check if key exists in hsmp
        if key in self.hsmp:

            
            # remove the node from LL
            self.remove_node(self.hsmp[key])
            # update the key_node value in hsmp
            self.hsmp[key] = ListNode(key, value)
            # Insert the node to the end again
            self.insert_node(self.hsmp[key])

        else:

            # Step 7: Check if space_left < len(hsmp)
            if self.space_left > len(self.hsmp):

                # add key->Node to the hsmp
                self.hsmp[key] = ListNode(key, value)
                # insert this newly made node just before tail
                self.insert_node(self.hsmp[key])


            # List is at complete capacity
            else:

                # remove the node, just after dh
                lru_node = self.dh.next
                self.remove_node(lru_node)
                # delete this node from the hsmp
                del self.hsmp[lru_node.key]
                # add key->Node to the hsmp
                self.hsmp[key] = ListNode(key, value)
                # insert this newly made node just before tail
                self.insert_node(self.hsmp[key])
                





        
