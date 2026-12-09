class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
        why not take the farthest junmps. if we take the farthest jumps we can probably reach it because anything less than the farthes ump is possible
        """
        farthest = 0

        for i in range(len(nums)):
            # farthest tells us at any reachble the idex i the farthes you can reach from that position is i+nums[i]
            #if our current index is beyond farthest we can't reach it
            if i > farthest:
                return False

            farthest = max(farthest, nums[i]+i)
        
        return True