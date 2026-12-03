from collections import deque
class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        
        # Try translating these steps into Python yourself:
        # 1. Initialize two queues using deque.
        # 2. Traverse the string and append each senator index to their respective queue.
        # 3. Determine the condition for your while loop, both queues are non empty
        # 4. Pop the front element from both queues.
        # 5. Compare their indices and decide which senator gets to return to their queue.
        # 6. Determine the winning party after the loop terminates.


        dire_queue = deque([i for i in range(len(senate)) if senate[i] == 'D'])
        radiant_queue = deque([i for i in range(len(senate)) if senate[i] == 'R'])


        while radiant_queue and dire_queue:

            pop_r = radiant_queue.popleft()
            pop_d = dire_queue.popleft()

            # compare
            if pop_r < pop_d:
                # we append pop_r + len(senate) to the queue
                radiant_queue.append(pop_r+len(senate))

            else:
                # we append pop_d + len(senate) to the queue
                dire_queue.append(pop_d + len(senate))

        
        if radiant_queue:
            return "Radiant"
        else:
            return "Dire"




