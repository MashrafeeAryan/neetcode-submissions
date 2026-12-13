class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
        1. keep track of the farthest jumps that is possible
        1. we loop throuh nums
        2. keep a tracker of farthest = 0
        3. we check which one is greater the farthest or nums[i] + i

        """

        farthest = 0
        for i in range(len(nums)):

        
            if i > farthest:
                return False
            farthest = max(farthest, i + nums[i])

        
        return True