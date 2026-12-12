class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        alphabet = set(num for num in range(26))
        for char in sentence:
            val = ord(char) - ord('a')
            if val in alphabet:
                alphabet.remove(val)
        
        return not alphabet