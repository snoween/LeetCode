class Solution:
    def rob(self, nums: list[int]) -> int:
        """
        Solution: DP
        - Have to decide if we rob that house or not
        - Compare the amount of 2 methods
        - At house i-th, the current amount will be:
        If rob the current house: curr_amount = nums[i] + house[i - 2]
        If not rob the current house: curr_amount = house[i - 1] (previous house)
        -> max_amount = max(nums[i] + house[i - 2], house[i - 1])
        - Base cases: if num index < 0 -> return 0, because can't rob 
        at the house has i < 0 (eg: index = -1, -2)
        """
        memo = {}

        def dp(index: int) -> int:
            if index < 0:
                return 0
            
            if index not in memo:
                memo[index] = max(nums[index] + dp(index - 2), dp(index - 1))
            
            return memo[index]
        
        return dp(len(nums) - 1)