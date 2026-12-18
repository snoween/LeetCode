class Solution:
    def climbStairs(self, n: int) -> int:
        """
        Solution: 
        Sub-problem: there are 2 ways to reach step i-th: 1 + 1 (from (i-2)-th) 
        and 2 (from (i-1)-th)
        ways(i) = ways(i - 1) + ways(i - 2)
        Base case: ways(1) = 1, ways(2) = 2
        """
        memo = {}

        def dp(steps: int) -> int:
            if steps <= 2:
                return steps
            if steps not in memo:
                memo[steps] = dp(steps - 1) + dp(steps - 2)
            return memo[steps]
        
        return dp(n)