class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hm = {}

        for num in nums:
            if num not in hm:
                hm[num] = 0
            hm[num] = hm.get(num) + 1

        mh = []

        for num, value in hm.items():
            heapq.heappush(mh, (value, num))
            if len(mh) > k:
                heapq.heappop(mh)

        res = []

        while mh:
            value, num = heapq.heappop(mh)
            res.append(num)

        return res