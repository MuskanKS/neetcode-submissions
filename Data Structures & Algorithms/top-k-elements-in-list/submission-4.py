class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = {}

        for num in nums:
            if num in hm:
                hm[num] = hm.get(num, 0) + 1
            else:
                hm[num] = 1
        
        minHeap = []

        for key, value in hm.items():
            heapq.heappush(minHeap, (value, key))
            if len(minHeap) > k:
                heapq.heappop(minHeap)

        res = []

        while minHeap:
            value, key = heapq.heappop(minHeap)
            res.append(key)

        return res