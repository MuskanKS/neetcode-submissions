class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = []

        for stone in stones:
            heapq.heappush(maxHeap, -stone)

        while len(maxHeap) > 1:
            heavy1 = -(heapq.heappop(maxHeap))
            heavy2 = -(heapq.heappop(maxHeap))

            res = heavy1 - heavy2
            if res != 0:
                heapq.heappush(maxHeap, -res)

        return -(maxHeap[0]) if maxHeap else 0