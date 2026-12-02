class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        intervals.sort()
        prev_idx = 0

        for curr_idx in range(1, len(intervals)):
            curr_start = intervals[curr_idx][0]
            curr_end = intervals[curr_idx][1]
            prev_end = intervals[prev_idx][1]

            if curr_start <= prev_end:
                intervals[prev_idx][1] = max(prev_end, curr_end)
            else:
                prev_idx += 1
                intervals[prev_idx] = intervals[curr_idx]

        del intervals[prev_idx + 1:]
        return intervals
