class Solution:
    def isValid(self, s: str) -> bool:
        """
        Solution: use stack and dictionary
        - Stack to store open brackets
        - Dictionary to store pairs of close - open brackets
        - When we see a close bracket, check the top of the stack to see if that
        close bracket matches with the open bracket
        -> if match, pop the open bracket in stack, continue the program
        -> if not -> return False
        - loop till the end and see no problems -> return True
        - Time comp: O(N)
        - Space comp: O(1)
        """
        pairs = {')': '(', '}': '{', ']': '['}
        stack = []

        for char in s:
            if char not in pairs:
                stack.append(char)
            elif char in pairs:
                if stack and stack[-1] == pairs[char]:
                    stack.pop()
                else:
                    return False
        
        return not stack