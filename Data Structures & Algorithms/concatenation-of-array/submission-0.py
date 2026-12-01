class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        # Step 1: get length of the array
        n = len(nums)

        # Step 2: make an array ans
        ans = []

        # Step 3: iterate over the ans length and based on the index, we initialize ans
        for i in range(n):
            ans.append(nums[i])

        #Step 4: do the same thing again
        for i in range(n):
            ans.append(nums[i])

        return ans
            
        