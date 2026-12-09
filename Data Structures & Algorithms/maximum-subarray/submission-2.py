class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        """
        We can keep track of the sum and if it becomes negative we discard thesum and start again
        1. have a sums = 0
        2. loop through nums
        3. a condition if nums < 0: sums = 0
        4. we then add the current number
        that wont work if highest sum is negati ve
        """

        sums = 0
        maxSum = nums[0]
        for num in nums:
            if sums < 0:
                sums = 0
            
            sums+=num
            maxSum = max(sums, maxSum)
        
        return maxSum
        # 0 is bigger than negatives
