class Solution:
    def findMin(self, nums: List[int]) -> int:
        minArray = float("inf")
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            minArray = min(minArray, nums[mid])
            if left < right and nums[left] > nums[right]:
                if nums[mid] > nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                if nums[left] < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

        return minArray