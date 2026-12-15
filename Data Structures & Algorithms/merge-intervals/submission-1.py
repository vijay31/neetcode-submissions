class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sorted_interval = sorted(intervals, key = lambda x: x[0])

        result = [sorted_interval[0]]


        for i in range(1, len(sorted_interval)):
            if result[-1][1] < sorted_interval[i][0]:
                result.append(sorted_interval[i])
            else:
                result[-1][1] = max(
                    result[-1][1], 
                    sorted_interval[i][1])
        
        return result





