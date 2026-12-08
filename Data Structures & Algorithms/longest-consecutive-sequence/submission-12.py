class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hs = set()

        for num in nums:
            hs.add(num)

        maxCount = 0

        for num in nums:
            if num - 1 not in hs:
                curr = num
                count = 1
                while curr + 1 in hs:
                    curr = curr + 1
                    count += 1
                maxCount = max(maxCount, count)

        return maxCount