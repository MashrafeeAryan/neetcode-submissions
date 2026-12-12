class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
        just keep track of the fartehst we can go maybe i actualy neve know how t do this rpolbe no matter hwo many times i come back to it
        """
        farthest = 0
        for i in range(len(nums)):
            if i > farthest:
                return False
            farthest = max(farthest, i + nums[i])

        return True

            