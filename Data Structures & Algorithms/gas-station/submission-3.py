class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        # Step 0: we check sum(gas) ans sum(cost), if cost more then no matter what we do we will never complete a circuit
        if sum(gas) < sum(cost):
            return -1

        # Step 1: initialize two variables start and tank
        # Initialize both to 0 assuming we start from the 1st index and the tank is empty
        start, tank = 0, 0

        # Step 2: we iterate through all the gas stations
        for i in range(len(gas)):

            # Step 3: at each station we calculate the net changes in the tank
            tank += (gas[i] - cost[i])

            # step 4: if this tank value becomes negetive, it means that at that i, it causes more to leave the station than total gas collected

            if tank < 0:

                # Step 5: in such cases, we simple reset the tank to 0
                tank = 0

                # Step 6: we can greedily skip all the indices upto i, and reinitialize start as i+1
                start = i+1

        return start

        