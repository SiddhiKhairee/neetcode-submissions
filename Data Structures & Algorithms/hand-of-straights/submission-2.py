class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        # Step 1: we return false if len(hands) is not divisible by groupSize
        if len(hand) % groupSize != 0:
            return False

        # Step 2: we sort our hands array and make a frequency counter hashmap
        hand = sorted(hand)
        hsmp = {}
        for i in hand:
            if i in hsmp:
                hsmp[i] += 1
            else:
                hsmp[i] = 1

        # Step 3: we go through every element in the array
        for num in hand:

            # Step 5: check if this num is present in hsmp without 0 frequency
            if hsmp[num] != 0:    
                # Step 4: each num will have a group is it part of, we figure out that range
                for i in range(num, num + groupSize):

                    # Step 5: check if i is not present in hsmp or has a 0 frequency
                    if i not in hsmp or hsmp[i] == 0:
                        return False

                    # Step 6: else subtract the frequenct count from hsmp
                    hsmp[i] -= 1

        # Step 7: we return True
        return True

                        
        