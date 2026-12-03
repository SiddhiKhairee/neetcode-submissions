class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:

        # we cannot form groups if groupsize isnt divisible by  hands length
        if len(hand)  % groupSize != 0:
            return False

        # for any array, say we sort it in ascending order
        hand = sorted(hand)

        # then we create a hsmp and add it into the hsmp
        hsmp = {}
        for card in hand:
            if card in hsmp:
                hsmp[card] += 1
            else:
                hsmp[card]  =  1


        # we then iterate through the array
        for num in hand:

            # we check if the count of num is non zero
            if hsmp[num] != 0:
                # then this num can be used to start a group
                for i in range(num, num+groupSize):
                    # we check if this i is in hsmp and that it has a non zero value
                    if i not in hsmp or hsmp[i]  == 0:
                        return False
                    hsmp[i]  -= 1 # else we simply create a groupp and reduce the count

        return True

        
        