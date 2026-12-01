class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Step 1: make 2 hashmaps of s and t, with character -> count

        hsmp_s = {}
        for char in s:
            if char in hsmp_s:
                hsmp_s[char] += 1
            else:
                hsmp_s[char] = 1

        hsmp_t = {}
        for char in t:
            if char in hsmp_t:
                hsmp_t[char] += 1
            else:
                hsmp_t[char] = 1

        # Step 2: compare both hsmps
        if hsmp_s == hsmp_t:
            return True
        else:
            return False
        