class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        """
        Solution: 2 pointers - same directions
        - Loop through t, if t[i] = s[j] -> move j += 1
        - At the end if s[j] != len(s) - 1 -> not move to the end -> False
        """
        j = 0
        for char in t:
            if j < len(s) and char == s[j]:
                j += 1
        
        return j == len(s)