class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = []

        for i in range(len(stones)):
            heapq.heappush(maxHeap, -(stones[i]))
        
        while len(maxHeap) > 1:
            stone1 = -(heapq.heappop(maxHeap))
            stone2 = -(heapq.heappop(maxHeap))

            if (stone1 - stone2) != 0:
                res = stone1 - stone2
                heapq.heappush(maxHeap, -res)

        
        res = -(heapq.heappop(maxHeap)) if maxHeap else 0
        return res