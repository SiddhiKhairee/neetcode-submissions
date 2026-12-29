class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        # Step 1:  Create a stack, to store numbers and retrive them for operatins
        stack = []

        for token in tokens:

            # we assume the stack already has numbers and we start calling on it
            # if token is an operator we simply call the last to values out of the stack and perform operation
            # then we add back the result into the stack
            # cause this result may be required by furthur operator
            if token == '+':
                stack.append(stack.pop() + stack.pop())

            elif token == '-':
                r = stack.pop()
                l = stack.pop()
                stack.append(l-r)

            elif token == '*':
                stack.append(stack.pop()*stack.pop())

            elif token == '/':
                r = stack.pop()
                l = stack.pop()
                stack.append(int(l/r))

            # if token is a number add it to the stack until we retrive it for an operand to use
            else:
                stack.append(int(token))


        # once we iterate thru the array, we peformed all ops the result will also have been appended to the stack
        return stack[-1]
        