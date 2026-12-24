class Solution:
    def reverse(self, x: int) -> int:
        digits = []
        temp = x
        if x < 0:
            temp = -x
        
        digits = []
        while temp > 0:
            num = temp % 10
            temp = temp // 10
            digits.append(num)
        
        reversed_num = 0
        tenth = 1
        while digits:
            num = digits.pop()
            reversed_num += num * tenth
            if reversed_num not in range(-2 ** 31, 2 ** 31):
                return 0
            tenth *= 10
        
        
        
        return reversed_num if x > 0 else -reversed_num