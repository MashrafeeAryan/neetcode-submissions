class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        1. we will have a runnign sum
        2. when the running sum < 0 we restart the subarray
        3. we will loop thorugh nums
        4. add it to runnng sum update the maxSum
        5. num

        """

        maxSum = nums[0]
        running_sum = nums[0]

        for r in range(1, len(nums)):
            if running_sum + nums[r] > nums[r]:
                running_sum += nums[r]
            else:
                # new window
                running_sum = nums[r]
            
            maxSum = max(running_sum, maxSum)
        return maxSum
