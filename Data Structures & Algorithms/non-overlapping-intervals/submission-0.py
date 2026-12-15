class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        interval_sorted = sorted(intervals, key = lambda x : x[0])
        result = 0
        endTime = interval_sorted[0][1]
        
        for i in range(1, len(interval_sorted)):
            # if start time is before previous's end time
            if interval_sorted[i][0] < interval_sorted[i-1][1]:
                result += 1
                interval_sorted[i][1] = min(
                    interval_sorted[i][1], interval_sorted[i-1][1]
                )
        return result
            

