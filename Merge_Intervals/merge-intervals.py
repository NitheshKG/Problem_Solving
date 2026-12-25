class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        n = len(intervals)
        if n == 1:
            return intervals

        intervals.sort(key= lambda x: x[0])
        result = []
        start = None
        end = None

        for index, i in enumerate(intervals):
            if start is None:
                start = i[0]
                end = i[1]
                continue
            
            if i[0] <= end:
                end = max(end, i[1])
            else:
                result.append([start, end])
                start = i[0]
                end = i[1]
            
            if index == n - 1:
                    result.append([start, end])
                     
        return result