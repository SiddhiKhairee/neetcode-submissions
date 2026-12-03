class Solution:
    def jump(self, nums: List[int]) -> int:

        # Step 1: we initialize the jumps to zero
        jumps = 0

        # Step 2: at any i, we will have  jumpable window
        # since we start from i = 0, we will rpresent this jumpable window as lp and rp
        # lp = rp = 0
        lp = 0
        rp = 0

        # Step 3: we will iterate till rp < len(nums) - 1, once rp reaches that index we terminate
        while rp < len(nums) - 1:
            # Step 4: we need to initialize the variable farthest, to keep a track of the farthest index we have seen
            farthest = 0

            # Step 5: we iterate within the window, and greedly choose the farthest which has the max value of i+nums[i]
            for i in range(lp, rp+1):
                farthest = max(farthest, nums[i]+i)

            # Step 6:  once we finish iterating within the said window we simply update the window pointers
            lp = rp+1
            rp = farthest

            # Step 7: we also update the number of jumps taken 
            jumps += 1

        return jumps
        
        