class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1
        temp = abs(x)
        op = 0
        
        while temp != 0:
            digit = temp % 10
            if op > (INT_MAX - digit) // 10:
                return 0
            op = (op * 10) + digit
            temp //= 10
            
        return -op if x < 0 else op
