class Solution:
    def jump(self, nums: List[int]) -> int:

        jumps = 0

        lp, rp = 0, 0

        while rp < len(nums)-1:
            farthest = 0

            for i in range(lp, rp+1):

                farthest = max(farthest, nums[i]+i)

            lp = rp+1
            rp = farthest
            jumps += 1

        return jumps

                
            


        
        