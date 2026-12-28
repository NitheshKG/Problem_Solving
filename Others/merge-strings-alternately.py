class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res = []
        n1 = len(word1)
        n2 = len(word2)
        i, j = 0, 0

        while i < n1 and j < n2:
            res.append(word1[i])
            res.append(word2[j])
            i+=1
            j+=1

        # print(res)
        val_res = "".join(res)
        if n1 > n2:
            val_res += word1[i:]
        elif n2 > n1:
            val_res += word2[j:]
        
        return val_res