class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # if len(ransomNote) != len(magazine):
        #     return False

        seen = {}

        for i in magazine:
            seen[i] = seen.get(i, 0) + 1
        
        for j in ransomNote:
            if j not in seen:
                return False

            seen[j] -= 1

            if seen[j] < 0:
                return False

        return True