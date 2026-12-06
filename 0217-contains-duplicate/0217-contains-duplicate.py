class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        sn = set()
        for n in nums:
            if n in sn:
                return True
            sn.add(n)
        return False