class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        intervals.sort()
        last_idx = 0

        for curr_idx in range(1, len(intervals)):
            curr_start = intervals[curr_idx][0]
            curr_end = intervals[curr_idx][1]
            last_idx_end = intervals[last_idx][1]
            # pehle check kya merge ho rha h 
            if curr_start <= last_idx_end:
                intervals[last_idx][1] = max(last_idx_end, curr_end)

            else:
                last_idx += 1
                intervals[last_idx] = intervals[curr_idx]

        del intervals[last_idx + 1:] 
        return intervals