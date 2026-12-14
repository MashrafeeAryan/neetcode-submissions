class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        """
        If it is positive, it can be a classic slding window problem or i can use prefix sum as wl

        1. we have a seen = {}
        2. we keep a running
        """

        seen = {}
        running_sum = 0
        subarray = 0
        for i in range(len(nums)):
            running_sum += nums[i]

            val = running_sum - goal
            
            if running_sum == goal:
                subarray+=1
            
            if val in seen:
                subarray+=seen[val]

            seen[running_sum] = seen.get(running_sum, 0)+1
        
        return subarray
