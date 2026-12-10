class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        """
        Solution: brute force
        - Use 2 for loops
        - Outer loop: the program will run k times
        - Inner loop: update the array with the rules
        - Time comp: O(N * k)
        - Space comp: O(N)
        """
        updated = nums[:]
        n = len(nums)
        for _ in range(k):
            for i, num in enumerate(nums):
                offset = 0
                if i > 0 and nums[i] > nums[i - 1]:
                    offset += 1
                if i < n - 1 and nums[i] <= nums[i + 1]:
                    offset -= 1
                
                updated[i] = nums[i] + offset
                
            nums = updated[:]

        return nums