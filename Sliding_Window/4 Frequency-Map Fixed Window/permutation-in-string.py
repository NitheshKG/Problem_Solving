class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        freq = {}
        res_freq = {}


        
        if len(s1) > len(s2):
            return False
    
        for i in range(len(s1)):
            res_freq[s1[i]] = res_freq.get(s1[i], 0) + 1

        for i in range(k):
            freq[s2[i]] = freq.get(s2[i], 0) + 1

        if freq == res_freq:
            return True
        
        for right in range(k, len(s2)):
            left = right - k

            freq[s2[left]] -= 1

            if freq[s2[left]] == 0:
                del freq[s2[left]]

            freq[s2[right]] = freq.get(s2[right], 0) + 1

            if freq == res_freq:
                return True
        
        return False

# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Sliding Window maintaining a valid window invariant by dynamically expanding right and contracting left.
# Tags: sliding-window, optimized
