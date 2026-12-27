class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hs = set()
        maxCount = 0

        for num in nums:
            hs.add(num)

        for num in hs:
            if num - 1 not in hs:
                curr = num
                count = 1
                while curr + 1 in hs:
                    count += 1
                    curr = curr + 1
                maxCount = max(maxCount, count)

        return maxCount