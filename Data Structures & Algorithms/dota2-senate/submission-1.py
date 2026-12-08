from collections import deque
class Solution:
    def predictPartyVictory(self, senate: str) -> str:

        # Step 1: Create 2 queues
        rq = deque([])
        dq = deque([])

        # Step 2: Add the indices to the respective queues
        for i in range(len(senate)):
            if senate[i] == 'R':
                rq.append(i)
            elif senate[i] == 'D':
                dq.append(i)

        # Step 3: pop the leftmost elements from the queue, whichever is smallest wins
        # winning index + n gets appended to the queue, losing index gets discarded

        while dq and rq:

            popped_d_idx = dq.popleft()
            popped_r_idx = rq.popleft()

            if popped_r_idx < popped_d_idx:
                # append index + n to the rq
                rq.append(popped_r_idx+len(senate))
            else:
                dq.append(popped_d_idx+len(senate))
        
        if dq:
            return "Dire"
        elif rq:
            return "Radiant"
