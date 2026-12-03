class Solution:
    def maxArea(self, heights: List[int]) -> int:
        mostWater = 0
        left = 0
        right = len(heights) - 1

        while left < right:
            height = min(heights[left], heights[right])
            width = right -  left
            area = height * width
            mostWater = max(mostWater, area)

            if left < right and heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1

        return mostWater