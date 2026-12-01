class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        

        # Step 1: if the cost array is greater than the gas array then it means no matter what we do it takes more cost to leave the gas station, we return -1

        if sum(gas) < sum(cost):
            return -1

        # Step 2: we initialize the start on 0th index, and assume that currently the tank has 0
        start = 0
        tank = 0

        # Step 3: we iterate through the array
        for i in range(len(gas)):

            # Step 4: at each i, we find what will be the net left in the tank, on leaving that i and update the tank
            tank += gas[i] - cost[i]

            # Step 5: say the tank value becomes -ve, it means we cannot ever start from that i, cause we wont be able to leave so we reset the tank to 0, and how we have a new start aka i+1
            # Note: if we fail at i, we can rule out all the possibilities of start from 0 to i, because no matter where we start we will run out of fuel at or before i
            # so we simply initialize the start of i+1 
            if tank < 0:
                tank = 0
                start = i+1

        return start