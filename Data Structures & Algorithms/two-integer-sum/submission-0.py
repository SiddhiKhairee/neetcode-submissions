class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # Step 1: make a hsmp val -> index
        hsmp = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in hsmp:
                return [hsmp[complement], i]
            else:
                hsmp[n] = i

        