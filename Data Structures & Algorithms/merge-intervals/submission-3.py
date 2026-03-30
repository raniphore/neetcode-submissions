class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        sorted_intervals = sorted(intervals, key=lambda x: x[0])
        output = [sorted_intervals[0]]
        

        for interval in sorted_intervals:
            last_end = output[-1][-1]
            start, end = interval
            if start <= last_end:
                output[-1][-1] = max(last_end, end)
            else:
                output.append(interval)

        return output