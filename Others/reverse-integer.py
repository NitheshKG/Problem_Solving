class Solution:
    def reverse(self, x: int) -> int:
        is_neg = x < 0
        val = list(str(abs(x)))

        left = 0
        right = len(val) - 1

        while left < right:
            val[left], val[right] = val[right], val[left]
            left += 1
            right -= 1

        res = ''.join(val).lstrip('0') or '0'
        limit = '2147483648' if is_neg else '2147483647'

        if len(res) > len(limit):
            return 0

        if len(res) == len(limit) and res > limit:
            return 0

        return -int(res) if is_neg else int(res)