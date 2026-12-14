class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        # Step 1: make two pointers fast and slow, both at index 0, cause index 0 will always be out of the cycle
        fast, slow = 0, 0

        # Step 2: travel through the array, break when fast and slow meet
        while True:

            # Step 3: at any i, nums[i] will be the new index i is pointing to
            slow = nums[slow]

            # Step 4: same with fast, but since fast moves twice we nest it
            fast = nums[nums[fast]]

            # Step 5: if slow and fast meet, we break
            if slow == fast:
                break

        # Step 6: iterate again set curr = 0, when curr and slow meet, we know we have found cycle start
        curr = 0
        while True:
            slow = nums[slow]
            curr = nums[curr]
            if curr == slow:
                return slow


        