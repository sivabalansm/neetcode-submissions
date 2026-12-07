class Solution:
    def minArraySum(self, nums: list[int]) -> int:
        M = max(nums)
        present = set(nums)
        best = [0] * (M + 1)

        for d in sorted(present):
            for mult in range(d, M + 1, d):
                if best[mult] == 0:
                    best[mult] = d
        return sum(best[n] for n in nums)