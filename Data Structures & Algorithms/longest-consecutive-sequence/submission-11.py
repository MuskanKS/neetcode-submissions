class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxCount = 0
        hs = set()

        for num in nums:
            hs.add(num)

        for i in range(len(nums)):
            if nums[i] - 1 not in hs:
                curr = nums[i]
                count = 1

                while curr + 1 in hs:
                    count += 1
                    curr = curr + 1
                maxCount = max(maxCount, count)

        return maxCount