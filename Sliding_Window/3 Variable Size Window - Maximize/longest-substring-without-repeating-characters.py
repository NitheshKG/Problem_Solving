class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        val = list(s)
        left = 0
        max_len = 0
        n = len(val)
        seen = set()

        for right in range(n):
            
            while val[right] in seen:
                seen.remove(val[left])
                left += 1
            
            seen.add(val[right])
            max_len = max(max_len, right - left + 1)
        
        return max_len

# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Sliding Window maintaining a valid window invariant by dynamically expanding right and contracting left.
# Tags: sliding-window, optimized
