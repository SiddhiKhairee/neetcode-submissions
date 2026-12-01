class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        
        # use kadane's algorithm 
        # find min subarray and find max subarray
        
        # Step 1: initialize current_sum, max_sum, min_sum all of them to nums[]
        current_sum = nums[0]
        max_sum = nums[0]
        min_sum = nums[0]

        # Step 2: iterate through the array and find the maximum subarray sum
        for i in range(1,len(nums)):

            current_sum = max(current_sum + nums[i], nums[i])
            max_sum = max(current_sum, max_sum)

        # Step 3: iterate through the array and find the minimum subarray sum
        current_sum = nums[0]
        for i in range(1,len(nums)):
            current_sum = min(current_sum + nums[i], nums[i])
            min_sum = min(current_sum, min_sum)

        # Step 4: see if the entire array is negative, if it is we simply return the maximum sum
        if max_sum < 0:
            return max_sum

        # Step 5: if we have positve max sum, then we return the maximum of total-minSum or maxSum
        return max(max_sum, sum(nums)-min_sum)

