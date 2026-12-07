class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l = 1
        r = max(piles)

        res = r
        while l <= r:
            m = (l + r) // 2

            time = 0
            for p in piles:
                time += p // m
                time += 1 if p % m else 0
            
            if time <= h:
                res = m
                r = m - 1
            else:
                l = m + 1
        return res
            