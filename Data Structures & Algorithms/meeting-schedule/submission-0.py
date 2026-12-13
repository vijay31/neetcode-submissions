"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
       sorted_interval = sorted(intervals, key=lambda interval: interval.start)
       for i in range(1, len(sorted_interval)):
            if sorted_interval[i-1].end > sorted_interval[i].start:
                return False
       return True



