class Solution:
    def jump(self, nums: List[int]) -> int:

        # step 1: initialize a variable to keep a track of the number of jumps taken
        jumps = 0

        # Step 2: initialize 2 pointers lp and rp which will keep a track of jumpable window
        lp = 0
        rp = 0

        # Step 3: keep on iterating until rp becomes == len(nums) -1
        while rp < len(nums) - 1:

            # Step 4: initialize a variable farthest, which will say which is the max index we could jump to
            farthest = 0

            # Step 5: we iterate through the jumpable window, and then greedily update the farthest index we can go to
            for i in range(lp, rp+1):

                farthest = max(farthest, nums[i]+i)

            # Step 6: now we simply update left and right
            lp = rp + 1
            rp = farthest

            # Step 7: update number of jumps after each traceble iteration
            jumps += 1

        return jumps
       