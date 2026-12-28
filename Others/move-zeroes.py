class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        if n == 1:
            return nums
        
        write = 0

        for read in range(n):
            if nums[read] != 0:
                nums[read], nums[write] = nums[write], nums[read]
                write += 1
            
        return nums