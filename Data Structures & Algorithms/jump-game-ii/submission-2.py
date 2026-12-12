class Solution:
    def jump(self, nums: List[int]) -> int:
        left, right = 0,0
        jumps = 0
        farthest = 0
        while right < len(nums)-1:

            #We go through the range
            for i in range(left, right+1):
                # find the farthest of the range
                farthest = max(farthest, i + nums[i])

            left = right + 1

            # after we get the farthest of previous range
            # we say
            right = farthest # new ending
            # left will be the previous ending
            jumps+=1
        
        return jumps