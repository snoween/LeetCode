class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        alphabet = set()
        for char in sentence:
            val = ord(char) - ord('a')
            alphabet.add(val)
        
        return len(alphabet) == 26