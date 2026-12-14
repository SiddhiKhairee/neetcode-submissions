from collections import deque
class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:

        # Step 1: create an empty queue and initialize it with index 0, as it is our starting point
        # also initialize the farthest = 0, to keep a track of the farthest jumpable index so far
        queue = deque([0])
        farthest = 0
        # Step 2: while queue is non-empty we process it
        while queue:

            # Step 3: pop the leftmost element from the queue
            popped_index = queue.popleft()

            # Step 4: Now for this popped_index try to get the range of all indices it can jump tp
            start = max(farthest+1, minJump + popped_index)
            end = min(maxJump + popped_index, len(s)-1)

            # Step 5: within this range, we will append to the queue all the valid jumpable indices
            for i in range(start, end+1):

                # append only if '0'
                if s[i] == '0':

                    #check if i is the last index
                    if i == len(s)-1:
                        return True
                    queue.append(i)

            # Step 6: we need to update farthest
            farthest = max(end, farthest)


        # Step 7: if we do not encounter return True yet, then it means we cannot jump to last index
        return False

                    
        