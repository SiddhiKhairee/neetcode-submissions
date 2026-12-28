class MyQueue:

    def __init__(self):

        # we initialize 2 stacks
        # stack 1 for pushing
        # stack 2 for pop/peek
        self.push_stack = []
        self.pop_stack = []
        

    def push(self, x: int) -> None:

        # simply append it into push stack
        self.push_stack.append(x)
        

    def pop(self) -> int:
        # check if pop_stack is empty
        if not self.pop_stack:

            # Step 1: while push_stack is non-empty, remove each element
            # append the same element to the pop stack
            while self.push_stack:
                popped_element = self.push_stack.pop()
                self.pop_stack.append(popped_element)

        # Step 2: push_stack is now all empty, pop_stack contains the first element pushed into the stack, just return it
        return self.pop_stack.pop()
        

    def peek(self) -> int:
        # check if pop_stack is empty
        if not self.pop_stack:

            # Step 1: while push_stack is non-empty, remove each element
            # append the same element to the pop stack
            while self.push_stack:
                popped_element = self.push_stack.pop()
                self.pop_stack.append(popped_element)

        # Step 2: push_stack is now all empty, pop_stack contains the first element pushed into the stack, just return it
        return self.pop_stack[-1]


        

    def empty(self) -> bool:

        # ensure both stacks are empty
        if len(self.push_stack) == 0 and len(self.pop_stack) == 0:
            return True
        else:
            return False
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()