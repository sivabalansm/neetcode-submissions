from collections import Counter, defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        freq = dict(Counter(s1))
        l = 0
        win = defaultdict(int)
        for r in range(len(s2)):
            if r >= len(s1):
                win[s2[l]] -= 1
                if win[s2[l]] == 0:
                    del win[s2[l]]
                l += 1
            c = s2[r]
            win[c] += 1
            if win == freq:
                return True
        return False
        
        