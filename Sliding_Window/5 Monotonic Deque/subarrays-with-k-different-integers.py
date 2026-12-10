class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        def at_most(nums, k):
            if k < 0:
                return 0

            left = 0
            count = 0
            freq = {}

            for right in range(len(nums)):
                freq[nums[right]] = freq.get(nums[right], 0) + 1
                while len(freq) > k:
                    freq[nums[left]] -= 1
                    if freq[nums[left]] == 0:
                        freq.pop(nums[left])
                    left += 1
                count += right - left + 1
            
            return count
        
        return at_most(nums, k) - at_most(nums, k-1)