class Solution:
    def trap(self, height: List[int]) -> int:
        watertrapped = 0
        left = 0
        right = len(height) - 1
        leftmax = 0
        rightmax = 0

        while left < right:
            leftmax = max(leftmax, height[left])
            rightmax = max(rightmax, height[right])

            if left < right and height[left] <= height[right]:
                watertrapped += leftmax - height[left]
                left += 1

            else:
                watertrapped += rightmax - height[right]
                right -= 1

        return watertrapped