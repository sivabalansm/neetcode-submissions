class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        nums.sort()

        for i in range(len(nums)):
            if 0 < i and nums[i] == nums[i - 1]:
                continue

            t = nums[i]
            if t > 0:
                break
            
            l = i + 1
            r = len(nums) - 1
            # -4, -1, -1, 0, 1, 2
            while l < r:
                s = nums[l] + nums[r] + t
                if s > 0:
                    r -= 1
                elif s < 0:
                    l += 1
                else:
                    res.append([t, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
        return res

