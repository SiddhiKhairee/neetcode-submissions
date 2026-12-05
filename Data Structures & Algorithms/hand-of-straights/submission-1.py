class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # Base Condition: if len(hand) does not divide groupSize return false
        if len(hand) % groupSize != 0:
            return False
        
        # Step 1: sort the hand array so we sequentially get all the numbers
        sorted_hand = sorted(hand)

        # Step 2: add it to a hsmp of frequency
        hsmp = {}
        for num in sorted_hand:
            if num in hsmp:
                hsmp[num] += 1
            else:
                hsmp[num] = 1
            

        # Step 3: Iterate through each array element
        for num in sorted_hand:

            # Step 4: first we check if the frequency in the hsmp
            if hsmp[num] != 0:
                
                # step 5: we check if it can be present in the group
                for i in range(num, groupSize+num):
                    if i not in hsmp or hsmp[i] == 0:
                        return False

                    # Step 6: we consider the value and decrease the frequency 
                    hsmp[i] -= 1

            
        
        # Step 7: if we dont return false in any of the cases we return True
        return True        