class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        prev = {}

        for i in range(len(nums)):
            if nums[i] in prev and abs(prev[nums[i]] - i) <= k:

                return True
            prev[nums[i]] = i
        return False

