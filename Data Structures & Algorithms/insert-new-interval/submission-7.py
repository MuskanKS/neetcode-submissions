class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        idx = 0
        newstart = newInterval[0]
        newend = newInterval[1]

        while idx < len(intervals) and newstart > intervals[idx][1]:
            idx += 1

        j = idx
        while j < len(intervals) and newend >= intervals[j][0]:
            newstart = min(newstart, intervals[j][0])
            newend = max(newend, intervals[j][1])
            j += 1

        intervals[idx: j] = [[newstart, newend]]
        return intervals