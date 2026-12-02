"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        minHeap = []
        maxRoom = 0
        intervals.sort(key=lambda interval:interval.start)

        for meeting in intervals:
            while minHeap and minHeap[0] <= meeting.start:
                heapq.heappop(minHeap)

            heapq.heappush(minHeap, meeting.end)
            maxRoom = max(maxRoom, len(minHeap))

        return maxRoom