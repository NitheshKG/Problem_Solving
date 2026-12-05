class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        k = len(p)
        res_freq = {}
        freq = {}
        result = []

        if k > len(s):
            return []

        for i in range(k):
            res_freq[p[i]] = res_freq.get(p[i], 0) + 1
        
        for i in range(k):
            freq[s[i]] = freq.get(s[i], 0) + 1
            if freq == res_freq:
                result.append(0)


        for right in range(k, len(s)):
            left = right - k
            
            freq[s[left]] -= 1

            if freq[s[left]] == 0:
                del freq[s[left]]

            freq[s[right]] = freq.get(s[right], 0) + 1

            if freq == res_freq:
                result.append(left+1)
        
        return result

# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Optimal solution implementing algorithms technique.
# Tags: array, optimized
