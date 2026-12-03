class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        

        # Step 1: make a  good set which will store the valid indices
        good  = set()

        # iterate through all the triplets in triplet
        for triplet in triplets:

            # Step 3: know when to skip a ttriplet
            if  triplet[0] > target[0]  or  triplet[1]>target[1]  or triplet[2]>target[2]:
                continue

            # Step 4: Of the triplets, u dont skip, check which one of them have  values equal to the  target
            for idx, val in enumerate(triplet):
                
                if val == target[idx]:
                    good.add(idx)


        # Step 5: i we add 0,1,2 to the set then we have found our triplet, we simply return true
        if len(good)  ==  3:
            return True
        else:
            return False