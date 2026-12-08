class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = [0] * 3

        for n in nums:
            count[n] += 1
        
        p = 0
        for i in range(3):
            while count[i]:
                nums[p] = i
                count[i] -= 1
                p += 1
            

