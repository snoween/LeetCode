class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        n = len(nums)
        prefix = [0] * n
        suffix = [0] * n
        
        for i in range(n):
            prefix[i] = (prefix[i - 1] if i > 0 else 0) + nums[i]
        
        for j in range(n - 1, -1, -1):
            suffix[j] = (suffix[j + 1] if j < n - 1 else 0) + nums[j]
        
        count = 0
        for k in range(n - 1): 
            total = prefix[k] + suffix[k + 1]
            count += int(total % 2 == 0)
        
        return count