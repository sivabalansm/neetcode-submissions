class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        odd, even = 0, 1
        prefix = 0
        res = 0

        for x in arr:
            prefix += x
            if prefix % 2:
                res += even
                odd += 1
            else:
                res += odd
                even += 1
        return res % MOD