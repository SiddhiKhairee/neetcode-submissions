class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        #Step 1: we treat the array as linked list
        # Every index will be connected to the next index, the value will be the nums[index] value

        # Step 2: we use floydd cycle detection
        # both the fast and slow pointers start at 0
        fast, slow = 0, 0

        # Step 3: we will check if cycle is present
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break

        # Step 4: find where the cycle started
        pointer = 0
        while True:
            slow = nums[slow]
            pointer = nums[pointer]

            if slow == pointer:
                return slow



        