class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums)-1

        while left < right:
            mid = (left+right)//2

            # we check if mid is greater than right
            if nums[mid] >  nums[right]:
                # we dont want the left half 
                left = mid + 1
            else:
                # we dont want the irght half but we need to keep mid in mind
                right = mid
        
        return nums[left]