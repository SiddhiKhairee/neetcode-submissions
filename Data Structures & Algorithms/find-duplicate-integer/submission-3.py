class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # indices are nodes, nums[indices] act as the pointer    
        slow, fast = 0, 0

        while True:

            # slow moves one at a time
            slow = nums[slow]

            # fast moves twice so nest it
            fast = nums[nums[fast]]

            # if they meet, cycle exists and we break
            if slow == fast:
                break

        curr = 0
        while True:

            # move curr and slow together to get to the start of cycle
            curr = nums[curr]
            slow = nums[slow]

            if curr == slow:
                # found the repeated integer
                return curr



        