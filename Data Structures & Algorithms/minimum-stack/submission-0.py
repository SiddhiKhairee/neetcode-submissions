from math import inf
class MinStack:

    def __init__(self):

        # have a stack and a mini storing the current minimum value
        self.stack = []
        self.mini = float('inf')

        

    def push(self, val: int) -> None:

        # if stack is empty, the first elemnt is considered as mini
        # we append the diff of val-mini to stack
        if not self.stack:
            self.stack.append(0)
            self.mini = val

        else:
            appended_val = val - self.mini
            self.stack.append(appended_val)
            # if negetive we gotta change the mini 
            if appended_val < 0:
                self.mini = val
        

    def pop(self) -> None:

        popped_element = self.stack.pop()

        # if popped_element is positive we know that the current value of mini holds
        # we simply return popped_element + mini

        # if popped_element is -ve it means at this posotion mini value changes
        # we have to get the previous mini value
        if popped_element < 0:
            self.mini = self.mini - popped_element

            

    def top(self) -> int:

        # need to care about restoring the values
        if self.stack[-1] > 0:
            return  self.stack[-1]+self.mini

        # when our top element is -ve or 0, we know that the original element pushed was made the new mini, so we simply return the new mini
        else:
            return self.mini

        

    def getMin(self) -> int:
        return self.mini
        
