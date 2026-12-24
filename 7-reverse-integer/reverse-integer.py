class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        min_int, max_int = -(2**31), 2**31 - 1
        limit = (2**31) if sign == -1 else (2**31 - 1)
        temp = abs(x)

        result = 0
        while temp != 0:
            digit = temp % 10
            temp //= 10

            if result > limit // 10 or (result == limit // 10 and digit > limit % 10):
                return 0

            result = result * 10 + digit

        result *= sign
        return result if min_int <= result <= max_int else 0