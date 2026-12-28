class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        res = {}

        for i in nums:
            res[i] = res.get(i, 0) + 1
        
        val = sorted(res, key=res.get, reverse= True)
        return val[:k]