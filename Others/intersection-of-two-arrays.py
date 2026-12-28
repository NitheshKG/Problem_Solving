class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        numset1 = set(nums1)
        numset2 = set(nums2)

        return list(numset1.intersection(numset2))