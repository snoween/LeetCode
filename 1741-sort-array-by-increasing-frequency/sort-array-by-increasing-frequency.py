class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        freq = Counter(nums)
        heap = []
        
        for key, val in freq.items():
            heapq.heappush(heap, [val, -key])
        
        result = []
        while heap:
            val, key = heapq.heappop(heap)
            result.extend([-key] * val)
        
        return result