class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        """
        Solution: Sliding window
        - Calculate the total points of the whole array
        - The ans = max(ans, total points - sumofwindow_size(n-k))
        - An array after remove (n-k) elements will be an array with k elements taken from both 2 sides or 1 side with size k
        Time comp: O(N)
        Space comp: O(1)
        """
        n = len(cardPoints)
        curr_sum = 0
        for i in range(n - k):
            curr_sum += cardPoints[i]
        
        total_points = sum(cardPoints)
        max_point = total_points - curr_sum
        
        for j in range(n - k, n):
            curr_sum = curr_sum + cardPoints[j] - cardPoints[j - (n - k)]
            max_point = max(max_point, total_points - curr_sum)
        
        return max_point