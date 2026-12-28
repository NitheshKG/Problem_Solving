class Solution:
    def reverseVowels(self, s: str) -> str:
        val = list(s)
        vowels = ['A', 'E', 'I', 'O', 'U', 'a', 'e', 'i', 'o', 'u']
        n = len(val)

        left = 0
        right = n-1

        while left < right:
            if val[left] not in vowels:
                left += 1
            
            if val[right] not in vowels:
                right -= 1
            elif val[left] in vowels and val[right] in vowels:
                val[left], val[right] = val[right], val[left]
                left += 1
                right -= 1
        
        return "".join(val)