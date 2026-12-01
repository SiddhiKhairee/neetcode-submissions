class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # Step 1: initialize a hsmp
        hsmp = {}

        # Step 2: Iterate thru the array, add the key and value as 1
        for i in nums:

            # Step 3: check if value is seen in hsmp, it means it has duplicate, return True
            if i in hsmp:
                return True
            
            hsmp[i] = 1
        return False
        