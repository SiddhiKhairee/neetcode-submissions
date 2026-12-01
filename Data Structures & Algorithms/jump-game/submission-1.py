class Solution:
    def canJump(self, nums: List[int]) -> bool:

        # Step 1: we make an iterator named goal which will start at the end and move backwards in the array
        goal = len(nums)-1

        # Step 2: we iterate backwards thru the array 
        for i in range (len(nums)-1, -1, -1):

            # Step 3: at every i, we calculate nums[i] + i
            val = nums[i] + i

            # Step 4: if this val is greater than the current goal index
            # this means that we can reach goal from that index, so we update the goal

            if val >= goal:
                goal = i

        # Step 5: at the end if we update the goal value such that it becomes 0, then we send true
        return goal == 0 
        