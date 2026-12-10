class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:

        def at_most(nums, k):
            if k < 0:
                return 0

            left = 0
            window_sum = 0
            count = 0

            for right in range(len(nums)):
                window_sum += nums[right]

                while window_sum > k:
                    window_sum -= nums[left]
                    left += 1
                
                count += right - left + 1

            return count
        
        return at_most(nums , goal) - at_most(nums, goal - 1)