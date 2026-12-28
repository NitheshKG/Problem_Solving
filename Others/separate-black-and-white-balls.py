class Solution:
    def minimumSteps(self, s: str) -> int:
        val = list(s)
        write = 0
        count = 0

        for read in range(len(s)):
            if val[read] == "0":
                count += read - write
                write += 1

        return count