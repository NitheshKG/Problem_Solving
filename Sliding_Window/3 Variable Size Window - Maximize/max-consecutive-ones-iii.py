class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        max_count = 0
        zero_count = 0

        for right in range(len(nums)):

            if nums[right] == 0:
                zero_count += 1
            
            while zero_count > k:
                if nums[left] == 0:
                    zero_count -= 1
                
                left += 1

            max_count = max(max_count, right - left + 1)

        return max_count

# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Sliding Window maintaining a valid window invariant by dynamically expanding right and contracting left.
# Tags: sliding-window, optimized
