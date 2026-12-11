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
        memo1 = {}
        n = len(nums)
        if n == 1:
            return nums[0]
        # dp for house 0 -> n - 2
        def dp(index):
            if index < 0:
                return 0
            if index not in memo1:
                memo1[index] = max(nums[index] + dp(index - 2), dp(index - 1))
            return memo1[index]
        
        # dp for house 1 -> n - 1
        memo2 = {}
        def dp2(index):
            if index < 1:
                return 0
            if index not in memo2:
                memo2[index] = max(nums[index] + dp2(index - 2), dp2(index - 1))
            return memo2[index]

        return max(dp(n - 2), dp2(n - 1))