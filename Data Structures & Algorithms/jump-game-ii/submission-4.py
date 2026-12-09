class Solution:
    def jump(self, nums: List[int]) -> int:
        # ye dekhna h ki sabme se best reach kya h
        farthest = 0
        end = 0
        jump = 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == end:
                jump += 1
                end = farthest

        return jump