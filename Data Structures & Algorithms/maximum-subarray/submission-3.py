class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        # if the sum becomes negative we should either discard the array or keep remvoing left till sum becoes psotive


        """

        l = 0

        maxSum = nums[0]
        runningSum = 0
        for r in range(len(nums)):
            runningSum+= nums[r]
            maxSum = max(runningSum, maxSum)
            if runningSum < 0:
                runningSum = 0
                
        
        return maxSum
        