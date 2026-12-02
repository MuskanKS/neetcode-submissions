"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # agar obect ho to .start aur .end se access karo
        # explicit sorting key 
        if not intervals:
            return True
            
        intervals.sort(key=lambda interval:interval.start)
        prev_meeting_end = intervals[0].end

        for meeting in intervals[1:]:
            if meeting.start < prev_meeting_end:
                return False
            else:
                prev_meeting_end = meeting.end

        return True