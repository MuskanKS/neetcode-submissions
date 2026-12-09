class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # running optimum use kadens algorithm means ya to prev to lo ya to naya se start karo 
        maxSum = nums[0]
        currSum = nums[0]

        for i in range(1, len(nums)):
            currSum = max(nums[i], currSum + nums[i])
            maxSum = max(maxSum, currSum)

        return maxSum
        

