class Solution:
    def trap(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        mostWater = 0
        leftMax = 0
        rightMax = height[right]

        while left < right:
            leftMax = max(height[left], leftMax)
            rightMax = max(height[right], rightMax)

            if left < right and height[left] <= height[right]:
                mostWater += leftMax - height[left]
                left += 1

            else:
                mostWater += rightMax - height[right]
                right -= 1

        return mostWater
