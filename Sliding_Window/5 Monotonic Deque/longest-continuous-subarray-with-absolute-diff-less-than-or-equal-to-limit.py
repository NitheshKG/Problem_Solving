from collections import deque

class Solution:
    def longestSubarray(self, nums: list[int], limit: int) -> int:

        max_dq = deque()
        min_dq = deque()

        left = 0
        result = 0

        for right in range(len(nums)):

            while max_dq and nums[max_dq[-1]] <= nums[right]:
                max_dq.pop()

            while min_dq and nums[min_dq[-1]] >= nums[right]:
                min_dq.pop()

            max_dq.append(right)
            min_dq.append(right)

            while nums[max_dq[0]] - nums[min_dq[0]] > limit:

                left += 1

                while max_dq and max_dq[0] < left:
                    max_dq.popleft()

                while min_dq and min_dq[0] < left:
                    min_dq.popleft()

            result = max(result, right - left + 1)

        return result