class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        val = list(s)
        n = len(val)

        for i in range(0, n, 2*k):
            left = i
            right = min(i+k-1, n-1)

            while left < right:
                val[left], val[right] = val[right], val[left]
                left += 1
                right -= 1

        return "".join(val)