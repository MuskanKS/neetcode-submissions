class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # yha index reach track ho rha 
        farthest = 0

        for i in range(len(nums)):
            if farthest < i:
                return False

            farthest = max(farthest, i + nums[i])

        return True
