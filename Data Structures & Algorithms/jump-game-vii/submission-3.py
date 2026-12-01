from collections import deque
class Solution:
    def canReach(self, s: str, minJump: int, maxJump: int) -> bool:

        # Approach, we will be using bfs
        # initializr the queue with index = 0 and a variable called farthest = 0
        # at any index i we will calculate the range in which we can jump
        # while the queue is not empty, we pop an index, say i
        # we calculate the jump range of i
        # start = max(farthest, i+minJump) -> we choose between farthest and i+minJump, so we do not push the elements in the queue that have already been processed
        # end = min(i+maxJump, len(s)-1)
        # for start to end, including both, we add all the indices to the queue provided they are '0'
        # say we encounter s(len)-1 index, we return true
        # update the farthest
        # we let the loop end, if we do not get true, we return false

        # step 1: initialize with 0th index
        queue = deque([0]) 
        farthest = 0

        while queue:
            # Step 2: pop from the queue
            popped_index = queue.popleft()

            # Step 3: for this popped index we add the jump range in the queue
            start = max(farthest, popped_index + minJump)
            end = min(len(s)-1, popped_index + maxJump)

            # Step 4: now in this jump range we add all the elements to the queue
            for i in range(start, end+1):
                if s[i] == '0':
                    queue.append(i)
                    if i == len(s)-1:
                        return True

            # Step 5: update the farthest
            farthest = max(farthest, end)

        return False
