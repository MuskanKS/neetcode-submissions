class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key=lambda interval:interval[0])
        sorted_query = sorted((query, i) for i, query in enumerate(queries))
        idx = 0
        minHeap = []
        res = [-1] * len(queries)

        for query, original_idx in sorted_query:
            while idx < len(intervals) and intervals[idx][0] <= query:
                start = intervals[idx][0]
                end = intervals[idx][1]
                length = end - start + 1
                heapq.heappush(minHeap, (length, end))
                idx += 1

            while minHeap and query > minHeap[0][1]:
                heapq.heappop(minHeap)
            
            if minHeap:
                res[original_idx] = minHeap[0][0]

        
        return res