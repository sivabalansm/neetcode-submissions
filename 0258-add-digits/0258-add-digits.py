class Solution:
    def addDigits(self, num: int) -> int:
        while num // 10 > 0:

            new_num = 0
            while num > 0:
                digit = num % 10
                new_num += digit
                num = num // 10
            num = new_num
        return num