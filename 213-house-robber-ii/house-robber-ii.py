class Solution:
    def rob(self, nums: list[int]) -> int:
        """
        Solution: DP
        - At each i-th house, we have 2 decisions:
        If rob: amount = nums[i] + house[i - 2]
        If not: amount = house[i - 1]
        - If i == n - 1: we cannot work with the solution that robbed the house[0]
        - If rob house[0] -> cannot rob house[n - 1]
        -> So we can choose rob from house 1 -> n - 2
        -> Or rob from house 0 -> n - 1
        -> get the max amount from the 2 methods
        """
        n = len(nums)
        if n == 1:
            return nums[0]
        # dp for house 0 -> n - 2
        def dp(start, index, memo = None):
            if memo is None:
                memo = {}
            if index < start:
                return 0
            if index not in memo:
                memo[index] = max(nums[index] + dp(start, index - 2, memo), dp(start, index - 1, memo))
            return memo[index]

        return max(dp(0, n - 2, None), dp(1, n - 1, None))