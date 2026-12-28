class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        val = ""
        for d in digits:
            val += str(d)
        
        val = str(int(val) + 1)
        res = []
        for i in val:
            res.append(int(i))
        
        return res