class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """
        Solution: use a dictionary to store a pair of num - idx
        - Find if the difference between target and curr_num in set or not
        -> if in the set: return the 2 indices
        - Time comp: O(N)
        - Space comp: O(N) for set, O(1) for output
        """
        visited = defaultdict(int)
        
        for i, num in enumerate(nums):
            diff = target - num
            if diff in visited:
                return [visited[diff], i]
            visited[num] = i
            