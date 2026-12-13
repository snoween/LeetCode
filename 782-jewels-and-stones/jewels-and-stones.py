class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        set_jewels = set(jewels)
        freq = Counter(stones)
        count = 0
        
        for key, val in freq.items():
            if key in set_jewels:
                count += val
        
        return count