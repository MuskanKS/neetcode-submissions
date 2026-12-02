class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        # i will sort intervals on basis of start
        intervals.sort(key=lambda interval:interval[0])
        sorted_query = sorted((query, i) for i, query in enumerate(queries))
        interval_idx = 0
        minHeap = []
        res = [-1] * len(queries)

        for query, original_idx in sorted_query:
            while interval_idx < len(intervals) and intervals[interval_idx][0] <= query:
                start = intervals[interval_idx][0]
                end = intervals[interval_idx][1]
                length = end - start + 1
                heapq.heappush(minHeap, (length, end))
                interval_idx += 1
            
            while minHeap and minHeap[0][1] < query:
                heapq.heappop(minHeap)

            if minHeap:
                res[original_idx] = minHeap[0][0]

        return res

            
