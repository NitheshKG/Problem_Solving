class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anag = {}

        for i in strs:
            val = "".join(sorted(i))
            anag[val] = anag.get(val, [])
            anag[val].append(i)
        
        return list(anag.values())