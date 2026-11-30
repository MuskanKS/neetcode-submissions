class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []

    def addNum(self, num: int) -> None:
        if not self.maxHeap or num < -(self.maxHeap[0]):    
            heapq.heappush(self.maxHeap, -num)
        else:
            heapq.heappush(self.minHeap, num)

        if len(self.maxHeap) > len(self.minHeap) + 1:
            largest_lower = -(heapq.heappop(self.maxHeap))
            heapq.heappush(self.minHeap, largest_lower)
        elif len(self.maxHeap) < len(self.minHeap):
            smallest_upper = heapq.heappop(self.minHeap)
            heapq.heappush(self.maxHeap, -smallest_upper)

        

    def findMedian(self) -> float:
        if (len(self.maxHeap) > len(self.minHeap)):
            return -(self.maxHeap[0])
        else:
            return (-(self.maxHeap[0]) + self.minHeap[0]) / 2