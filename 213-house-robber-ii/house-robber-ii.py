class Solution:
    def rob(self, nums: list[int]) -> int:
        """
        Solution: DP - top down
        - At each i-th house, we have 2 decisions:
        If rob: amount = nums[i] + house[i - 2]
        If not: amount = house[i - 1]
        - If i == n - 1: we cannot work with the solution that robbed the house[0]
        - If rob house[0] -> cannot rob house[n - 1]
        -> So we can choose rob from house 1 -> n - 1
        -> Or rob from house 0 -> n - 2
        -> get the max amount from the 2 methods
        """
        n = len(nums)
        if n == 1:
            return nums[0]
        
        def rob(left: int, right: int) -> int:
            memo = {}
            def dp(right):
                if right < left:
                    return 0
                if right not in memo:
                    memo[right] = max(nums[right] + dp(right - 2), dp(right - 1))
                return memo[right]
            return dp(right)

        return max(rob(0, n - 2), rob(1, n - 1))